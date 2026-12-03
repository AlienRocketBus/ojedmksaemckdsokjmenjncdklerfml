#!/usr/bin/env python3
"""W934 摞判（零 token·方案 W934 判据 3、5、7）：读 摞.js 之果（{校:[批1,批2], R0:[…]}·每席有「序」＝名之次第），
算诸篇之首选率与 Borda，判门0（校）与 R0 之晋级。用：python3 设定/_草/W934/摞判.py <果.json> [--废 <label>…]｜--自测"""
import sys, json, statistics as st
B = [5, 4, 3, 2, 1]
def 计(席们, 废=()):
    见, 首, 分 = {}, {}, {}
    for r in 席们:
        if not r or r.get('_label') in 废: continue
        for i, n in enumerate(r['序']):
            见[n] = 见.get(n, 0) + 1; 分[n] = 分.get(n, 0) + B[i]
        首[r['序'][0]] = 首.get(r['序'][0], 0) + 1
    return {n: {'见': 见[n], '首': 首.get(n, 0), '首率': round(首.get(n, 0) / 见[n], 3), 'Borda': round(分[n] / 见[n], 2)} for n in 见}
def 门0(批们, 废=()):
    数 = [计(b, 废) for b in 批们]
    def 合(d):
        对 = [('乙修', 'A1'), ('A1', '原稿'), ('原稿', '平铺')]
        return sum(d[a]['Borda'] > d[b]['Borda'] for a, b in 对), d['乙修']['Borda'] > d['平铺']['Borda']
    条 = []
    for d in 数:
        n, 必 = 合(d)
        条.append(n >= 2 and 必 and d['平铺']['首'] <= 1)
    同 = set(数[0]) & set(数[1])
    σ = round(st.mean(abs(数[0][n]['Borda'] - 数[1][n]['Borda']) for n in 同), 3) if 同 else None
    return all(条), {'批': 数, 'σ': σ, '逐批过': 条}
def 晋级(R0, 废=()):
    d = 计(R0, 废)
    骨 = sorted([n for n in d if n.startswith('骨')], key=lambda n: (-d[n]['首率'], -d[n]['Borda']))
    主 = d.get('乙修', {'首率': 1.0})
    入 = [n for n in 骨 if d[n]['见'] >= 10 and d[n]['首率'] >= 主['首率']][:4]
    return 入, d
def 自测():
    def 席(序, l='x'): return {'序': 序, '_label': l}
    好 = [席(['乙修', 'A1', '基0', '原稿', '平铺']) for _ in range(12)]
    ok, x = 门0([好, 好]); assert ok and x['σ'] == 0, x
    坏 = [席(['平铺', '原稿', 'A1', '乙修', '基0']) for _ in range(12)]
    assert not 门0([好, 坏])[0]
    R0 = [席(['骨一', '乙修', '骨二', '骨三', '基1']) for _ in range(12)] + [席(['乙修', '骨二', '骨三', '骨一', '基1']) for _ in range(12)]
    入, d = 晋级(R0); assert 入 == ['骨一'] and d['骨一']['首率'] == 0.5 and d['乙修']['首率'] == 0.5, (入, d)
    assert 计([席(['a', 'b', 'c', 'd', 'e'], 'z')], {'z'}) == {}
    print('摞判·自测 4/4（门0 过与不过、σ、晋级以首率 ≥ 乙修、--废）')
if __name__ == '__main__':
    if sys.argv[1:] == ['--自测']:
        自测(); sys.exit()
    果 = json.load(open(sys.argv[1], encoding='utf-8'))
    废 = set(sys.argv[sys.argv.index('--废') + 1:]) if '--废' in sys.argv else set()
    ok, x = 门0(果['校'], 废)
    print('── 门0（校）：%s ──  σ＝%s  逐批：%s' % ('过' if ok else '⛔不过', x['σ'], x['逐批过']))
    for i, d in enumerate(x['批']):
        print('  批%d：%s' % (i + 1, '  '.join('%s %s/%s·B%s' % (n, v['首'], v['见'], v['Borda']) for n, v in sorted(d.items(), key=lambda kv: -kv[1]['Borda']))))
    if not ok:
        print('⇒ S1 尺未过校——骨擂⛔判（判据3）'); sys.exit(2)
    入, d = 晋级(果['R0'], 废)
    print('── R0 ──')
    for n, v in sorted(d.items(), key=lambda kv: (-kv[1]['首率'], -kv[1]['Borda'])):
        print('  %s 首 %s/%s（%.2f）·Borda %s' % (n, v['首'], v['见'], v['首率'], v['Borda']))
    print('⇒ 晋级（入 W935·R1）：%s' % ('、'.join(入) if 入 else '无——八骨俱⛔胜擂主之首二千字（判据5）'))
