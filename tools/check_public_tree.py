#!/usr/bin/env python3
"""Check exact staged content for common accidental private-data exports."""

import argparse
from pathlib import Path
import re
import subprocess
import sys

TEXT_SUFFIXES = {".md", ".py", ".json", ".yaml", ".yml", ".toml", ".txt"}
PRIVATE_PARTS = {".private", "captures", "screenshots", "recordings", "logs", "state", "game-state"}
RULES = {
    "player_identifier": re.compile(r"\bUID\s*[:=]?\s*[\"']?\d{8,12}\b", re.IGNORECASE),
    "personal_home_path": re.compile(r"/(?:Users|home)/[A-Za-z0-9_.-]+/"),
    "email_address": re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"),
    "github_token": re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,})\b"),
    "private_key": re.compile(r"-----BEGIN (?:[A-Z]+ )?PRIVATE KEY-----"),
    "credential_value": re.compile(r"[\"']?(?:password|access_token|refresh_token|session_cookie)[\"']?\s*[:=]\s*[\"'][^\"']{6,}[\"']", re.IGNORECASE),
}


def inspect(path, data, denied):
    findings = []
    parts = Path(path).parts
    filename = Path(path).name.lower()
    if any(part.lower() in PRIVATE_PARTS for part in parts) or filename.startswith(".env") or "credentials" in filename:
        findings.append("private_runtime_path")
    if Path(path).suffix.lower() not in TEXT_SUFFIXES and filename not in {".gitignore", "license"}:
        findings.append("unreviewed_file_type")
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        return findings + ["binary_content"]
    if "\x00" in text:
        findings.append("binary_content")
    for name, pattern in RULES.items():
        if pattern.search(text):
            findings.append(name)
    if any(value and (value.casefold() in text.casefold() or value.casefold() in path.casefold()) for value in denied):
        findings.append("private_deny_list_match")
    return findings


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--deny-file", type=Path, help="Private newline-separated identifiers; do not commit this file")
    args = parser.parse_args()
    denied = args.deny_file.read_text().splitlines() if args.deny_file else []
    try:
        index = subprocess.check_output(["git", "-C", str(args.root), "ls-files", "--cached", "-z"])
        names = [p.decode("utf-8") for p in index.split(b"\x00") if p]
        if not names:
            parser.exit(1, "No staged public files; stage the intended source files first.\n")
        findings = []
        for name in names:
            if name.startswith("-") or "\n" in name:
                findings.append(("invalid_index_path", name))
                continue
            content = subprocess.check_output(["git", "-C", str(args.root), "show", ":" + name])
            findings.extend((rule, name) for rule in inspect(name, content, denied))
        if findings:
            for rule, name in findings:
                print(f"FAIL {rule}: {name}")
            sys.exit(1)
        print(f"PASS: {len(names)} indexed text files; no configured privacy patterns found.")
    except (OSError, subprocess.CalledProcessError) as error:
        parser.exit(1, "Unable to inspect the staged tree: " + type(error).__name__ + "\n")


if __name__ == "__main__":
    main()
