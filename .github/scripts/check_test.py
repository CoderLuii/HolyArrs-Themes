"""Tests for check.py: the real themes pass, and broken copies fail."""
import json
import pathlib
import sys

here = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(here))
import check  # noqa: E402

failed = 0


def expect(name, ok, problems):
    global failed
    if bool(problems) == ok:
        failed += 1
        print(f"FAIL {name}: {problems}")


real = sorted(p for p in check.themes.glob("*.json") if p.name != "schema.json")
for p in real:
    expect(p.name, True, check.check_theme(p))

base = json.loads(real[0].read_text(encoding="utf-8"))
tid = base["id"]
cases = {
    "unknown key": lambda t: t.update(extra=1),
    "bad id": lambda t: t.update(id="Bad Id"),
    "long name": lambda t: t.update(name="x" * 41),
    "bad colour": lambda t: t["light"].update(bg="red; }"),
    "unknown colour": lambda t: t["dark"].update(sparkle="#fff"),
    "radius out of range": lambda t: t["shape"].update(radius=99),
    "unknown particles": lambda t: t["effects"].update(particles="fireworks"),
    "too big": lambda t: t.update(author="y" * 9000),
    "bad version": lambda t: t.update(version="1"),
    "unknown section key": lambda t: t.update(surface={"sparkle": 1}),
    "bad tint colour": lambda t: t["effects"].update(tintColour="url(x)"),
    "missing picture": lambda t: t.update(backdrop={"light": {"image": "nope.webp"}}),
    "font as a picture": lambda t: t.update(backdrop={"light": {"image": "x.woff2"}}),
    "override not allowed": lambda t: t.update(overrides={"dark": {"backdrop": {}}}),
}
test = check.themes / f"zz-test-{tid}.json"
for name, change in cases.items():
    t = json.loads(json.dumps(base))
    t["id"] = test.stem
    change(t)
    test.write_text(json.dumps(t, indent="\t"), encoding="utf-8")
    try:
        # The test copy has no cards; only the file itself is under test here.
        expect(name, False, [p for p in check.check_theme(test) if "card" not in p])
    finally:
        test.unlink()

# Cards are optional (made after the merge), but one that is there must fit the cap.
t = json.loads(json.dumps(base))
t["id"] = test.stem
test.write_text(json.dumps(t, indent="\t"), encoding="utf-8")
big = check.cards / f"{test.stem}-light.webp"
try:
    expect("no cards", True, [p for p in check.check_theme(test) if p.startswith("card ")])
    big.write_bytes(b"x" * (check.CARD_CAP + 1))
    expect("card too big", False, [p for p in check.check_theme(test) if p.startswith("card ")])
finally:
    test.unlink()
    big.unlink(missing_ok=True)

print("ok" if not failed else f"{failed} failed")
sys.exit(1 if failed else 0)
