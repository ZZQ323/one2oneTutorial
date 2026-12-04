import json, re, html, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
base = r'D:\Projects\one2oneTutorial\.qwen\tmp'

def strip(h):
    t = re.sub(r'<[^>]+>', ' ', h or '')
    t = html.unescape(t)
    return re.sub(r'\s+', ' ', t).strip()

d = json.load(open(base + r'\ann_EE8403.json', encoding='utf-8'))
for a in d:
    if a.get('id') == 649079:
        print('== EE8403 [649079] FULL MESSAGE:')
        print(strip(a.get('message')))
        print()

d = json.load(open(base + r'\ann_EE5415_new.json', encoding='utf-8'))
for a in d:
    if a.get('id') == 648862:
        print('== EE5415 [648862] FULL MESSAGE:')
        print(strip(a.get('message')))
        print()

d = json.load(open(base + r'\ann_CS5285.json', encoding='utf-8'))
for a in d:
    if a.get('id') == 643947:
        print('== CS5285 [643947] Plan for rest of term, FULL MESSAGE:')
        print(strip(a.get('message')))
        print()

c = json.load(open(base + r'\syl_CS5285.json', encoding='utf-8'))
print('== CS5285 syllabus_body (stripped):')
print(strip(c.get('syllabus_body'))[:3000])
