#!/usr/bin/env python3
"""W934 骨料（零 token·Fable 之用：席读一档即得全料，免二十余回之翻档——每回之上下文俱计费）：
出 设定/_草/W934/骨料_重造.md 与 骨料_守.md：圣经之核（一、四、七、八、十之首、十六、全书之约 4962、覆节五·以覆节为准）、
原第1—3章全文（正文/）、原第4—30章之一句之要（书脑）、读者之声之数；守者另附 约_第1-3章_写席本。
用：python3 设定/_草/W934/骨料.py｜--自测"""
import os, sys, importlib.util
根 = os.path.dirname(os.path.abspath(__file__)); 仓 = os.path.abspath(os.path.join(根, '..', '..', '..'))
def 载(名, p):
    s = importlib.util.spec_from_file_location(名, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
切 = 载('切料', os.path.join(仓, '设定/_草/W937/切料.py'))
组 = 载('组料', os.path.join(根, '组料.py'))
章名 = ['第一章', '第二章', '第三章']
def 读(p): return open(os.path.join(仓, p), encoding='utf-8').read()
def 正文(n):
    f = next(x for x in sorted(os.listdir(os.path.join(仓, '正文'))) if ('_%s_' % 章名[n - 1]) in x)
    return '### 原第%d章（正文/%s）\n%s' % (n, f, 读('正文/' + f))
def 造():
    L = 读('设定/00_镇冢秘术_唯一总圣经.md').split('\n'); H = [i for i, l in enumerate(L) if l.startswith('## ')]
    S = lambda s, 顶=None: 切.节(L, H, s, 顶)
    核 = ['## 圣经之核（行首「经N｜」＝总圣经第 N 行；覆节五与上文相抵者以覆节为准）', S(745), S(1484), S(1700), S(2123), S(2180, 4000), S(2811), S(4962),
          '### 覆节五（现行之准）', S(11494), S(11576), S(11591), S(11604), S(11619)]
    共 = ['\n'.join(核), '## 原第1—3章全文', 正文(1), 正文(2), 正文(3),
          '## 原第4—30章之一句之要（书脑）', 组.原骨单(), '## 读者之声之数', 读('设定/_草/W934/读者之声_数.md')]
    for 轴, 加 in (('重造', []), ('守', ['## 约单写席本（後文已定之事之参：可改，改则书於骨单之「设定之改」）', 读('设定/_草/W932/约_第1-3章_写席本.md')])):
        t = '# W934 骨料·%s\n' % 轴 + '\n\n'.join(共 + 加)
        t = '\n'.join(p for l in t.split('\n') for p in 切.折(l))
        open(os.path.join(根, '骨料_%s.md' % 轴), 'w', encoding='utf-8').write(t)
        print('骨料_%s.md %d 字·最长行 %d' % (轴, len(t), max(map(len, t.split('\n')))))
def 自测():
    t = 正文(1); assert t.startswith('### 原第1章') and len(t) > 3000
    for 轴 in ('重造', '守'):
        f = os.path.join(根, '骨料_%s.md' % 轴)
        if os.path.exists(f): assert max(map(len, open(f, encoding='utf-8').read().split('\n'))) <= 1500, 轴
    print('骨料·自测 2/2（原第1章可取、既出之料最长行 ≤1500）')
if __name__ == '__main__':
    自测() if sys.argv[1:] == ['--自测'] else 造()
