#!/usr/bin/env python3
"""Checks hidden.json before the Sujuda app can download it. The app applies
the same rules and ignores a file that breaks them, keeping its last good copy.

Usage: python3 scripts/check_hidden.py hidden.json
"""
import json
import re
import sys

try:
    data = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "hidden.json", encoding="utf-8"))
except json.JSONDecodeError as e:
    sys.exit(f"::error::Not valid JSON: {e}")
codes = data.get("codes") if isinstance(data, dict) else None
if not isinstance(codes, list) or data.get("version") != 1:
    sys.exit('::error::Needs "version": 1 and a "codes" list.')
bad = [c for c in codes if not isinstance(c, str) or not re.fullmatch(r"[0-9a-f]{16}", c)]
if bad:
    sys.exit(f"::error::Not valid codes: {bad[:5]}")
if len(set(codes)) != len(codes):
    sys.exit("::error::Some codes are listed twice.")
print(f"OK: {len(codes)} codes.")
