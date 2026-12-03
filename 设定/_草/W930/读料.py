#!/usr/bin/env python3
"""W930 读料：第1—3章去名统一格式（剥章题、【本章亮点】以後、「＊」行），按约 3000 字切页，出 JSON（Workflow args 之 pages）。
用：python3 设定/_草/W930/读料.py <档1> <档2> <档3> > 出.json ；--自测"""
import sys, json, re
页宽 = 3000
def 净(t):
    t = t.split('【本章亮点】')[0]
    行 = [l.rstrip() for l in t.splitlines()]
    行 = [l for l in 行 if l.strip() and not l.lstrip().startswith('#') and l.strip() != '＊' and not re.fullmatch(r'《[^》]+》', l.strip()) and not re.match(r'^第[一二三四五六七八九十百零\d]+章', l.strip())]
    return 行
def 切(诸章):
    页, 今, 数 = [], [], 0
    for i, 章 in enumerate(诸章):
        今.append('（%s）' % '一二三'[i]); 
        for l in 章:
            今.append(l); 数 += len(l)
            if 数 >= 页宽:
                页.append('\n'.join(今)); 今, 数 = [], 0
    if 今: 页.append('\n'.join(今))
    return 页
def 自测():
    p = 切([净('第一章 某\n' + '甲' * 2000 + '\n' + '乙' * 1500), ['丙' * 10]])
    assert len(p) == 2 and '第一章' not in ''.join(p) and p[0].startswith('（一）'), p
    assert 净('《书》\n') == []
    assert 净('# 题\n第一章 地窖\n正文一\n＊\n正文二\n【本章亮点】x\ny') == ['正文一', '正文二']
    print('自测 2/2')
if __name__ == '__main__':
    if sys.argv[1:] == ['--自测']: 自测(); sys.exit()
    诸 = [净(open(f, encoding='utf-8').read()) for f in sys.argv[1:]]
    页 = 切(诸)
    json.dump({'pages': 页, 'chars': [sum(map(len, c)) for c in 诸]}, sys.stdout, ensure_ascii=False)
