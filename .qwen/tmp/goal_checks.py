import re, json, io, os, sys
sys.stdout.reconfigure(encoding='utf-8')
base = r"D:\Projects\one2oneTutorial\cityU\EE5609"
srcs = [base + r"\mid1\mid1_错题本.md", base + r"\mid2\mid2_错题本.md", base + r"\.pass_all_exams\errors.jsonl"]
ids = set()
for f in srcs:
    ids |= set(re.findall(r'P\d+', io.open(f, encoding='utf-8').read()))
order = lambda x: int(x[1:])
merged_p = base + r"\期末错题本_合并版.md"
if not os.path.exists(merged_p):
    print(f"merged file not yet created; source ids ({len(ids)}):")
    print(', '.join(sorted(ids, key=order)))
else:
    merged_ids = set(re.findall(r'P\d+', io.open(merged_p, encoding='utf-8').read()))
    missing = sorted((i for i in ids if i not in merged_ids), key=order)
    print(f"source ids: {len(ids)}, merged ids: {len(merged_ids)}, missing: {missing}")

st = json.load(io.open(base + r"\.pass_all_exams\state.json", encoding='utf-8'))
pending = sorted((k for k, v in st['points'].items() if v['status'] == 'pending'), key=order)
plan_p = base + r"\期末最后一轮复习计划.md"
if not os.path.exists(plan_p):
    print(f"plan not yet created; pending ({len(pending)}): {', '.join(pending)}")
else:
    plan_ids = set(re.findall(r'P\d+', io.open(plan_p, encoding='utf-8').read()))
    mp = [p for p in pending if p not in plan_ids]
    print(f"pending: {len(pending)}, missing in plan: {mp}")
