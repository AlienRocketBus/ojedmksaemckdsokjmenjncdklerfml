#!/usr/bin/env python3
"""W934 摞判（零 token·方案 W934 判据 3、5、7）：读 摞.js 之果（{校:[批1,批2], 门0, R0:[…], 骨单:[…]}·每席有「序」＝名之次第），
判门0（校）、R0 首页之支之晋级（对乙修之配对胜率严格 >0.5、按 Borda 取前四、与第四之差 < SE 者并列）、骨单之支之第一（对原骨配对胜率 >0.5）。
用：python3 设定/_草/W934/摞判.py <果.json> [--run wf_…] [--废 <label>…]｜--自测
--run：自 `费审.py <Run>` 机剔工具 ≠1 之席；rank 有重者亦剔。σ 之口径＝四固定样 Borda 之 bootstrap SE（种子定）。"""
import sys, os, json, random, statistics as st, subprocess
仓 = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
def 剔(席们, 废):
    有, 弃 = [], []
    for r in 席们 or []:
        if not r: continue
        if r.get('_label') in 废 or len(set(r['序'])) != len(r['序']): 弃.append(r.get('_label')); continue
        有.append(r)
    return 有, 弃
def 计(有):
    见, 首, 分 = {}, {}, {}
    for r in 有:
        k = len(r['序'])
        for i, n in enumerate(r['序']):
            见[n] = 见.get(n, 0) + 1; 分[n] = 分.get(n, 0) + (k - i)
        首[r['序'][0]] = 首.get(r['序'][0], 0) + 1
    return {n: {'见': 见[n], '首': 首.get(n, 0), 'Borda': round(分[n] / 见[n], 3)} for n in 见}
def 配对(有, a, b):
    同 = [r for r in 有 if a in r['序'] and b in r['序']]
    胜 = sum(r['序'].index(a) < r['序'].index(b) for r in 同)
    return 胜, len(同)
def SE(有, n, 次=400, 种=7):
    rnd = random.Random(种); 值 = []
    for _ in range(次):
        样 = [rnd.choice(有) for _ in 有]
        d = 计(样)
        if n in d: 值.append(d[n]['Borda'])
    return round(st.pstdev(值), 3) if 值 else None
def 门0批(有):
    基上 = sum(1 for r in 有 for 基 in [next((x for x in r['序'] if x.startswith('基')), None)] if 基 and r['序'].index(基) < r['序'].index('平铺'))
    d = 计(有)
    return (len(有) >= 10 and 配对(有, '乙修', '平铺')[0] >= 9 and 基上 >= 9
            and d.get('乙修', {}).get('首', 0) > d.get('平铺', {}).get('首', 0))
def 晋级(有, 主='乙修', 前=4):
    d = 计(有)
    合 = []
    for n in d:
        if n == 主 or n.startswith('基'): continue
        w, m = 配对(有, n, 主)
        if m >= 10 and w / m > 0.5: 合.append(n)
    合.sort(key=lambda n: -d[n]['Borda'])
    入 = 合[:前]
    if len(合) > 前:
        se = SE(有, 合[前 - 1]) or 0
        入 += [n for n in 合[前:] if d[合[前 - 1]]['Borda'] - d[n]['Borda'] < se]
    return 入, d
def 模型之判(有):
    # 判据9：Fable（骨一、骨四）对 Opus（对一、对四）。须俱合：合计 ≥29/48（有效 ≥40）；二骨各自 Fable 胜率 >0.5；
    # 读者之二半（Fable 读／Opus 读）各自 >0.5；先读之二半（Fable 稿居前／Opus 稿居前）各自 >0.5——否则「未分」，W935 执笔照 Opus（书「Fable 未证劣」）
    def 率(sub):
        w = m = 0
        for a, b in (('骨一', '对一'), ('骨四', '对四')):
            x, y = 配对(sub, a, b); w += x; m += y
        return w, m
    胜, 共 = 率(有)
    分 = {'骨一': 配对(有, '骨一', '对一'), '骨四': 配对(有, '骨四', '对四'),
          'Fable读': 率([r for r in 有 if '·fable·' in r.get('_label', '')]), 'Opus读': 率([r for r in 有 if '·opus·' in r.get('_label', '')]),
          'F稿前': 率([r for r in 有 if r['名们'].index('骨一') < r['名们'].index('对一')] if 有 and '名们' in 有[0] else []),
          'O稿前': 率([r for r in 有 if r['名们'].index('骨一') > r['名们'].index('对一')] if 有 and '名们' in 有[0] else [])}
    合 = 共 >= 40 and 胜 * 48 >= 29 * 共 and all(m and w / m > 0.5 for k, (w, m) in 分.items() if m)
    return 胜, 共, ('Fable' if 合 else ('未分' if 胜 * 2 >= 共 else 'Opus')), 分
def 费审之废(run):
    o = subprocess.run([sys.executable, '工具/费审.py', run], cwd=仓, capture_output=True, text=True).stdout
    废 = set()
    for l in o.split('\n'):
        f = l.split()
        if len(f) > 3 and ('·' in f[0]) and f[2].isdigit() and f[2] != '1': 废.add(f[0])
    return 废
