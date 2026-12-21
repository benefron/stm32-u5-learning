"""Tests for tools/check_guide.py. Run: python3 -m unittest discover -s tools"""

import copy
import json
import tempfile
import unittest
from pathlib import Path

import check_guide

GOOD = {
    "id": "L99",
    "title": "A lesson",
    "goal": "Do a thing.",
    "done_when": ["It works."],
    "videos": [
        {
            "id": "abcdefghijk",
            "title": "A video",
            "channel": "A channel",
            "published": "2022-01-01",
            "length_s": 100,
            "why": "Because.",
            "chapters": [{"t": 0, "label": "Start", "watch": True}],
        }
    ],
    "read": [{"title": "T", "url": "https://example.com", "source": "S", "kind": "read", "note": "N"}],
    "concepts": [{"title": "C", "body": ["Plain words."]}],
    "steps": [{"do": "Do it.", "expect": "It happens."}],
    "files_to_fill": [{"path": "lessons/L99/a.c", "kind": "edit", "what": "W", "check": "C"}],
    "ask_notebook": ["A question?"],
}


def broken(change) -> list[str]:
    """Return the checker's errors for a copy of GOOD changed by `change`."""
    data = copy.deepcopy(GOOD)
    change(data)
    return check_guide.check_module(data, "L99")


class CheckModuleTest(unittest.TestCase):
    def test_good_module_has_no_errors(self):
        self.assertEqual(check_guide.check_module(GOOD, "L99"), [])

    def test_missing_field_is_reported(self):
        self.assertTrue(broken(lambda d: d.pop("ask_notebook")))

    def test_empty_list_is_reported(self):
        self.assertTrue(broken(lambda d: d.update(steps=[])))

    def test_wrong_id_is_reported(self):
        self.assertTrue(check_guide.check_module(GOOD, "L98"))

    def test_http_link_is_reported(self):
        self.assertTrue(broken(lambda d: d["read"][0].update(url="http://example.com")))

    def test_chapter_time_must_be_whole_seconds(self):
        self.assertTrue(broken(lambda d: d["videos"][0]["chapters"][0].update(t="1:02")))

    def test_chapter_past_end_of_video_is_reported(self):
        self.assertTrue(broken(lambda d: d["videos"][0]["chapters"][0].update(t=100)))

    def test_video_without_chapters_is_allowed(self):
        self.assertEqual(broken(lambda d: d["videos"][0].update(chapters=[])), [])

    def test_bad_video_id_is_reported(self):
        self.assertTrue(broken(lambda d: d["videos"][0].update(id="short")))

    def test_file_path_outside_lessons_is_reported(self):
        self.assertTrue(broken(lambda d: d["files_to_fill"][0].update(path="elsewhere/a.c")))


class CheckGuideTest(unittest.TestCase):
    def test_reads_index_and_modules(self):
        with tempfile.TemporaryDirectory() as tmp:
            modules = Path(tmp) / "modules"
            modules.mkdir()
            (modules / "index.json").write_text(json.dumps({"modules": [{"id": "L99", "file": "L99.json"}]}))
            (modules / "L99.json").write_text(json.dumps(GOOD))
            self.assertEqual(check_guide.check_guide(Path(tmp)), [])

    def test_missing_module_file_is_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            modules = Path(tmp) / "modules"
            modules.mkdir()
            (modules / "index.json").write_text(json.dumps({"modules": [{"id": "L99", "file": "L99.json"}]}))
            self.assertTrue(check_guide.check_guide(Path(tmp)))

    def test_real_guide_passes(self):
        guide = Path(__file__).resolve().parents[1] / "guide"
        self.assertEqual(check_guide.check_guide(guide), [])


FLOW = {
    "id": "L98",
    "title": "A flow lesson",
    "goal": "Do a thing.",
    "done_when": ["It works."],
    "flow": [
        {"type": "explain", "title": "E", "body": ["Plain words."]},
        {"type": "step", "do": "Do it.", "expect": "It happens.", "if_fails": "Try again."},
        {"type": "read", "required": False, "title": "T", "url": "https://example.com", "source": "S", "note": "N"},
        {"type": "video", "required": False, "when": "Now.", **GOOD["videos"][0]},
    ],
    "files_to_fill": GOOD["files_to_fill"],
    "ask_notebook": ["A question?"],
}


def broken_flow(change) -> list[str]:
    """Return the checker's errors for a copy of FLOW changed by `change`."""
    data = copy.deepcopy(FLOW)
    change(data)
    return check_guide.check_module(data, "L98")


class CheckFlowTest(unittest.TestCase):
    def test_good_flow_has_no_errors(self):
        self.assertEqual(check_guide.check_module(FLOW, "L98"), [])

    def test_flow_without_a_step_is_reported(self):
        self.assertTrue(broken_flow(lambda d: d["flow"].pop(1)))

    def test_unknown_item_type_is_reported(self):
        self.assertTrue(broken_flow(lambda d: d["flow"][0].update(type="tip")))

    def test_step_needs_expect(self):
        self.assertTrue(broken_flow(lambda d: d["flow"][1].pop("expect")))

    def test_extra_must_say_if_it_is_needed(self):
        self.assertTrue(broken_flow(lambda d: d["flow"][2].pop("required")))

    def test_video_in_flow_is_checked_like_any_video(self):
        self.assertTrue(broken_flow(lambda d: d["flow"][3].update(id="short")))

    def test_flow_link_must_be_https(self):
        self.assertTrue(broken_flow(lambda d: d["flow"][2].update(url="http://example.com")))


class CheckAnswerTest(unittest.TestCase):
    """A step may carry an 'answer' field: the input the guide shows under it."""

    def answered(self, answer) -> list[str]:
        return broken_flow(lambda d: d["flow"][1].update(answer=answer))

    def test_text_answer_is_allowed(self):
        self.assertEqual(self.answered({"label": "Version", "kind": "text"}), [])

    def test_number_answer_with_unit_is_allowed(self):
        self.assertEqual(self.answered({"label": "Time", "kind": "number", "unit": "s"}), [])

    def test_answer_must_be_an_object(self):
        self.assertTrue(self.answered("Version"))

    def test_answer_needs_a_label(self):
        self.assertTrue(self.answered({"kind": "text"}))

    def test_answer_kind_must_be_text_or_number(self):
        self.assertTrue(self.answered({"label": "L", "kind": "date"}))

    def test_answer_unit_must_be_text(self):
        self.assertTrue(self.answered({"label": "L", "kind": "number", "unit": ""}))


if __name__ == "__main__":
    unittest.main()
