#!/usr/bin/env python3
"""W939 判（零 token·判据 2—4）：读 构.js 之果 → 各本之 Borda（均分）、首选数、bootstrap SE（种子 7·1000 次）、
对现书（原）之配对胜率、分项（读者之模、先後之半）、二攻之均分；印胜者（Borda 第一；与第二之差 < SE 者以攻之均分定）。
用：python3 设定/_草/W939/判.py <果.json>｜--自测"""
import sys, json, random, statistics as st
def 计(席们):
    见, 分, 首 = {}, {}, {}
    for r in 席们:
        k = len(r['序'])
        for i, n in enumerate(r['序']): 见[n] = 见.get(n, 0) + 1; 分[n] = 分.get(n, 0) + (k - i)
        首[r['序'][0]] = 首.get(r['序'][0], 0) + 1
    return {n: {'Borda': round(分[n] / 见[n], 3), '首': 首.get(n, 0), '见': 见[n]} for n in 见}
def SE(席们, n, 次=1000, 种=7):
    rnd = random.Random(种); v = []
    for _ in range(次):
        d = 计([rnd.choice(席们) for _ in 席们])
        if n in d: v.append(d[n]['Borda'])
    return round(st.pstdev(v), 3) if v else 0
def 胜原(席们, n):
    同 = [r for r in 席们 if n in r['序'] and '原' in r['序']]
    return sum(r['序'].index(n) < r['序'].index('原') for r in 同), len(同)
八项 = ['鼎', '不死药', '长生', '秦始皇', '玄微', '赵阙', '骊山', '九鼎之罪']
def 失格(构席):
    """零 token 硬检：ladder 缺八项之一、或首上页 >100 → 失格之由（空＝合格）。"""
    L = 构席.get('reveal_ladder') or []
    缺 = [w for w in 八项 if not any(w in (x.get('term') or '') for x in L)]
    晚 = [x['term'] for x in L if any(w in (x.get('term') or '') for w in 八项) and (x.get('first_on_page') or 999) > 100]
    return ('缺 %s' % 缺 if 缺 else '') + ('；首见逾 100：%s' % 晚 if 晚 else '')
def 判(果):
    废 = {x['席'] for x in 果.get('构') or [] if 失格(x)}
    席们 = [dict(r, 序=[n for n in r['序'] if n not in 废]) for r in (果.get('读') or []) if r and len(set(r['序'])) == len(r['序'])]
    d = 计(席们)
    攻 = {}
    for a in 果.get('攻') or []:
        for p in (a or {}).get('per') or []: 攻.setdefault(p['seat'], []).append(p['score'])
    均 = {k: sum(v) / len(v) for k, v in 攻.items()}
    新 = sorted([n for n in d if n != '原'], key=lambda n: -d[n]['Borda'])
    if not 新: return None, d, 均, 席们
    胜 = 新[0]
    if len(新) > 1 and d[新[0]]['Borda'] - d[新[1]]['Borda'] < SE(席们, 新[0]):
        胜 = max(新[:2], key=lambda n: 均.get(n, 0))
    return 胜, d, 均, 席们
def 自测():
    def 席(序, l='读·1·opus·x'): return {'序': 序, '_label': l}
    a = [席(['一', '二', '原']) for _ in range(10)] + [席(['二', '一', '原']) for _ in range(2)]
    胜, d, 均, _ = 判({'读': a, '攻': []}); assert 胜 == '一' and d['一']['首'] == 10
    b = [席(['一', '二', '原'])] * 6 + [席(['二', '一', '原'])] * 6
    胜, *_ = 判({'读': b, '攻': [{'per': [{'seat': '二', 'score': 90}, {'seat': '一', 'score': 60}]}]}); assert 胜 == '二'   # 并列以攻分定
    assert 胜原(a, '一') == (12, 12) and SE(a, '一') == SE(a, '一')
    assert 失格({'reveal_ladder': [{'term': w, 'first_on_page': 5} for w in 八项]}) == '' and '缺' in 失格({'reveal_ladder': []}) and '逾' in 失格({'reveal_ladder': [{'term': w, 'first_on_page': 300} for w in 八项]})
    print('判·自测 4/4（失格之硬检、Borda 第一、并列以攻分定、胜原之配对与 SE 种子定）')
if __name__ == '__main__':
    if sys.argv[1:] == ['--自测']: 自测(); sys.exit()
    果 = json.load(open(sys.argv[1], encoding='utf-8')); 果 = 果.get('result', 果)
    for x in 果.get('构') or []:
        print('  席%s（%s）字 %d%s' % (x['席'], x.get('模'), len(x.get('outline') or ''), ('·⛔失格：' + 失格(x)) if 失格(x) else ''))
    胜, d, 均, 席们 = 判(果)
    for n, v in sorted(d.items(), key=lambda kv: -kv[1]['Borda']):
        w, m = 胜原(席们, n) if n != '原' else (0, 0)
        分 = {}
        print('  %s Borda %.2f（SE %.2f）·首 %d/%d·胜原 %d/%d·%s攻均 %s' % (n, v['Borda'], SE(席们, n), v['首'], v['见'], w, m, 分, round(均.get(n, 0), 1)))
    print('  （设计席之模：%s——模与纲混杂，只作参照、⛔定执笔之默认）' % {x['席']: x.get('模') for x in 果.get('构') or []})
    print('⇒ 胜：%s%s' % (胜, '' if 胜 and 胜原(席们, 胜)[0] * 2 > 胜原(席们, 胜)[1] else '——⚠ 未胜现书（判据：须胜原，否则本程失效）'))
