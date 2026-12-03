#!/usr/bin/env python3
"""W937 环3.5 证验（零 token·预审二攻之防「证无机验」）：读 审设 之果，逐条取 ills.evidence 所引之「圣经:N」「正文/档:N」，
验其行存否、证文中「」所引之字（≥3 字）在该行±3 行内否；标 ✓／⚠，写 审攻_验.json 供裁。
用：python3 设定/_草/W937/证验.py <审攻_果.json>｜--自测"""
import os, re, sys, json
仓 = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
缓 = {}
def 档(p):
    if p not in 缓:
        f = os.path.join(仓, p)
        缓[p] = open(f, encoding='utf-8').read().split('\n') if os.path.isfile(f) else None
    return 缓[p]
def 验一(证):
    引 = re.findall(r'(圣经|正文/[^:：\s；;]+?\.md)[:：](\d+)', 证 or '')
    if not 引: return '⚠无行号之证'
    片 = [x for x in re.findall(r'[「“"]([^」”"]{3,})[」”"]', 证 or '')]
    坏 = []
    for 源, n in 引:
        L = 档('设定/00_镇冢秘术_唯一总圣经.md' if 源 == '圣经' else 源); n = int(n)
        if L is None: 坏.append('%s 无此档' % 源); continue
        if not 1 <= n <= len(L): 坏.append('%s:%d 越界' % (源, n)); continue
        if 片:
            邻 = ''.join(L[max(0, n - 4):n + 3])
            if not any(s[:12] in 邻 for s in 片): 坏.append('%s:%d 引文不在±3行' % (源, n))
    return '✓' if not 坏 else '⚠' + '；'.join(坏)
def 验(果):
    for r in 果.get('审') or []:
        for il in r.get('ills') or []: il['证验'] = 验一(il.get('evidence'))
    return 果
def 自测():
    assert 验一('无') == '⚠无行号之证'
    assert 验一('圣经:745') == '✓'
    assert 验一('圣经:99999999').startswith('⚠')
    print('证验·自测 3/3')
if __name__ == '__main__':
    if sys.argv[1:] == ['--自测']: 自测(); sys.exit()
    果 = json.load(open(sys.argv[1], encoding='utf-8')); 果 = 果.get('result', 果)
    验(果); n = [il['证验'] for r in 果['审'] for il in (r.get('ills') or [])]
    json.dump(果, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '审攻_验.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('证 %d 条：✓ %d·⚠ %d' % (len(n), sum(x == '✓' for x in n), sum(x != '✓' for x in n)))
