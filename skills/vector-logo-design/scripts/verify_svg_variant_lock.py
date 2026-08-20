#!/usr/bin/env python3
"""Verify that SVG variants differ only in one reusable symbol definition.

Example:
  python scripts/verify_svg_variant_lock.py \
    --base LOCKED_CURRENT_DESIGN.svg \
    --variants 'eye_*.svg' \
    --symbol-id meEye

The check removes the named <g id="..."> definition and all <use> instances
that reference it, then requires every remaining byte to match the base.
This is intentionally strict: changes to body paths, colors, viewBox, placement,
or unrelated metadata fail the lock.
"""
from __future__ import annotations

import argparse
import glob
import hashlib
from pathlib import Path
import re
import sys


def strip_symbol(text: str, symbol_id: str) -> str:
    escaped = re.escape(symbol_id)
    definition = rf'\s*<g\s+id="{escaped}"[^>]*>[\s\S]*?</g>'
    instance = rf'\s*<use\s+href="#{escaped}"[^>]*/>'
    text, count = re.subn(definition, '', text, count=1)
    if count != 1:
        raise ValueError(f'Expected exactly one <g id="{symbol_id}"> definition')
    return re.sub(instance, '', text)


def digest(text: str) -> str:
    return hashlib.sha256(text.encode('utf-8')).hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument('--base', required=True, type=Path)
    parser.add_argument('--variants', required=True, help='Glob for variant SVGs')
    parser.add_argument('--symbol-id', required=True)
    args = parser.parse_args()

    base_text = args.base.read_text(encoding='utf-8')
    expected = digest(strip_symbol(base_text, args.symbol_id))
    paths = [Path(p) for p in sorted(glob.glob(args.variants))]
    if not paths:
        print('No variants matched', file=sys.stderr)
        return 2

    failed = False
    for path in paths:
        got = digest(strip_symbol(path.read_text(encoding='utf-8'), args.symbol_id))
        status = 'PASS' if got == expected else 'FAIL'
        print(f'{status} {path} {got}')
        failed |= got != expected

    print(f'LOCKED_GEOMETRY_SHA256 {expected}')
    return 1 if failed else 0


if __name__ == '__main__':
    raise SystemExit(main())
