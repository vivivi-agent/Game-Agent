import importlib.util
from pathlib import Path
import struct
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "skills" / "honkai-star-rail" / "scripts"


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


adb = load_module("visible_adb", SCRIPTS / "visible_adb.py")
packing = load_module("packing_solver", SCRIPTS / "packing_solver.py")
privacy = load_module("check_public_tree", ROOT / "tools" / "check_public_tree.py")


def png_header(width=1920, height=1080):
    return adb.PNG_SIGNATURE + b"\x00\x00\x00\rIHDR" + struct.pack(">II", width, height)


class FakeADB(adb.VisibleADB):
    def __init__(self, foreground="com.example.game"):
        super().__init__("adb", "test-device", "com.example.game", jitter=0)
        self.foreground = foreground
        self.calls = []

    def call(self, *args):
        self.calls.append(args)
        if args[:3] == ("shell", "dumpsys", "activity"):
            return ("topResumedActivity=ActivityRecord{" + self.foreground + "/.Main}").encode()
        if args == ("exec-out", "screencap", "-p"):
            return png_header()
        return b""


class VisibleADBTests(unittest.TestCase):
    def test_invalid_late_action_prevents_every_adb_call(self):
        driver = FakeADB()
        with self.assertRaises(ValueError):
            driver.apply([["tap", 710, 400], ["unrecognized"]])
        self.assertEqual(driver.calls, [])

    def test_background_blocks_touch(self):
        driver = FakeADB("com.example.other")
        with self.assertRaises(RuntimeError):
            driver.apply([["tap", 710, 400]])
        self.assertFalse(any("input" in call for call in driver.calls))

    def test_scaled_touch_and_post_capture(self):
        driver = FakeADB()
        with patch.object(adb.time, "sleep"):
            result = driver.apply([["tap", 710, 400], ["back"]])
        touch = next(call for call in driver.calls if call[:3] == ("shell", "input", "swipe"))
        self.assertEqual(touch[3:7], (960, 541, 960, 541))
        self.assertIn(("shell", "input", "keyevent", 4), driver.calls)
        self.assertEqual(result, png_header())
        self.assertEqual(driver.calls[-1], ("exec-out", "screencap", "-p"))

    def test_foreground_change_between_inputs_stops_batch(self):
        driver = FakeADB()
        original = driver.call

        def switch_after_first_input(*args):
            result = original(*args)
            if args[:2] == ("shell", "input"):
                driver.foreground = "com.example.other"
            return result

        driver.call = switch_after_first_input
        with patch.object(adb.time, "sleep"), self.assertRaises(RuntimeError):
            driver.apply([["tap", 710, 400], ["back"]])
        self.assertEqual(sum(call[:2] == ("shell", "input") for call in driver.calls), 1)

    def test_bad_coordinates_and_unbounded_wait_rejected(self):
        for actions in ([["tap", -1, 20]], [["tap", True, 20]], [["wait", 31]],
                        [["wait", 30], ["wait", 30]], [["tap", float("nan"), 20]]):
            with self.subTest(actions=actions), self.assertRaises(ValueError):
                adb.validate_actions(actions)

    def test_portrait_and_non_png_rejected(self):
        for data in (png_header(1080, 1920), b"not a screenshot"):
            with self.assertRaises(ValueError):
                adb.png_size(data)

    def test_capture_written_without_temporary_artifact(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "capture.png"
            adb.save_capture(png_header(), path)
            self.assertEqual(path.read_bytes(), png_header())
            self.assertFalse(path.with_suffix(".png.tmp").exists())


class PackingTests(unittest.TestCase):
    def spec(self, **changes):
        value = {"rows":2,"cols":2,"shapes":{"bar":[[0,0],[1,0]]},"sequences":[["bar","bar"]]}
        value.update(changes)
        return value

    def test_two_pieces_fill_board(self):
        result = packing.solve_spec(self.spec())
        self.assertEqual(result["status"], "solved")
        self.assertEqual(len(result["solution"]), 2)
        anchors = {(row[1], row[2]) for row in result["solution"]}
        self.assertEqual(anchors, {(0,0),(0,1)})

    def test_rotation_required(self):
        result = packing.solve_spec(self.spec(rows=1, sequences=[["bar"]]))
        self.assertEqual(result["status"], "solved")
        self.assertEqual(result["solution"][0][3], 1)
        self.assertEqual(packing.solve_spec(self.spec(rows=1, sequences=[["bar"]], allow_rotation=False))["status"], "unsatisfiable")

    def test_no_third_layer(self):
        spec = {"rows":1,"cols":1,"shapes":{"dot":[[0,0]]},"sequences":[["dot","dot","dot"]],"overlap":1}
        self.assertEqual(packing.solve_spec(spec)["status"], "unsatisfiable")

    def test_existing_overlap_counted(self):
        spec = {"rows":1,"cols":2,"fixed":[[0,0],[0,1]],"double_occupied":[[0,0]],"shapes":{"dot":[[0,0]]},"sequences":[["dot"]],"overlap":1}
        self.assertEqual(packing.solve_spec(spec)["status"], "unsatisfiable")
        spec["overlap"] = 2
        result = packing.solve_spec(spec)
        self.assertEqual(result["status"], "solved")
        self.assertEqual(result["solution"][0][2], 1)

    def test_blocked_fixed_cell_rejected(self):
        with self.assertRaises(ValueError):
            packing.solve_spec(self.spec(fixed=[[0,0]], blocked=[[0,0]]))

    def test_budget_exhaustion_not_reported_unsatisfiable(self):
        self.assertEqual(packing.solve_spec(self.spec(max_nodes=1))["status"], "search_limit")


class PrivacyTests(unittest.TestCase):
    def test_personal_identifiers_detected_without_echo(self):
        content = ("UID: " + "123" * 3).encode()
        self.assertIn("player_identifier", privacy.inspect("sample.md", content, []))
        home = ("/" + "Users" + "/" + "someone" + "/private").encode()
        self.assertIn("personal_home_path", privacy.inspect("sample.md", home, []))

    def test_private_path_and_custom_deny_list(self):
        findings = privacy.inspect(".private/session.json", b"synthetic-private-label", ["synthetic-private-label"])
        self.assertIn("private_runtime_path", findings)
        self.assertIn("private_deny_list_match", findings)

    def test_binary_and_raw_capture_rejected(self):
        findings = privacy.inspect("sample.png", b"\x89PNG\x00", [])
        self.assertIn("binary_content", findings)
        self.assertIn("unreviewed_file_type", findings)

    def test_plain_mechanics_pass(self):
        self.assertEqual(privacy.inspect("SKILL.md", b"Read the visible reward receipt.", []), [])


if __name__ == "__main__":
    unittest.main()
