#!/usr/bin/env python3
"""Apply ordered source edits and validation-only anchors after every anchor passes."""
import argparse
import json
import re
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("upstream", type=Path)
parser.add_argument("--version-code", type=int, required=True)
parser.add_argument("--version-name", required=True)
parser.add_argument("--check", action="store_true")
args = parser.parse_args()
root = args.upstream.resolve()
staged = {}
errors = []
for patch in sorted((Path(__file__).resolve().parent.parent / "patches").glob("*.json")):
    edits = json.loads(patch.read_text(encoding="utf-8"))
    errors_before = len(errors)
    for edit in edits:
        path = (root / edit["path"]).resolve()
        if not path.is_relative_to(root):
            raise ValueError(f"{patch.name}: invalid path {path}")
        old, new = edit["old"], edit["new"]
        check_only = edit.get("check_only", False)
        if not isinstance(check_only, bool):
            raise ValueError(f"{patch.name}: check_only must be a boolean")
        data = staged[path] if path in staged else path.read_text(encoding="utf-8")
        index = data.find(old)
        if not old or (old == new and not check_only) or index < 0 or data.find(old, index + 1) >= 0:
            errors.append(f"{patch.name}: nonunique or invalid anchor in {path}")
            continue
        if not check_only:
            staged[path] = data[:index] + new + data[index + len(old):]
    if len(errors) == errors_before:
        print(f"Validated {patch.name}: {len(edits)} edits")
    else:
        print(f"Invalid anchors in {patch.name}: {len(errors) - errors_before}")
if errors:
    raise SystemExit("Patch validation failed:\n" + "\n".join(f"- {error}" for error in errors))
gradle = root / "app/build.gradle.kts"
data = staged[gradle] if gradle in staged else gradle.read_text(encoding="utf-8")
if not re.fullmatch(r"[A-Za-z0-9._+-]+", args.version_name) or not 1 <= args.version_code <= 2100000000:
    raise ValueError("Invalid Android version")
for pattern, replacement in [(r"(?m)^([ \t]*versionCode[ \t]*=[ \t]*)\d+[ \t]*$", lambda m: m[1]+str(args.version_code)), (r'(?m)^([ \t]*versionName[ \t]*=[ \t]*)"[^"]+"[ \t]*$', lambda m: m[1]+'"'+args.version_name+'"')]:
    data, count = re.subn(pattern, replacement, data)
    if count != 1:
        raise ValueError("Version anchor not unique")
staged[gradle] = data
if not args.check:
    for path, data in staged.items():
        path.write_text(data, encoding="utf-8")
print(f"{'Checked' if args.check else 'Patched'} {len(staged)} files")
