import json, re, sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

NB = r"D:\Projects\one2oneTutorial\cityU\EE8403\final\EE8403_oxford_flowers102.ipynb"
nb = json.load(open(NB, encoding="utf-8"))
cells = nb["cells"]

print("== CELL 6 FULL SOURCE ==")
print("".join(cells[6].get("source", [])))

print("\n== BARE-NAME STATEMENT SCAN (all code cells) ==")
bare = re.compile(r"^\s*[A-Za-z_]\w*\s*$")
hits = 0
for i, c in enumerate(cells):
    if c["cell_type"] != "code":
        continue
    src = "".join(c.get("source", []))
    for ln, line in enumerate(src.splitlines(), 1):
        if bare.match(line):
            hits += 1
            print(f"cell {i} line {ln}: {line.strip()!r}")
print("total bare-name lines:", hits)
