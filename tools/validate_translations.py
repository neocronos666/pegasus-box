#!/usr/bin/env python3
"""Validate i18n dictionary keys/placeholders without external dependencies."""

import json  # Read embedded JSON dictionary.
import re  # Extract placeholders.
import sys  # Return an error status.
from pathlib import Path  # Resolve project paths.

ROOT = Path(__file__).resolve().parents[1]  # Project root.
SOURCE = ROOT / "i18n" / "translations.js"  # Main locale file.
text = SOURCE.read_text(encoding="utf-8")  # Load translation source.
match = re.search(r"var translations = (\{.*?\});\s*function tr\(", text, re.S)  # Locate JSON object.
if not match:  # Dictionary format unexpected.
    sys.exit("ERROR: Could not locate translations dictionary.")  # Fail safely.

translations = json.loads(match.group(1))  # Parse all locales.
english = translations.get("en")  # Use English as reference.
if not isinstance(english, dict):  # Missing fallback language.
    sys.exit("ERROR: Missing English fallback locale.")  # Fail.

expected = set(english)  # Master set of keys.
failed = False  # Track validation status.
for code, entries in sorted(translations.items()):  # Check each language.
    if not isinstance(entries, dict):  # Reject invalid locale values.
        print(f"ERROR {code}: locale must be an object")  # Report format.
        failed = True  # Mark error.
        continue  # Check other locales.
    missing = expected - set(entries)  # Find absent keys.
    extra = set(entries) - expected  # Find unexpected keys.
    if missing or extra:  # Compare key sets.
        print(f"ERROR {code}: missing={sorted(missing)}, extra={sorted(extra)}")  # Report.
        failed = True  # Mark error.
    for key in expected & set(entries):  # Check shared entries.
        a, b = english[key], entries[key]  # Reference/translation.
        if not isinstance(a, str) or not isinstance(b, str):  # Require strings.
            print(f"ERROR {code}.{key}: value must be a string")  # Report.
            failed = True  # Mark error.
            continue  # Skip placeholder check.
        pattern = r"\{\d+\}"  # Placeholder pattern.
        if sorted(re.findall(pattern, a)) != sorted(re.findall(pattern, b)):  # Compare.
            print(f"ERROR {code}.{key}: placeholder mismatch")  # Report.
            failed = True  # Mark error.
    print(f"{code}: {len(entries)} keys")  # Show count.

if failed:  # Validation has errors.
    sys.exit(1)  # Nonzero exit.
print("OK: keys and placeholders match English fallback.")  # Success.
