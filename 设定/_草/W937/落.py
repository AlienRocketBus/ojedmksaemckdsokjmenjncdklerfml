#!/usr/bin/env python3
"""W937 落（零 token·预审 wf_08723daf-170 之防「落之器与取果之法」）：
  审 <审攻 Run 之 result.json>  → 校四角俱在（缺:true 者印出）、写 审攻_果.json（证验.py 再读之）
  裁 <裁 Run 之 result.json>    → 写 设定/设定升级_W937.md（text）与 设定/设定升级_W937_约.json（约＋弃）；
                                  校 src_ids 俱在审攻_验、证验带 ⚠ 者⛔在约；机判「触开篇」（章落 1—30、first3、或所动圣经节含 一／三／七 者，opening_dep 一律改为「触开篇」，⛔直入 W935 之核）
用：python3 设定/_草/W937/落.py 审|裁 <json>｜--自测"""
import os, re, sys, json
根 = os.path.dirname(os.path.abspath(__file__)); 仓 = os.path.abspath(os.path.join(根, '..', '..', '..'))
def 读(p):
    x = json.load(open(p, encoding='utf-8')); return x.get('result', x)
def 落审(果):
    缺 = [r['角'] for r in 果.get('审') or [] if r.get('缺')]
    角 = [r['角'] for r in 果.get('审') or []]
    坏 = (['缺角 %s' % 缺] if 缺 else []) + ([] if len(角) == 4 else ['角只 %s' % 角]) + ([] if 果.get('攻') else ['无攻之果'])
    return 坏
def 触开篇(u):
    章 = u.get('chapters') or []
    return bool((章 and min(章) <= 30) or u.get('first3') or re.search(r'(?:^|[^十])[一三七](?:、|节)', u.get('bible_secs') or ''))
def 落裁(裁, 验):
    坏, 审id, 坏id = [], set(), set()
    for r in 验.get('审') or []:
        for i, u in enumerate(r.get('upgrades') or []):
            k = '%s-%d' % (r['角'], i + 1); 审id.add(k)
            if u.get('证验', '✓') != '✓' or u.get('章验', '✓') != '✓': 坏id.add(k)
    for n, a in enumerate(验.get('攻') or []):
        for j, _ in enumerate((a or {}).get('missed') or []): 审id.add('攻-%s-%d' % (('闭环', '好看')[n], j + 1))
    for u in 裁.get('pacts') or []:
        for s in u.get('src_ids') or [u.get('id')]:
            if s not in 审id: 坏.append('约 %s 之源 %s 不在审攻' % (u.get('id'), s))
        if set(u.get('src_ids') or [u.get('id')]) <= 坏id: 坏.append('约 %s 之证俱 ⚠（裁须於 text 书补证）' % u.get('id'))
        if 触开篇(u): u['opening_dep'] = '触开篇'
    return 坏
def 自测():
    验 = {'审': [{'角': '闭环', 'upgrades': [{'证验': '✓', '章验': '✓'}, {'证验': '⚠无引文', '章验': '✓'}]}], '攻': [{'missed': [{}]}, None]}
    裁 = {'pacts': [{'id': '闭环-1', 'src_ids': ['闭环-1'], 'chapters': [3, 5], 'first3': False, 'bible_secs': '十二之补'},
                 {'id': '闭环-2', 'src_ids': ['闭环-2'], 'chapters': [], 'first3': False, 'bible_secs': '十六'},
                 {'id': 'X', 'src_ids': ['攻-闭环-1', '吸引-9'], 'chapters': [], 'first3': False, 'bible_secs': '七、人物'}]}
    坏 = 落裁(裁, 验)
    assert 裁['pacts'][0]['opening_dep'] == '触开篇' and 裁['pacts'][2]['opening_dep'] == '触开篇' and 'opening_dep' not in 裁['pacts'][1]
    assert any('闭环-2' in e and '⚠' in e for e in 坏) and any('吸引-9' in e for e in 坏)
    assert 落审({'审': [{'角': a} for a in '甲乙丙'] + [{'角': '丁', '缺': True}], '攻': None})
    print('落·自测 4/4（触开篇之机判、坏证之约、源 id 之校、缺角之校）')
if __name__ == '__main__':
    a = sys.argv[1:]
    if a == ['--自测']: 自测(); sys.exit()
    if a[0] == '审':
        果 = 读(a[1]); 坏 = 落审(果)
        json.dump(果, open(os.path.join(根, '审攻_果.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print('✓ 审攻_果.json' if not 坏 else '⚠ ' + '；'.join(坏)); sys.exit(1 if 坏 else 0)
    裁 = 读(a[1]); 验 = json.load(open(os.path.join(根, '审攻_验.json'), encoding='utf-8')); 坏 = 落裁(裁, 验)
    open(os.path.join(仓, '设定/设定升级_W937.md'), 'w', encoding='utf-8').write(裁['text'])
    json.dump({'约': 裁['pacts'], '弃': 裁.get('dropped', [])}, open(os.path.join(仓, '设定/设定升级_W937_约.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('✓ 落 设定升级_W937.md 与 _约.json（约 %d·弃 %d·触开篇 %d）' % (len(裁['pacts']), len(裁.get('dropped', [])), sum(u['opening_dep'] == '触开篇' for u in 裁['pacts'])))
    for e in 坏: print('  ⚠', e)
