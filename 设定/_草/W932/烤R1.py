#!/usr/bin/env python3
"""W932 R1 之烤：A1、乙修 各切三章（读料.py 之 净、切）→ 页；第1章单切 → 单；嵌 R1.js 之 /*ARGS*/ → 出档（scratchpad）。
用：python3 设定/_草/W932/烤R1.py <出.js> [候之稿名·默 乙修]"""
import sys, os, re, json, importlib.util
根 = os.path.dirname(os.path.abspath(__file__))
s = importlib.util.spec_from_file_location('读料', os.path.join(根, '..', 'W930', '读料.py')); 读料 = importlib.util.module_from_spec(s); s.loader.exec_module(读料)
def 三章(p):
    t = open(p, encoding='utf-8').read()
    段 = re.split(r'(?m)^# 第', t)[1:]
    assert len(段) == 3, (p, len(段))
    return [读料.净('# 第' + x) for x in 段]
候名 = sys.argv[2] if len(sys.argv) > 2 else '乙修'
A = {'候名': 候名, '页': {}, '单': {}, '单字': {}}
for 键, 名 in (('A1', 'A1'), ('候', 候名)):
    c = 三章(os.path.join(根, '稿', 名 + '.md'))
    A['页'][键] = 读料.切(c)
    A['单'][键] = 读料.切(c[:1])
    A['单字'][键] = '%d' % round(sum(map(len, c[0])), -2)
t = open(os.path.join(根, 'R1.js'), encoding='utf-8').read().replace('/*ARGS*/', 'const A = ' + json.dumps(A, ensure_ascii=False))
open(sys.argv[1], 'w', encoding='utf-8').write(t)
print({k: len(v) for k, v in A['页'].items()}, {k: len(v) for k, v in A['单'].items()}, A['单字'])