def 自测():
    def 席(序, l='x'): return {'序': 序, '_label': l}
    好 = [席(['乙修', '基0', 'A1', '原稿', '平铺']) for _ in range(12)]
    assert 门0批(剔(好, set())[0])
    坏 = [席(['平铺', '原稿', 'A1', '乙修', '基0']) for _ in range(12)]
    assert not 门0批(剔(坏, set())[0])
    有, 弃 = 剔([席(['a', 'a', 'b', 'c', 'd'], 'dup')] + 好, set()); assert 弃 == ['dup'] and len(有) == 12
    R0 = [席(['骨一', '乙修', '骨二', '骨三', '基1']) for _ in range(12)] + [席(['乙修', '骨二', '骨三', '骨一', '基1']) for _ in range(12)]
    入, d = 晋级(R0); assert 入 == [], (入, d)                          # 骨一 对乙修 12/24＝0.5 ⛔过（严格 >0.5）
    R0b = R0 + [席(['骨一', '乙修', '骨二', '骨三', '基1'])]
    入, _ = 晋级(R0b); assert 入 == ['骨一'], 入
    assert SE(好, '乙修') == SE(好, '乙修')                              # 种子定
    单 = [席(['一', '原', '二', '三']) for _ in range(12)]
    入单, _ = 晋级(单, 主='原', 前=1); assert 入单 == ['一'], 入单
    def 对席(序, l): return {'序': 序, '_label': l, '名们': 序}
    好对 = [对席(['骨一', '骨四', '乙修', '对一', '对四'], '对·%d·%s·x' % (k, ('opus', 'fable')[k % 2])) for k in range(24)]
    assert 模型之判(好对)[2] == 'Fable'
    偏 = [对席(['骨一', '骨四', '乙修', '对一', '对四'] if k < 12 else ['对一', '对四', '乙修', '骨一', '骨四'], '对·%d·opus·x' % k) for k in range(24)]
    assert 模型之判(偏)[2] != 'Fable'                                      # 全随先读者胜：先读之二半不俱 >0.5 ⇒ ⛔判 Fable
    print('摞判·自测 7/7（模型对之判、门0 过与不过、rank 重者剔、严格 >0.5、并 0.5 ⛔过、SE 种子定、骨单之支）')
def 印(名, d, 有, 主):
    for n, v in sorted(d.items(), key=lambda kv: -kv[1]['Borda']):
        w, m = 配对(有, n, 主) if n != 主 else (0, 0)
        print('  %s Borda %.2f·首 %d/%d%s' % (n, v['Borda'], v['首'], v['见'], ('·胜%s %d/%d' % (主, w, m)) if m else ''))
if __name__ == '__main__':
    if sys.argv[1:] == ['--自测']:
        自测(); sys.exit()
    果 = json.load(open(sys.argv[1], encoding='utf-8')); 果 = 果.get('result', 果)
    废 = set(sys.argv[sys.argv.index('--废') + 1:]) if '--废' in sys.argv else set()
    if '--run' in sys.argv: 废 |= 费审之废(sys.argv[sys.argv.index('--run') + 1])
    批 = [剔(b, 废) for b in 果['校']]
    ok = all(门0批(有) for 有, _ in 批)
    合 = [r for 有, _ in 批 for r in 有]
    σ = {n: SE(合, n) for n in ('乙修', 'A1', '原稿', '平铺')}
    print('── 门0（校）：%s ──  σ（bootstrap SE·四固定样）＝%s  剔：%s' % ('过' if ok else '⛔不过', σ, [x for _, 弃 in 批 for x in 弃]))
    for i, (有, _) in enumerate(批):
        print(' 批%d：' % (i + 1)); 印('', 计(有), 有, '平铺')
    if not ok or not 果.get('R0'):
        print('⇒ S1 尺未过校——R0 ⛔判（判据3）'); sys.exit(2)
    有, 弃 = 剔(果['R0'], 废)
    入, d = 晋级(有)
    print('── R0 首页之支（剔 %d）──' % len(弃)); 印('', d, 有, '乙修')
    位 = {}
    for r in 有:
        for i, n in enumerate(r['名们']): 位.setdefault(n, [0] * 5)[i] += 1
    print('  位之分布：%s' % {n: v for n, v in sorted(位.items())})
    有单, 弃单 = 剔(果.get('骨单'), 废)
    入单, d单 = 晋级(有单, 主='原', 前=1)
    print('── 骨单之支（剔 %d）──' % len(弃单)); 印('', d单, 有单, '原')
    旁p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '骨之旁.json')
    旁 = json.load(open(旁p, encoding='utf-8')) if os.path.exists(旁p) else {}
    并 = list(dict.fromkeys(入 + ['骨' + n for n in 入单]))
    print('⇒ 首页之支晋级：%s｜骨单之支保一：%s' % (入 or '无', 入单 or '无'))
    print('⇒ 晋级（入 W935·R1）：%s' % ('、'.join(并) if 并 else '无——七骨俱⛔胜擂主（判据5）'))
    有对, 弃对 = 剔(果.get('模型对'), 废)
    if 有对:
        胜, 共, 择, 分 = 模型之判(有对)
        print('── 模型对（剔 %d）：Fable 胜 %d/%d 对 ⇒ %s（判据9）' % (len(弃对), 胜, 共, {'Fable': 'W935 执笔用 Fable', 'Opus': 'W935 执笔用 Opus', '未分': '未分——W935 执笔照 Opus（Fable 未证劣）'}[择]))
        print('  分：%s' % {k: '%d/%d' % v for k, v in 分.items()}); 印('', 计(有对), 有对, '乙修')
        有单对, _ = 剔(果.get('对单'), 废)
        if 有单对:
            w = sum(配对(有单对, a, b)[0] for a, b in (('骨一', '对一'), ('骨四', '对四'))); m = sum(配对(有单对, a, b)[1] for a, b in (('骨一', '对一'), ('骨四', '对四')))
            print('  造骨之比（对单·十二席）：Fable 骨单胜 %d/%d' % (w, m))
    for n in 并:
        x = 旁.get(n.lstrip('骨'), {})
        print('  %s：轴 %s·tail %s·受动 %s' % (n, x.get('轴'), x.get('tail_class'), (x.get('affected') or '')[:80]))
