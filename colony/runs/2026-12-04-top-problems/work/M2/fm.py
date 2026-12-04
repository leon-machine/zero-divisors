"""Front-matter text edits for the maintainer pass (M2). Text based: the files keep their layout."""
import os, re, sys
LAB = "/home/claude/phys-graph"
CL = os.path.join(LAB, "store", "claims")

def path(eid, name="entity.md"):
    return os.path.join(CL, eid, name)

def read(eid, name="entity.md"):
    return open(path(eid, name), encoding="utf-8").read()

def write(eid, text, name="entity.md"):
    bad = [w for w in ("—", "honest", "load-bearing") if w in text and w not in ORIG.get((eid, name), "")]
    assert not bad, (eid, bad)
    open(path(eid, name), "w", encoding="utf-8").write(text)

ORIG = {}

def load(eid, name="entity.md"):
    t = read(eid, name)
    ORIG[(eid, name)] = t
    return t

def split(text):
    assert text.startswith("---\n")
    i = text.index("\n---\n", 4)
    return text[4:i + 1], text[i + 5:]

def join(fm, body):
    return "---\n" + fm + "---\n" + body

def version(fm):
    return int(re.search(r"^version: (\d+)$", fm, re.M).group(1))

def bump(fm, expect=None):
    v = version(fm)
    if expect is not None:
        assert v == expect, (v, expect)
    return re.sub(r"^version: \d+$", f"version: {v + 1}", fm, count=1, flags=re.M), v + 1

def q(s):
    return "'" + s.replace("'", "''") + "'"

def add_credit(fm, entries):
    """entries: list of (name, role, version). Appended at the end of the credit list."""
    m = re.search(r"^credit:\n((?:- .*\n|  .*\n)+)", fm, re.M)
    assert m, "no credit block"
    add = ""
    for name, role, v in entries:
        add += f"- name: {name}\n  role: {q(role)}\n  version: {v}\n  source: maintainer pass 2026-12-04\n"
    return fm[:m.end()] + add + fm[m.end():]

def add_note(fm, note, key="maintainer_pass_2026_12_04"):
    block = f"  {key}:\n    by: maintainer-2026-12-04\n    date: '2026-12-04'\n    note: {q(note)}\n"
    m = re.search(r"^extraction:\n", fm, re.M)
    if m:
        if f"\n  {key}:" in fm:
            block = block.replace(f"  {key}:", f"  {key}_second_pass:", 1)
            assert f"\n  {key}_second_pass:" not in fm, "note key exists twice"
        return fm[:m.end()] + block + fm[m.end():]
    return fm + "extraction:\n" + block

def add_amendment(fm, v, kind, defect, evidence=None):
    ent = f"- version: {v}\n  kind: {kind}\n  defect: {q(defect)}\n" + (f"  evidence: {q(evidence)}\n" if evidence else "")
    m = re.search(r"^amendments:\n((?:- .*\n|  .*\n)+)", fm, re.M)
    if m:
        return fm[:m.end()] + ent + fm[m.end():]
    m = re.search(r"^review:", fm, re.M)
    assert m
    return fm[:m.start()] + "amendments:\n" + ent + fm[m.start():]

def rep(text, old, new, count=1):
    assert text.count(old) == count, (text.count(old), old[:80])
    return text.replace(old, new)

LEON = "Leon Butler"
FABLE = "Claude Fable 5.2"
