# -*- coding: utf-8 -*-
"""W189 第一卷剧情定稿之网页（零 token）：读 定稿.json、验_定之评.json、改记.md → 出一页 HTML。
用法：python3 设定/_草/W189/网页.py <出档>"""
import json, os, sys
D = os.path.dirname(os.path.abspath(__file__))
定 = json.load(open(os.path.join(D, '定稿.json'), encoding='utf-8'))
评 = json.load(open(os.path.join(D, '验_定之评.json'), encoding='utf-8'))
改 = open(os.path.join(D, '改记.md'), encoding='utf-8').read()
数据 = {'定': 定, '犹': [p['first_hesitate'] for p in 评], '改': 改}
js = json.dumps(数据, ensure_ascii=False).replace('</', '<\\/')
壳 = open(os.path.join(D, '网页_壳.html'), encoding='utf-8').read()
open(sys.argv[1], 'w', encoding='utf-8').write(壳.replace('/*DATA*/null', js))
print('✓ 写', sys.argv[1])
