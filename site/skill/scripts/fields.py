#!/usr/bin/env python3
"""Print the fields of scene parts, one short line each: fields.py Key SlotPose Attachment.text
Without a name: all the names. `bm schema --part` says the same as long JSON."""
import json
import subprocess
import sys


def bm(*args):
    return subprocess.run(["bm", "schema", *args], capture_output=True, text=True)


def kind(s):
    if "$ref" in s:
        return s["$ref"].split("/")[-1]
    if "const" in s:
        return json.dumps(s["const"])
    if "enum" in s:
        return "|".join(str(v) for v in s["enum"])
    options = [o for o in s.get("anyOf", s.get("oneOf", [])) if o.get("type") != "null"]
    if options:
        return " or ".join(dict.fromkeys(kind(o) for o in options))
    t = s.get("type", "any")
    if isinstance(t, list):
        t = "|".join(x for x in t if x != "null")
    if t == "array":
        return f"[{kind(s.get('items', {}))}]"
    if t == "object" and s.get("properties"):
        return "{" + ", ".join(s["properties"]) + "}"
    if t == "object" and isinstance(s.get("additionalProperties"), dict):
        return "{name: " + kind(s["additionalProperties"]) + "}"
    return t


names = sys.argv[1:]
if not names:
    print(" ".join(bm("--list").stdout.split()))
for name in names:
    got = bm("--part", name)
    if got.returncode:
        near = [n for n in bm("--list").stdout.split() if name.split(".")[-1].lower() in n.lower()]
        print(f"{name}: no such part" + (f"; there are {' '.join(near)}" if near else ""))
        continue
    part = json.loads(got.stdout)
    print(f"{name}  {part.get('description', '')}".rstrip())
    for form in part.get("oneOf", [part]):
        if "oneOf" in part:
            print(f"  {json.dumps(form['properties']['type']['const'])}")
        for key, s in form.get("properties", {}).items():
            need = " (needed)" if key in form.get("required", []) else ""
            default = f" = {json.dumps(s['default'])}" if s.get("default") is not None else ""
            about = f"  # {s['description']}" if s.get("description") else ""
            print(f"  {key}: {kind(s)}{default}{need}{about}")
