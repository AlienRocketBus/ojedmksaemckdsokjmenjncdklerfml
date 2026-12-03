#!/usr/bin/env python3
"""W932 环8：终稿（稿/<名>.md·三章以「# 第X章 题」分）→ 二稿/镇冢秘术_第X章_题.md（与 正文/ 同名同构：《镇冢秘术》、章题行「第X章　题」）。⛔动 正文/。
用：python3 设定/_草/W932/落.py <稿名>"""
import sys, os, re
根 = os.path.dirname(os.path.abspath(__file__)); 仓 = os.path.abspath(os.path.join(根, '..', '..', '..'))
t = open(os.path.join(根, '稿', sys.argv[1] + '.md'), encoding='utf-8').read()
段 = re.split(r'(?m)^# (第[一二三]章) (\S+)\s*$', t)[1:]
assert len(段) == 9, len(段)
os.makedirs(os.path.join(仓, '二稿'), exist_ok=True)
for i in range(0, 9, 3):
    号, 题, 文 = 段[i], 段[i + 1], 段[i + 2].strip('\n')
    p = os.path.join(仓, '二稿', '镇冢秘术_%s_%s.md' % (号, 题))
    assert os.path.exists(os.path.join(仓, '正文', os.path.basename(p))), p
    open(p, 'w', encoding='utf-8').write('《镇冢秘术》\n\n%s　%s\n\n%s\n' % (号, 题, 文))
    print('✓', os.path.relpath(p, 仓), len(re.sub(r'\s', '', 文)), '字')
