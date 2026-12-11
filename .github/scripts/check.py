"""Checks theme files.

    python .github/scripts/check.py
        every theme in themes/ (what the pull request check runs)
    python .github/scripts/check.py themes/<id>.json
        one theme

Uses only the Python standard library. Prints every problem, exits 1 if there is one.
The limits come from themes/schema.json, the same file HolyArrs checks against.
"""
import json
import pathlib
import re
import sys

root = pathlib.Path(__file__).resolve().parents[2]
themes = root / "themes"
cards = root / "docs/assets/cards"
schema = json.loads((themes / "schema.json").read_text(encoding="utf-8"))

KB = 1024
# Pictures and video in themes/<id>/, and the two cards per theme.
ASSET_CAPS = {".webp": 256 * KB, ".mp4": 2048 * KB}
CARD_CAP = 32 * KB
COLOUR_RE = re.compile(r"^(#[0-9a-fA-F]{3,8}|rgba?\([^()]{1,60}\))$")
SECTIONS = {"type", "shape", "effects"}
TOP = {"format", "id", "name", "author", "version", "light", "dark", *SECTIONS}


def allowed(rule, value):
    """A rule is a list of choices, a [min, max, default] number range, or a fixed value."""
    if isinstance(rule, list):
        if len(rule) == 3 and all(isinstance(x, (int, float)) and not isinstance(x, bool) for x in rule):
            return isinstance(value, (int, float)) and not isinstance(value, bool) and rule[0] <= value <= rule[1]
        return value in rule
    if isinstance(rule, bool):
        return isinstance(value, bool)
    return value == rule


def check_theme(path):
    problems = []
    say = lambda msg: problems.append(f"{path.relative_to(root).as_posix()}: {msg}")
    raw = path.read_bytes()
    if len(raw) > schema["maxBytes"]:
        say(f"is {len(raw)} bytes, the cap is {schema['maxBytes']}")
    try:
        t = json.loads(raw)
    except ValueError as e:
        say(f"is not valid JSON ({e})")
        return problems
    if not isinstance(t, dict):
        say("must be a JSON object")
        return problems
    for k in sorted(set(t) - TOP):
        say(f"unknown key {k!r}")
    if t.get("format") != schema["format"]:
        say(f"format must be {schema['format']}")
    tid = t.get("id")
    if not isinstance(tid, str) or not re.match(schema["idPattern"], tid):
        say("id must be lowercase letters, numbers and dashes, up to 40 characters")
    elif tid != path.stem:
        say(f"id {tid!r} must match the file name")
    for key, cap in (("name", schema["nameMax"]), ("author", schema["authorMax"]), ("version", schema["versionMax"])):
        v = t.get(key)
        if not isinstance(v, str) or not v.strip() or len(v) > cap:
            say(f"{key} must be text, 1 to {cap} characters")
    for mode in ("light", "dark"):
        pal = t.get(mode)
        if not isinstance(pal, dict):
            say(f"{mode} palette is missing")
            continue
        for k in sorted(set(pal) - set(schema["palette"])):
            say(f"{mode}: unknown colour {k!r}")
        for k in schema["palette"]:
            if k in pal and not (isinstance(pal[k], str) and COLOUR_RE.match(pal[k].strip())):
                say(f"{mode}.{k} is not a colour")
    for sec in SECTIONS:
        val = t.get(sec)
        if val is None:
            continue
        if not isinstance(val, dict):
            say(f"{sec} must be an object")
            continue
        rules = schema[sec]
        for k, v in val.items():
            if k not in rules:
                say(f"{sec}: unknown key {k!r}")
            elif not allowed(rules[k], v):
                say(f"{sec}.{k} = {v!r} is not allowed (see themes/schema.json)")
    if isinstance(tid, str):
        for mode in ("light", "dark"):
            card = cards / f"{tid}-{mode}.webp"
            if not card.is_file():
                say(f"card {card.relative_to(root).as_posix()} is missing")
            elif card.stat().st_size > CARD_CAP:
                say(f"card {card.name} is {card.stat().st_size // KB} KB, the cap is {CARD_CAP // KB} KB")
        folder = themes / tid
        if folder.is_dir():
            for f in sorted(folder.rglob("*")):
                if not f.is_file():
                    continue
                cap = ASSET_CAPS.get(f.suffix.lower())
                rel = f.relative_to(root).as_posix()
                if cap is None:
                    problems.append(f"{rel}: only .webp pictures and .mp4 video are allowed")
                elif f.stat().st_size > cap:
                    problems.append(f"{rel}: is {f.stat().st_size // KB} KB, the cap is {cap // KB} KB")
    return problems


def main(args):
    if args:
        paths = [pathlib.Path(a).resolve() for a in args]
    else:
        paths = sorted(p for p in themes.glob("*.json") if p.name != "schema.json")
    problems = []
    for p in paths:
        problems += check_theme(p)
    # Folders and cards that belong to no theme.
    if not args:
        ids = {p.stem for p in paths}
        for d in sorted(x for x in themes.iterdir() if x.is_dir()):
            if d.name not in ids:
                problems.append(f"themes/{d.name}/: no themes/{d.name}.json for this folder")
        for c in sorted(cards.glob("*.webp")):
            if c.stem.rsplit("-", 1)[0] not in ids:
                problems.append(f"docs/assets/cards/{c.name}: no theme with this id")
    for p in problems:
        print(p)
    print(f"{len(paths)} theme(s) checked, {len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
