import json, sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

NB = r"D:\Projects\one2oneTutorial\cityU\EE8403\final\EE8403_oxford_flowers102.ipynb"
nb = json.load(open(NB, encoding="utf-8"))
cells = nb["cells"]
code = [c for c in cells if c["cell_type"] == "code"]

print("== STATS ==")
print("nbformat", nb["nbformat"], nb.get("nbformat_minor"))
print("cells total", len(cells), "| code", len(code), "| md", len(cells) - len(code))
print("code cells with outputs", sum(1 for c in code if c.get("outputs")))
print("total output objects", sum(len(c.get("outputs", [])) for c in code))
print("execution counts", [c.get("execution_count") for c in code])
bug = any("subdirs\n    subdirs = sorted" in "".join(c.get("source", [])) for c in cells)
print("subdirs stray line still present:", bug)

imgs, errs = 0, []
for i, c in enumerate(cells):
    for o in c.get("outputs", []):
        t = o.get("output_type")
        if t in ("display_data", "execute_result") and "image/png" in o.get("data", {}):
            imgs += 1
        if t == "error":
            tr = o.get("traceback") or []
            last = tr[-1][:160] if tr else ""
            errs.append((i, o.get("ename"), str(o.get("evalue"))[:160], last))
print("png outputs:", imgs)
print("error outputs:", errs if errs else "none")

print("\n== TEXT OUTPUTS PER CODE CELL ==")
for i, c in enumerate(cells):
    if c["cell_type"] != "code":
        continue
    texts = []
    for o in c.get("outputs", []):
        t = o.get("output_type")
        if t == "stream":
            tx = o.get("text", "")
            texts.append(tx if isinstance(tx, str) else "".join(tx))
        elif t in ("execute_result", "display_data"):
            d = o.get("data", {})
            if "text/plain" in d:
                tp = d["text/plain"]
                texts.append("[repr] " + (tp if isinstance(tp, str) else "".join(tp)))
    blob = "".join(texts)
    kinds = [o.get("output_type") for o in c.get("outputs", [])]
    if blob.strip():
        if len(blob) > 3500:
            blob = blob[:3500] + "\n...[TRUNCATED %d chars]" % (len(blob) - 3500)
        print("\n--- cell %d (exec %s) ---" % (i, c.get("execution_count")))
        print(blob)
    elif kinds:
        print("\n--- cell %d (exec %s) outputs=%s (no text) ---" % (i, c.get("execution_count"), kinds))

print("\n== MARKDOWN OUTLINE ==")
for i, c in enumerate(cells):
    if c["cell_type"] == "markdown":
        src = "".join(c.get("source", []))
        first = src.strip().splitlines()[0] if src.strip() else "(empty)"
        print("cell %d: %s" % (i, first[:90]))

print("\n== FULL TEXT: Method Discussion / Appendix markdown cells ==")
for i, c in enumerate(cells):
    if c["cell_type"] == "markdown":
        src = "".join(c.get("source", []))
        if ("Method Discussion" in src) or ("Appendix" in src):
            print("\n--- md cell %d (%d chars) ---" % (i, len(src)))
            print(src[:6000])
