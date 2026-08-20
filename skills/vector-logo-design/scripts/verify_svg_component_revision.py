#!/usr/bin/env python3
"""Verify a scoped SVG revision while preserving named locked components.

Example:
  python verify_svg_component_revision.py before.svg after.svg \
    --locked BODY --locked LEGS \
    --expect-scale HEAD_UNIT_115=1.15 \
    --expect-attr meEye:stroke-width=18 \
    --no-font-text

Uses only the Python standard library.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path


def local(tag: str) -> str:
    return tag.rsplit("}", 1)[-1]


def by_id(root: ET.Element, element_id: str) -> ET.Element:
    for element in root.iter():
        if element.attrib.get("id") == element_id:
            return element
    raise KeyError(f"SVG element id not found: {element_id}")


def canonical(element: ET.Element):
    """Stable structural representation independent of XML formatting."""
    return (
        local(element.tag),
        tuple(sorted(element.attrib.items())),
        (element.text or "").strip(),
        tuple(canonical(child) for child in list(element)),
    )


def digest(element: ET.Element) -> str:
    return hashlib.sha256(repr(canonical(element)).encode()).hexdigest()


def parse_assignment(value: str, separator: str = "=") -> tuple[str, str]:
    if separator not in value:
        raise argparse.ArgumentTypeError(f"expected NAME{separator}VALUE: {value}")
    return tuple(value.split(separator, 1))  # type: ignore[return-value]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("baseline", type=Path)
    parser.add_argument("revision", type=Path)
    parser.add_argument("--locked", action="append", default=[], metavar="ELEMENT_ID")
    parser.add_argument("--expect-scale", action="append", default=[], metavar="GROUP_ID=NUMBER")
    parser.add_argument("--expect-attr", action="append", default=[], metavar="ID:ATTRIBUTE=VALUE")
    parser.add_argument("--no-font-text", action="store_true")
    args = parser.parse_args()

    before = ET.parse(args.baseline).getroot()
    after = ET.parse(args.revision).getroot()
    report = {"locked": {}, "scales": {}, "attributes": {}, "checks": []}

    for element_id in args.locked:
        old_element = by_id(before, element_id)
        new_element = by_id(after, element_id)
        old_hash, new_hash = digest(old_element), digest(new_element)
        if old_hash != new_hash:
            raise AssertionError(f"locked component changed: {element_id}\n{old_hash}\n{new_hash}")
        report["locked"][element_id] = new_hash

    for specification in args.expect_scale:
        group_id, expected_text = parse_assignment(specification)
        expected = float(expected_text)
        transform = by_id(after, group_id).attrib.get("transform", "")
        match = re.search(r"scale\(\s*([-+0-9.eE]+)(?:[ ,]+([-+0-9.eE]+))?\s*\)", transform)
        if not match:
            raise AssertionError(f"no scale() transform on {group_id}: {transform!r}")
        sx = float(match.group(1))
        sy = float(match.group(2) or match.group(1))
        if abs(sx - expected) > 1e-9 or abs(sy - expected) > 1e-9:
            raise AssertionError(f"unexpected scale on {group_id}: {(sx, sy)} != {expected}")
        report["scales"][group_id] = {"x": sx, "y": sy, "transform": transform}

    for specification in args.expect_attr:
        target, expected = parse_assignment(specification)
        if ":" not in target:
            raise argparse.ArgumentTypeError("--expect-attr requires ID:ATTRIBUTE=VALUE")
        element_id, attribute = target.split(":", 1)
        actual = by_id(after, element_id).attrib.get(attribute)
        if actual != expected:
            raise AssertionError(f"unexpected {element_id}:{attribute}: {actual!r} != {expected!r}")
        report["attributes"][f"{element_id}:{attribute}"] = actual

    if args.no_font_text:
        raw = args.revision.read_text()
        forbidden = [pattern for pattern in (r"<text\b", r"font-family\s*=", r"font-size\s*=") if re.search(pattern, raw)]
        if forbidden:
            raise AssertionError(f"visible text/font references found: {forbidden}")
        report["checks"].append("no visible text/font references")

    report["status"] = "PASS"
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        raise SystemExit(1)
