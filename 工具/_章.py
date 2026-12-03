# -*- coding: utf-8 -*-
"""〔1203 器之二汰〕_章（库）：正文之章号之唯一之源——章号、诸章、末章。
为何立：一稿正文之格式之闸 1203 器之二汰删（其兼管章号）；而 接棒守、心跳之解停、席在跑吗、方法坑账、账限哨、暂停令 仍须知「正文已至第几章」
  （交棒、解停、逾章之限、全书成否）——其算移此一库，⛔各抄一份。只读档名、⛔读正文之文。"""
import glob, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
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
    """→ {章号: 正文档}。"""
    d = {}
    for p in glob.glob(os.path.join(root, '正文', '*.md')):
        n = 章号(p)
        if n > 0:
            d[n] = p
    return d


def 末章(root=ROOT):
    """末一有正文之章（无正文 → 0）。"""
    return max(诸章(root) or [0])
