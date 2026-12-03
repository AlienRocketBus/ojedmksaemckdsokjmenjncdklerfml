#!/usr/bin/env python3
"""W932 段一之判（零 token·机算·方案 W932 判据 2、6、7）：读 R1 之果（JSON：{候名, 读:{A1,候}, 单:{A1,候}, 比:[…]}），
出 B0 四门（候取代 A1）与 C 门（A1、候 二者各算）之过否与诸数。
用：python3 设定/_草/W932/判.py <R1_果.json> [--canon 过|否|待] [--废 <label> …]｜--自测（回放 W930＋机之例）
判据7：--废 所列之席（`费审.py <Run>` 工具栏 ≠1 者）先剔；外锚之 n <10 即⛔判（rc 2）；n <12 印之。canon 默「待」——第1门书「待」、⛔判否。"""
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
def 剔(rs, 废):
    return [r for r in rs if r and r.get('_label') not in 废]

def B0(果, canon, 废=()):
    a, b = 读之数(剔(果['读']['A1'], 废)), 读之数(剔(果['读']['候'], 废))
    比 = 剔(果['比'], 废)
    正 = [r['候胜'] for r in 比 if r['A先']]; 反 = [r['候胜'] for r in 比 if not r['A先']]
    门 = {
        '1 canon': {'过': True, '否': False}.get(canon, '待'),
        '2 盲比 ≥9/14·两半各 ≥4/7': sum(正) + sum(反) >= 9 and sum(正) >= 4 and sum(反) >= 4,
        '3 主尺⛔降·首放 0': None not in (a['均'], b['均']) and b['均'] >= a['均'] and b['放'] == 0,
        '4 外锚 ≥8/12 且多於 A1': b['锚上'] >= 8 and b['锚上'] > a['锚上'],
    }
    return 门, {'A1': a, '候': b, '比': {'候胜': sum(正) + sum(反), 'n': len(比), 'A先半': f'{sum(正)}/{len(正)}', '候先半': f'{sum(反)}/{len(反)}'}}

def C(果, 终, 废=()):
    """终稿第1章单读：首放 0；终欲 ≥ 比之基（终＝候：同批 A1 第1章单读之均；终＝A1：同批 A1 第1—3章之均·後续总法 段一·C）；翻 ≥11/12。"""
    s = 读之数(剔(果['单'][终], 废))
    基 = 读之数(剔(果['单']['A1'], 废)) if 终 == '候' else 读之数(剔(果['读']['A1'], 废))
    门 = {'首放 0': s['放'] == 0,
          '终欲 ≥ 基': None not in (s['均'], 基['均']) and s['均'] >= 基['均'],
          '翻 ≥11/12': s['翻'] >= 11}
    return 门, {'终': s, '基': 基}

def 自测():
    读 = json.load(open(os.path.join(W930, '读比_结果.json'), encoding='utf-8'))['果']
    量 = json.load(open(os.path.join(W930, '量具_结果.json'), encoding='utf-8'))
    甲, 乙 = 读之数(读['甲_二_修']['读']), 读之数(读['乙_三_修']['读'])
    原, 平 = 读之数(量['原']), 读之数(量['平铺'])
    assert 甲['锚上'] == 0 and 乙['锚上'] == 5, (甲, 乙)
    assert 原['放'] == 2 and 平['放'] == 5, (原, 平)
    假 = {'读': {'A1': 读['甲_二_修']['读'], '候': 读['乙_三_修']['读']},
          '单': {'A1': 读['甲_二_修']['读'], '候': 读['乙_三_修']['读']},
          '比': [{'候胜': True, 'A先': i % 2 == 0} for i in range(14)]}
    门, _ = B0(假, '待')
    assert 门['1 canon'] == '待' and 门['3 主尺⛔降·首放 0'] and not 门['4 外锚 ≥8/12 且多於 A1'] and 门['2 盲比 ≥9/14·两半各 ≥4/7'], 门
    假['比'] = [{'候胜': i < 9, 'A先': i < 7} for i in range(14)]          # 正半 7/7、反半 2/7 → 不过
    assert not B0(假, '过')[0]['2 盲比 ≥9/14·两半各 ≥4/7']
    # C：终＝A1 比 A1 之第1—3章（⛔自比）；终＝候 比同批 A1 第1章；均为 None ⛔崩
    c1, d1 = C(假, 'A1'); assert d1['基'] is not None and d1['终']['均'] == d1['基']['均']   # 回放之替身：单＝读，故等
    假2 = dict(假, 单={'A1': [], '候': []})
    c2, _ = C(假2, '候'); assert c2['终欲 ≥ 基'] is False
    # --废：剔一席後 n 降
    标 = [dict(r, _label='x%d' % i) for i, r in enumerate(读['乙_三_修']['读'])]
    assert 读之数(剔(标, {'x0'}))['n'] == 5
    print('判·自测 7/7（回放 W930：甲锚上 0/6、乙 5/6、原首放 2/12、平铺 5/6；B0 门之机 2 例；C 之基、None、--废 各 1 例）')

def 主(argv):
    果 = json.load(open(argv[0], encoding='utf-8'))
    canon = argv[argv.index('--canon') + 1] if '--canon' in argv else '待'
    废 = set(argv[argv.index('--废') + 1:]) if '--废' in argv else set()
    门, 数 = B0(果, canon, 废)
    候名 = 果.get('候名', '候')
    if 数['候']['n'] < 10 or 数['A1']['n'] < 10:
        print('⛔判：有效之席 <10（A1 %d、%s %d）——判据7：补席一回、⛔以少於十席判外锚' % (数['A1']['n'], 候名, 数['候']['n'])); return 2
    for k in ('A1', '候'):
        if 数[k]['n'] < 12: print('⚠ n<12：%s 有效 %d 席' % (k, 数[k]['n']))
    print('── B0（%s 取代 A1·四门俱过）──' % 候名)
    for k, v in 门.items(): print('  %s %s' % ({True: '✓', False: '✗'}.get(v, '…'), k))
    print('  数：%s' % json.dumps(数, ensure_ascii=False))
    for 终 in ('候', 'A1'):
        c, cs = C(果, 终, 废)
        print('── C 门中之门（若终稿＝%s）──' % (候名 if 终 == '候' else 'A1'))
        for k, v in c.items(): print('  %s %s' % ('✓' if v else '✗', k))
        print('  数：%s' % json.dumps(cs, ensure_ascii=False))
    if all(v is True for v in 门.values()):
        print('⇒ 终稿＝%s' % 候名)
    elif any(v is False for v in 门.values()):
        print('⇒ 终稿＝A1（B0 不过·照判据4 开 B）')
    else:
        print('⇒ 待 canon：第2—4门%s——%s' % ('俱过·派逻辑审二席（判据3）' if all(门[k] for k in list(门)[1:]) else '有不过', '审毕以 --canon 过|否 重跑'))
    return 0

if __name__ == '__main__':
    if sys.argv[1:] == ['--自测']:
        自测(); sys.exit()
    sys.exit(主(sys.argv[1:]))
