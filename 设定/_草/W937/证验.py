#!/usr/bin/env python3
"""W937 环3 证验（零 token·预审 wf_8c11fad6-f77、wf_08723daf-170 之防「证无机验」）：
读审攻之果，逐条验 ills.evidence、upgrades.basis／touches、攻.missed.evidence：
源只认 圣经、正文/…md、二稿/…md、设定/…md；行须在界；证须带 ≥3 字之「」引文且在该行±3 行内（无引文即 ⚠无引文）；
touches／loop 所书之「第N章」须在 1—510。标 ✓／⚠，写 审攻_验.json 供裁。
用：python3 设定/_草/W937/证验.py <审攻_果.json>｜--自测"""
import os, re, sys, json
仓 = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
缓 = {}
源式 = r'(圣经|(?:正文|二稿|设定)/[^:：\s；;，,）)]+?\.md)[:：](\d+)'
def 档(p):
    if p not in 缓:
        f = os.path.join(仓, p)
        缓[p] = open(f, encoding='utf-8').read().split('\n') if os.path.isfile(f) else None
    return 缓[p]
def 验一(证):
    引 = re.findall(源式, 证 or '')
    if not 引: return '⚠无行号之证'
    片 = re.findall(r'[「“"]([^」”"]{3,})[」”"]', 证 or '')
    if not 片: return '⚠无引文'
    坏 = []
    for 源, n in 引:
        L = 档('设定/00_镇冢秘术_唯一总圣经.md' if 源 == '圣经' else 源); n = int(n)
        if L is None: 坏.append('%s 无此档' % 源); continue
        if not 1 <= n <= len(L): 坏.append('%s:%d 越界' % (源, n)); continue
        邻 = ''.join(L[max(0, n - 4):n + 3])
        if not any(s[:12] in 邻 for s in 片): 坏.append('%s:%d 引文不在±3行' % (源, n))
    return '✓' if not 坏 else '⚠' + '；'.join(坏)
def 验章(文):
    越 = [int(x) for x in re.findall(r'第\s*(\d+)\s*章', 文 or '') if not 1 <= int(x) <= 510]
    return '✓' if not 越 else '⚠章号越界 %s' % 越[:5]
def 验(果):
    for r in 果.get('审') or []:
        for il in r.get('ills') or []: il['证验'] = 验一(il.get('evidence'))
        for u in r.get('upgrades') or []:
            b = u.get('basis') or ''
            u['证验'] = 验一(b) if re.search(源式, b) else ('✓' if b else '⚠无据')
            u['章验'] = 验章((u.get('touches') or '') + (u.get('loop') or ''))
    for a in 果.get('攻') or []:
        for m in (a or {}).get('missed') or []:
            if isinstance(m, dict): m['证验'] = 验一(m.get('evidence'))
    return 果
def 自测():
    assert 验一('无') == '⚠无行号之证'
    assert 验一('圣经:745') == '⚠无引文'
    L = 档('设定/00_镇冢秘术_唯一总圣经.md'); s = L[744][3:12]
    assert 验一('圣经:745「%s」' % s) == '✓', s
    assert 验一('圣经:99999999「某某某」').startswith('⚠')
    二 = [f for f in os.listdir(os.path.join(仓, '二稿')) if f.endswith('.md')][0]; l = next(x for x in 档('二稿/' + 二) if len(x) > 8)
    n = 档('二稿/' + 二).index(l) + 1
    assert 验一('二稿/%s:%d「%s」' % (二, n, l[:8])) == '✓'
    assert 验章('第 600 章').startswith('⚠') and 验章('第3章') == '✓'
    print('证验·自测 6/6（无号、无引文、真证、越界、二稿之源、章号之界）')
if __name__ == '__main__':
    if sys.argv[1:] == ['--自测']: 自测(); sys.exit()
    果 = json.load(open(sys.argv[1], encoding='utf-8')); 果 = 果.get('result', 果)
    验(果)
    n = [x for r in 果['审'] for x in [il['证验'] for il in r.get('ills') or []] + [u['证验'] for u in r.get('upgrades') or []]]
    json.dump(果, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '审攻_验.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('证 %d 条：✓ %d·⚠ %d' % (len(n), sum(x == '✓' for x in n), sum(x != '✓' for x in n)))
