#!/usr/bin/env python3
"""W932 段一之判（零 token·机算·方案 W932 判据 2、5）：读 R1 之果（JSON），出 B0 四门与 C 门之过否与诸数。
用：python3 设定/_草/W932/判.py <R1_果.json> [--canon 过|否]｜--自测（回放 W930 之 读比_结果.json、量具_结果.json）"""
import sys, os, json, statistics as st
根 = os.path.dirname(os.path.abspath(__file__))
W930 = os.path.join(根, '..', 'W930')

def 放(r):  return any(p['go'] == '放' for p in r['pages'])
def 锚上(r): return r['anchor'] in ('相当', '胜')
def 读之数(rs):
    rs = [r for r in rs if r]
    fd = [r['final_desire'] for r in rs]
    return {'n': len(rs), '均': round(st.mean(fd), 2) if fd else None, '放': sum(放(r) for r in rs),
            '翻': sum(r['next'] == '翻' for r in rs), '锚上': sum(锚上(r) for r in rs)}

def B0(果, canon):
    a, b = 读之数(果['读']['A1']), 读之数(果['读']['乙修'])
    比 = [r for r in 果['比'] if r]
    正 = [r['乙胜'] for r in 比 if r['A先']]; 反 = [r['乙胜'] for r in 比 if not r['A先']]
    门 = {
        '1 canon': canon == '过',
        '2 盲比 ≥9/14·两半各 ≥4/7': sum(正) + sum(反) >= 9 and sum(正) >= 4 and sum(反) >= 4,
        '3 主尺⛔降·首放 0': b['均'] is not None and a['均'] is not None and b['均'] >= a['均'] and b['放'] == 0,
        '4 外锚 ≥8/12 且 > A1': b['锚上'] >= 8 and b['锚上'] > a['锚上'],
    }
    return 门, {'A1': a, '乙修': b, '比': {'乙胜': sum(正) + sum(反), 'n': len(比), 'A先半': f'{sum(正)}/{len(正)}', '乙先半': f'{sum(反)}/{len(反)}'}}

def C(果, 终):
    s = 读之数(果['单'][终]); a = 读之数(果['单']['A1'])
    return {'首放 0': s['放'] == 0, '终欲 ≥ 同批 A1 第1章': s['均'] >= a['均'], '翻 ≥11/12': s['翻'] >= 11}, {'终': s, 'A1': a}

def 自测():
    读 = json.load(open(os.path.join(W930, '读比_结果.json'), encoding='utf-8'))['果']
    量 = json.load(open(os.path.join(W930, '量具_结果.json'), encoding='utf-8'))
    甲, 乙 = 读之数(读['甲_二_修']['读']), 读之数(读['乙_三_修']['读'])
    原, 平 = 读之数(量['原']), 读之数(量['平铺'])
    assert 甲['锚上'] == 0 and 乙['锚上'] == 5, (甲, 乙)
    assert 原['放'] == 2 and 平['放'] == 5, (原, 平)
    # B0 之机：以 W930 之乙对甲为 A1／乙修 之替身，门 3 应过（7.33≥6.5、首放 0）、门 4 应不过（5 < 8）
    假 = {'读': {'A1': 读['甲_二_修']['读'], '乙修': 读['乙_三_修']['读']},
          '比': [{'乙胜': True, 'A先': i % 2 == 0} for i in range(14)]}
    门, _ = B0(假, '过')
    assert 门['3 主尺⛔降·首放 0'] and not 门['4 外锚 ≥8/12 且 > A1'] and 门['2 盲比 ≥9/14·两半各 ≥4/7'], 门
    假['比'] = [{'乙胜': i < 9, 'A先': i < 7} for i in range(14)]          # 正半 7/7、反半 2/7 → 不过
    assert not B0(假, '过')[0]['2 盲比 ≥9/14·两半各 ≥4/7']
    print('判·自测 4/4（回放 W930：甲锚上 0/6、乙 5/6、原首放 2/12、平铺 5/6；B0 门之机 2 例）')

if __name__ == '__main__':
    if sys.argv[1:] == ['--自测']:
        自测(); sys.exit()
    果 = json.load(open(sys.argv[1], encoding='utf-8'))
    canon = sys.argv[sys.argv.index('--canon') + 1] if '--canon' in sys.argv else '待'
    门, 数 = B0(果, canon)
    print('── B0（乙修取代 A1·四门俱过）──')
    for k, v in 门.items(): print('  %s %s' % ('✓' if v else '✗', k))
    print('  数：%s' % json.dumps(数, ensure_ascii=False))
    终 = '乙修' if all(门.values()) else 'A1'
    c, cs = C(果, 终)
    print('── C 门中之门（终稿＝%s）──' % 终)
    for k, v in c.items(): print('  %s %s' % ('✓' if v else '✗', k))
    print('  数：%s' % json.dumps(cs, ensure_ascii=False))
