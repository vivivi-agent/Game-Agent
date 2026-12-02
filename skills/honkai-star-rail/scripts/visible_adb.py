#!/usr/bin/env python3
"""Visible screenshots and bounded touch input for an explicitly selected app."""

import argparse
import json
import math
from pathlib import Path
import random
import re
import struct
import subprocess
import time

REFERENCE = (1420, 799)
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def number(value, low, high):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError("Action coordinates and durations must be numbers")
    if not math.isfinite(value) or not low <= value <= high:
        raise ValueError("Action coordinate or duration is outside the allowed range")
    return value


def validate_actions(actions):
    """Validate the whole batch before any ADB call, including a late bad action."""
    if not isinstance(actions, list) or len(actions) > 24:
        raise ValueError("Use a list of at most 24 actions")
    elapsed_budget = 0
    for action in actions:
        if not isinstance(action, list) or not action or not isinstance(action[0], str):
            raise ValueError("Every action must be a nonempty JSON list")
        kind = action[0]
        if kind == "wait" and len(action) == 2:
            elapsed_budget += number(action[1], 0, 30)
        elif kind == "back" and len(action) == 1:
            elapsed_budget += 1.5
        elif kind in ("tap", "swipe", "drag"):
            expected = 3 if kind == "tap" else 6
            if len(action) != expected:
                raise ValueError("Incorrect action argument count")
            number(action[1], 0, REFERENCE[0] - 1)
            number(action[2], 0, REFERENCE[1] - 1)
            elapsed_budget += 1.5
            if kind != "tap":
                number(action[3], 0, REFERENCE[0] - 1)
                number(action[4], 0, REFERENCE[1] - 1)
                elapsed_budget += number(action[5], 100, 6500) / 1000
        else:
            raise ValueError("Unknown action or incorrect argument count")
    if elapsed_budget > 50:
        raise ValueError("Batch exceeds the 50-second planned input budget")
    return actions


def png_size(data):
    if len(data) < 24 or not data.startswith(PNG_SIGNATURE) or data[12:16] != b"IHDR":
        raise ValueError("ADB did not return a PNG screenshot")
    width, height = struct.unpack(">II", data[16:24])
    if width < 1 or height < 1:
        raise ValueError("Invalid screenshot dimensions")
    if abs(width / height - REFERENCE[0] / REFERENCE[1]) > 0.03:
        raise ValueError("Aspect ratio changed; inspect and recalibrate before input")
    return width, height


def scale_point(x, y, size):
    return tuple(min(actual - 1, max(0, round(value * actual / reference)))
                 for value, actual, reference in zip((x, y), size, REFERENCE))


class VisibleADB:
    def __init__(self, binary, serial, package, jitter=2):
        if not re.fullmatch(r"[A-Za-z0-9_]+(?:\.[A-Za-z0-9_]+)+", package):
            raise ValueError("Supply the foreground Android package name")
        self.binary, self.serial, self.package = binary, serial, package
        self.jitter = number(jitter, 0, 3)

    def call(self, *args):
        return subprocess.run(
            [self.binary, "-s", self.serial, *map(str, args)],
            capture_output=True, check=True, timeout=20,
        ).stdout

    def guard(self):
        state = self.call("shell", "dumpsys", "activity", "activities").decode(errors="replace")
        resumed = [line for line in state.splitlines()
                   if "topResumedActivity=" in line or "mResumedActivity:" in line]
        if not any(self.package + "/" in line for line in resumed):
            raise RuntimeError("Selected game is not foreground; no input sent")

    def capture(self):
        self.guard()
        data = self.call("exec-out", "screencap", "-p")
        png_size(data)
        return data

    def apply(self, actions):
        validate_actions(actions)
        size = png_size(self.capture())
        for action in actions:
            self.guard()
            kind = action[0]
            if kind == "wait":
                time.sleep(action[1])
                continue
            if kind == "back":
                self.call("shell", "input", "keyevent", 4)
            elif kind == "tap":
                x = min(REFERENCE[0] - 1, max(0, action[1] + random.uniform(-self.jitter, self.jitter)))
                y = min(REFERENCE[1] - 1, max(0, action[2] + random.uniform(-self.jitter, self.jitter)))
                px, py = scale_point(x, y, size)
                self.call("shell", "input", "swipe", px, py, px, py, random.randint(120, 200))
            else:
                start = scale_point(action[1], action[2], size)
                end = scale_point(action[3], action[4], size)
                mode = "draganddrop" if kind == "drag" else "swipe"
                self.call("shell", "input", mode, *start, *end, round(action[5]))
            time.sleep(random.uniform(0.45, 0.9))
        return self.capture()


def save_capture(data, output):
    png_size(data)
    if output.suffix.lower() != ".png":
        raise ValueError("Screenshot output must have a .png suffix")
    output.parent.mkdir(parents=True, exist_ok=True)
    temporary = output.with_suffix(".png.tmp")
    temporary.write_bytes(data)
    temporary.replace(output)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--adb", default="adb", help="ADB executable, supplied for this machine")
    parser.add_argument("--serial", required=True, help="Device selector from the current adb devices output")
    parser.add_argument("--package", required=True, help="Current foreground game's Android package")
    parser.add_argument("--jitter", type=float, default=2, help="Tap variation in reference pixels, 0 to 3")
    subparsers = parser.add_subparsers(dest="command", required=True)
    snapshot = subparsers.add_parser("snapshot", help="Save an unredacted private PNG")
    snapshot.add_argument("--out", required=True, type=Path)
    action = subparsers.add_parser("act", help="Apply a small, already observed UI action batch")
    action.add_argument("--actions", required=True, help="JSON list of tap/swipe/drag/wait/back actions")
    action.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    try:
        if args.out.suffix.lower() != ".png":
            raise ValueError("Screenshot output must have a .png suffix")
        actions = validate_actions(json.loads(args.actions)) if args.command == "act" else None
        driver = VisibleADB(args.adb, args.serial, args.package, args.jitter)
        data = driver.apply(actions) if actions is not None else driver.capture()
        save_capture(data, args.out)
        print(json.dumps({"status": "captured" if actions is None else "batch_sent_inspect_result",
                          "screenshot": str(args.out), "size": png_size(data)}))
    except (ValueError, RuntimeError, OSError, subprocess.SubprocessError) as error:
        parser.exit(1, str(error) + "\n")


if __name__ == "__main__":
    main()
