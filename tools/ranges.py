"""The range of every number in a scene, found by asking `bm check`: a value far too large or too small makes it say
"... outside LOW to HIGH". Works on every object of every scene that the documentation and the examples hold."""

import concurrent.futures
import copy
import json
import pathlib
import re
import subprocess
import tempfile


class Schema:
    def __init__(self, bm):
        self.bm = bm
        self.names = subprocess.run([bm, "schema", "--list"], capture_output=True, text=True, check=True).stdout.split()
        with concurrent.futures.ThreadPoolExecutor(6) as pool:
            parts = list(pool.map(self.part, self.names))
        self.parts = dict(zip(self.names, parts))
        self.defs = {}
        for part in parts:
            self.defs.update(part.pop("$defs", {}))
        self.defs.update({n: p for n, p in self.parts.items() if "." not in n})

    def part(self, name):
        return json.loads(subprocess.run([self.bm, "schema", "--part", name], capture_output=True, text=True, check=True).stdout)

    def places(self, value, shape, name, path=()):
        """Every object in `value` with the name of its definition and its schema: (name, schema, path)."""
        if "$ref" in shape:
            name = shape["$ref"].split("/")[-1]
            shape = self.defs[name]
        for form in shape.get("anyOf", []):
            if form.get("type") != "null" and fits(value, form):
                yield from self.places(value, form, name, path)
                return
        if "oneOf" in shape:
            if not isinstance(value, dict):
                return
            if not any("const" in form.get("properties", {}).get("type", {}) for form in shape["oneOf"]):
                form = next((f for f in shape["oneOf"] if fits(value, f)), None)
                if form:
                    yield from self.places(value, form, name, path)
                return
            for form in shape["oneOf"]:
                tag = form.get("properties", {}).get("type", {}).get("const")
                if tag is not None and tag == value.get("type"):
                    yield from self.places(value, form, f"{name}.{tag}", path)
            return
        if isinstance(value, dict):
            if shape.get("properties"):
                yield name, shape, path
            for key, inner in value.items():
                form = shape.get("properties", {}).get(key) or shape.get("additionalProperties")
                if isinstance(form, dict):
                    yield from self.places(inner, form, name, path + (key,))
        elif isinstance(value, list) and isinstance(shape.get("items"), dict):
            for i, inner in enumerate(value):
                yield from self.places(inner, shape["items"], name, path + (i,))


def fits(value, form):
    if "$ref" in form or "oneOf" in form:
        return isinstance(value, dict) or "enum" in form
    kind = form.get("type")
    kinds = kind if isinstance(kind, list) else [kind]
    return (isinstance(value, dict) and "object" in kinds) or (isinstance(value, list) and "array" in kinds) or not isinstance(value, (dict, list))


def numeric(shape):
    """What to write in place of a number: a number, or a list of two."""
    forms = [shape] + shape.get("anyOf", [])
    for form in forms:
        kinds = form.get("type")
        kinds = kinds if isinstance(kinds, list) else [kinds]
        if "number" in kinds or "integer" in kinds:
            return lambda x: x
        if "array" in kinds and form.get("items", {}).get("type") in ("number", "integer"):
            return lambda x: [x, x]
    return None


def find(bm, scenes):
    """{(definition, field): (low, high)}, and the fields that no scene let us ask about."""
    schema = Schema(bm)
    jobs, tried = [], {}
    for file in scenes:
        scene = json.loads(pathlib.Path(file).read_text())
        for name, shape, path in schema.places(scene, schema.defs["Scene"], "Scene"):
            for field, form in shape["properties"].items():
                put = numeric(form)
                if put and tried.setdefault((name, field), 0) < 3:
                    tried[(name, field)] += 1
                    jobs.append((name, field, file, scene, path, put))

    def ask(job):
        name, field, file, scene, path, put = job
        found = None
        for x in (987654321, -987654321):
            broken = copy.deepcopy(scene)
            spot = broken
            for step in path:
                spot = spot[step]
            spot[field] = put(x)
            with tempfile.NamedTemporaryFile("w", suffix=".json", prefix=".range_", dir=pathlib.Path(file).parent) as f:
                json.dump(broken, f)
                f.flush()
                said = subprocess.run([bm, "check", f.name], capture_output=True, text=True)
            hit = re.search(r"%s(?:/\d+)? is -?987654321(?:\.0)?, outside (\S+) to ([^\s,]+)" % re.escape(field), said.stdout + said.stderr)
            if hit:
                found = (float(hit[1]), float(hit[2]))
                break
        return (name, field), found

    ranges = {}
    with concurrent.futures.ThreadPoolExecutor(6) as pool:
        for key, found in pool.map(ask, jobs):
            if found:
                ranges[key] = found
    asked = {(n, f) for n, s in schema.parts.items() for form in s.get("oneOf", [s]) for f, w in form.get("properties", {}).items() if numeric(w)}
    return schema, ranges, asked - set(tried), set(tried) - set(ranges)
