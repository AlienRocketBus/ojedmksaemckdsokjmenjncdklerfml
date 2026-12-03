# -*- coding: utf-8 -*-
"""硬闸·单一真源（2026-09-01 立；1203 器之大汰削）

★今只守三类之格（1203 作者令「伤书的……全都给我废掉」）：
　①半角标点（, : ; ? ! " '）；②英文字母；③段间空行（段末之後须空一行）。
★★破折、五逗、禁抖、章号入正文、叠词、永禁词、亮点诸格俱去——其格逼文就范、伤书，⛔复立。

【用法】
    from 硬闸 import 硬项
    hard = 硬项(全文)          # → {格名: 处数}
    处 = 硬项之处(全文)        # → [(格, 段, 行, 片, 位)]（其数逐格＝硬项）
    python3 工具/硬闸.py 第N章档｜N｜--全书
"""
import os as _o, sys as _s
_s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__)))
try:
    import _账  # 跑账·自记（工具/跑账.py）
except Exception:
    pass
import io, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

_字格 = (('半角逗', ','), ('半角冒', ':'), ('半角分', ';'), ('半角问', '?'),
        ('半角叹', '!'), ('半角引号', '"'), ('半角撇', "'"))
_空行式 = re.compile(r'[。！？”＊]\n(?!\n)[^\n]')


def 拆(txt):
    """→ (body, 题行之末之偏移)：剥去章题那一行（不剥则题行之後即算段间空行病）；【本章亮点】以下係列行，⛔算段间空行。"""
    prose = txt.split('【本章亮点】')[0]
    m = re.match(r'^.*?第.+?章[^\n]*\n', prose, flags=re.S)
    b0 = m.end() if m else 0
    return prose[b0:], b0


def 硬项(txt):
    body, _ = 拆(txt)
    d = {格: txt.count(c) for 格, c in _字格}
    d['英文'] = len(re.findall(r'[A-Za-z]', txt))
    d['段间空行病'] = len(_空行式.findall(body))
    return d


def 硬项之处(txt):
    """→ [(格, 段, 行, 片, 位)]：段 恒「白文」；行 1 起；片 为前後十二字；位 为档内之偏移。每格之条数＝硬项()之数。"""
    body, b0 = 拆(txt)
    处 = []

    def 记(格, 位):
        行 = txt.count('\n', 0, 位) + 1
        a = txt.rfind('\n', 0, 位) + 1
        z = txt.find('\n', 位)
        z = len(txt) if z < 0 else z
        l, r = max(a, 位 - 12), min(z, 位 + 13)
        片 = ('…' if l > a else '') + txt[l:r] + ('…' if r < z else '')
        处.append((格, '白文', 行, 片, 位))

    for 格, c in _字格:
        i = txt.find(c)
        while i >= 0:
            记(格, i)
            i = txt.find(c, i + 1)
    for x in re.finditer(r'[A-Za-z]', txt):
        记('英文', x.start())
    for x in _空行式.finditer(body):
        记('段间空行病', b0 + x.start())
    return 处


def 处之印(处, 只=None, 缩='  '):
    """→ 行之列：同行同格者合为 ×n（片至多三）。"""
    组 = {}
    for 格, 段, 行, 片, 位 in sorted(处, key=lambda x: x[4]):
        if 只 is not None and 格 not in 只:
            continue
        e = 组.setdefault((段, 行, 格), [0, []])
        e[0] += 1
        if 片 not in e[1]:
            e[1].append(片)
    出 = []
    for (段, 行, 格), (n, 片们) in 组.items():
        片文 = ('／'.join(片们[:3]) + ('／…' if len(片们) > 3 else '')).replace('\n', '⏎')
        出.append('%s%s L%d %s%s：%s' % (缩, 段, 行, 格, ('×%d' % n if n > 1 else ''), 片文))
    return 出


_CN = {'零': 0, '一': 1, '二': 2, '两': 2, '三': 3, '四': 4, '五': 5, '六': 6, '七': 7, '八': 8, '九': 9}


def 章号(path):
    """由档名取章号。认不出者返 -1。"""
    m = re.search(r'第([零一二三四五六七八九十百千]+)章', os.path.basename(path))
    if not m:
        return -1
    total, num = 0, 0
    for ch in m.group(1):
        if ch in _CN:
            num = _CN[ch]
        elif ch in '十百千':
            total += (num or 1) * {'十': 10, '百': 100, '千': 1000}[ch]
            num = 0
    return total + num


def 诸章(root=ROOT):
    """→ {章号: 正文档}（1203 器之大汰：亮点对表 已删，其 诸章 移此·含拍／字数闸／息日链 取之）。"""
    import glob
    d = {}
    for p in glob.glob(os.path.join(root, '正文', '*.md')):
        n = 章号(p)
        if n > 0:
            d[n] = p
    return d


def 末章(root=ROOT):
    """末一有正文之章（1203：自走 已删，其 末章 移此·接棒守／暂停令取之）。"""
    return max(诸章(root) or [0])


def 报(txt):
    return {k: v for k, v in 硬项(txt).items() if v}


if __name__ == '__main__':
    import glob
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == '--全书':
        红 = {}
        for f in sorted(glob.glob(os.path.join(ROOT, '正文', '*.md'))):
            for k, v in 报(io.open(f, encoding='utf-8').read()).items():
                红.setdefault(k, [0, 0])
                红[k][0] += 1
                红[k][1] += v
        print('════ 硬闸 · 全书回灌（半角七格·英文·段间空行）════')
        if not 红:
            print('  ✓ 九格全零。')
        for k, v in sorted(红.items(), key=lambda x: -x[1][1]):
            print('  %-12s %3d 章｜%5d 处' % (k, v[0], v[1]))
    else:
        arg = sys.argv[1] if len(sys.argv) > 1 else None
        if arg and arg.isdigit() and not os.path.exists(arg):
            _hit = next((f for f in sorted(glob.glob(os.path.join(ROOT, '正文', '*.md'))) if 章号(f) == int(arg)), None)
            if _hit is None:
                print('⛔ 硬闸：正文里找不着第%s章' % arg)
                sys.exit(2)
            arg = _hit
        print(json.dumps(硬项(io.open(arg, encoding='utf-8').read()) if arg else {}, ensure_ascii=False, indent=1))
