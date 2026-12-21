#!/usr/bin/env python3
"""Check that every guide module file has the fields the guide page needs.

Usage: python3 tools/check_guide.py [guide_dir]   (default: guide/)

Prints one line per problem and exits 1 if there is any. It checks the shape of the
data (fields present, right types, https links, whole-number times), not the
wording and not whether a link is still alive: links are opened by hand.
"""

import json
import re
import sys
from pathlib import Path

TOP_LISTS = ("done_when", "videos", "read", "concepts", "steps", "files_to_fill", "ask_notebook")
FLOW_LISTS = ("done_when", "flow", "files_to_fill", "ask_notebook")
FLOW_TYPES = ("explain", "step", "video", "read")
TOP_STRINGS = ("id", "title", "goal")
VIDEO_ID = re.compile(r"^[A-Za-z0-9_-]{11}$")


def _need(obj: dict, key: str, kind: type, where: str, errors: list[str]) -> bool:
    """Record an error unless obj[key] exists and has the given type."""
    if not isinstance(obj.get(key), kind) or obj.get(key) in ("", []):
        errors.append(f"{where}: missing or empty '{key}'")
        return False
    return True


def _check_video(video: dict, where: str, errors: list[str]) -> None:
    for key in ("title", "channel", "published", "why"):
        _need(video, key, str, where, errors)
    if not VIDEO_ID.match(str(video.get("id", ""))):
        errors.append(f"{where}: 'id' is not an 11-character YouTube id")
    length = video.get("length_s")
    if not isinstance(length, int) or isinstance(length, bool) or length <= 0:
        errors.append(f"{where}: 'length_s' must be a whole number of seconds")
    chapters = video.get("chapters")
    if not isinstance(chapters, list):
        errors.append(f"{where}: 'chapters' must be a list (it may be empty)")
        return
    for i, ch in enumerate(chapters):
        here = f"{where} chapter {i}"
        t = ch.get("t")
        if not isinstance(t, int) or isinstance(t, bool) or t < 0:
            errors.append(f"{here}: 't' must be a whole number of seconds")
        elif isinstance(length, int) and t >= length:
            errors.append(f"{here}: 't' is past the end of the video")
        _need(ch, "label", str, here, errors)
        if not isinstance(ch.get("watch"), bool):
            errors.append(f"{here}: 'watch' must be true or false")


def _check_link(item: dict, here: str, errors: list[str]) -> None:
    for key in ("title", "source", "note"):
        _need(item, key, str, here, errors)
    if not str(item.get("url", "")).startswith("https://"):
        errors.append(f"{here}: 'url' must start with https://")


def _check_explain(item: dict, here: str, errors: list[str]) -> None:
    _need(item, "title", str, here, errors)
    _need(item, "body", list, here, errors)


def _check_answer(answer: object, here: str, errors: list[str]) -> None:
    """Check a step's 'answer': a label, a kind (text or number) and an optional unit."""
    if not isinstance(answer, dict):
        errors.append(f"{here}: 'answer' must be an object")
        return
    _need(answer, "label", str, here, errors)
    if answer.get("kind") not in ("text", "number"):
        errors.append(f"{here}: 'answer.kind' must be 'text' or 'number'")
    if "unit" in answer:
        _need(answer, "unit", str, here, errors)


def _check_flow(flow: list, where: str, errors: list[str]) -> None:
    """Check a flow lesson: one ordered list of explain, step, video and read items."""
    if not any(isinstance(i, dict) and i.get("type") == "step" for i in flow):
        errors.append(f"{where}: the flow has no step")
    for i, item in enumerate(flow):
        here = f"{where} flow {i}"
        kind = item.get("type") if isinstance(item, dict) else None
        if kind not in FLOW_TYPES:
            errors.append(f"{here}: 'type' must be one of {', '.join(FLOW_TYPES)}")
        elif kind == "explain":
            _check_explain(item, here, errors)
        elif kind == "step":
            _need(item, "do", str, here, errors)
            _need(item, "expect", str, here, errors)
            if "if_fails" in item:
                _need(item, "if_fails", str, here, errors)
            if "answer" in item:
                _check_answer(item["answer"], here, errors)
        else:
            if not isinstance(item.get("required"), bool):
                errors.append(f"{here}: 'required' must be true or false")
            if kind == "video":
                _need(item, "when", str, here, errors)
                _check_video(item, here, errors)
            else:
                _check_link(item, here, errors)


def check_module(data: dict, expected_id: str) -> list[str]:
    """Return a list of problems in one module's data (empty if it is fine).

    A module is either a flow lesson (a 'flow' list that mixes steps, explanations,
    videos and readings in the order you use them) or the older layout with separate
    videos, read, concepts and steps lists.
    """
    errors: list[str] = []
    where = expected_id
    for key in TOP_STRINGS:
        _need(data, key, str, where, errors)
    if data.get("id") != expected_id:
        errors.append(f"{where}: 'id' is {data.get('id')!r}, expected {expected_id!r}")
    is_flow = "flow" in data
    for key in FLOW_LISTS if is_flow else TOP_LISTS:
        _need(data, key, list, where, errors)
    if is_flow:
        _check_flow(data.get("flow") or [], where, errors)
    for i, video in enumerate(data.get("videos") or []):
        _check_video(video, f"{where} video {i}", errors)
    for i, item in enumerate(data.get("read") or []):
        here = f"{where} read {i}"
        _check_link(item, here, errors)
        if item.get("kind") not in ("read", "install"):
            errors.append(f"{here}: 'kind' must be 'read' or 'install'")
    for i, item in enumerate(data.get("concepts") or []):
        _check_explain(item, f"{where} concept {i}", errors)
    for i, item in enumerate(data.get("steps") or []):
        here = f"{where} step {i}"
        _need(item, "do", str, here, errors)
        _need(item, "expect", str, here, errors)
    for i, item in enumerate(data.get("files_to_fill") or []):
        here = f"{where} file {i}"
        for key in ("path", "what", "check"):
            _need(item, key, str, here, errors)
        if not str(item.get("path", "")).startswith("lessons/"):
            errors.append(f"{here}: 'path' must start with lessons/")
        if item.get("kind") not in ("edit", "generated"):
            errors.append(f"{here}: 'kind' must be 'edit' or 'generated'")
    return errors


def check_guide(guide_dir: Path) -> list[str]:
    """Check modules/index.json and every module it lists."""
    index_path = guide_dir / "modules" / "index.json"
    try:
        entries = json.loads(index_path.read_text())["modules"]
    except (OSError, ValueError, KeyError) as exc:
        return [f"{index_path}: cannot read the module list ({exc})"]
    errors: list[str] = []
    for entry in entries:
        path = guide_dir / "modules" / entry["file"]
        try:
            data = json.loads(path.read_text())
        except (OSError, ValueError) as exc:
            errors.append(f"{path}: cannot read ({exc})")
            continue
        errors.extend(check_module(data, entry["id"]))
    return errors


def main() -> int:
    guide_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1] / "guide"
    errors = check_guide(guide_dir)
    for line in errors:
        print(line)
    if not errors:
        print("guide modules: ok")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
