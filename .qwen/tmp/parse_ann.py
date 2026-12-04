import json, re, html, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
base = r'D:\Projects\one2oneTutorial\.qwen\tmp'
courses = [('CS5285','ann_CS5285.json'),('EE5609','ann_EE5609.json'),('EE8403','ann_EE8403.json'),('EE5415','ann_EE5415_new.json')]
pat = re.compile(r'(?i)(exam|cheat|open.?book|closed|hand.?writ|A4|double.?sid|single.?sid|sheet|calculator|aid|material)')
for course, fn in courses:
    path = base + '\\' + fn
    try:
        data = json.load(open(path, encoding='utf-8'))
    except Exception as e:
        print('== ' + course + ' PARSE FAIL: ' + repr(e)); continue
    if isinstance(data, dict):
        print('== ' + course + ' NOT A LIST (API error?): ' + json.dumps(data, ensure_ascii=False)[:300]); continue
    print('== ' + course + ': ' + str(len(data)) + ' announcements since 2026-11-01')
    for a in data:
        print('  [%s] %s %s' % (a.get('id'), str(a.get('posted_at') or '?')[:10], str(a.get('title'))))
    n = 0
    for a in data:
        msg = a.get('message') or ''
        if pat.search(msg):
            n += 1
            text = re.sub(r'<[^>]+>', ' ', msg)
            text = html.unescape(text)
            text = re.sub(r'\s+', ' ', text).strip()
            print('  -- MATCH [%s] %s (%s):' % (a.get('id'), a.get('title'), str(a.get('posted_at') or '?')[:10]))
            print('     ' + text[:1500])
            if n >= 8:
                print('     ...(more matches truncated)')
                break
    if n == 0:
        print('  (no keyword-matched announcement)')
    print()
