#!/usr/bin/env python3
"""套（零 token）：统合_果.json 之 patches（一、二、三席依序）→ 圣经_稿.json。名之式：人／物名；knowledge「谁@章」；motives「谁@卷N」；calendar「卷N」；relations「甲—乙」；prehistory 以 when。
不合者印出、⛔静默。用：python3 设定/_草/W940/套.py"""
import json, os, re
根 = os.path.dirname(os.path.abspath(__file__))
数 = json.load(open(os.path.join(根, '圣经_稿.json'), encoding='utf-8'))
果 = json.load(open(os.path.join(根, '统合_果.json'), encoding='utf-8'))
整 = {'first_ch', 'payoff_ch', 'first_shown_ch', 'vol', 'ch', 'ch_from', 'ch_to', 'revealed_ch'}
def 找(域, key, name):
    L = 数['域'][域].setdefault(key, [])
    if key == 'knowledge' and '@' in name:
        w, c = name.split('@'); return [x for x in L if x['who'] == w and str(x['ch']) == c.strip()], L
    if key == 'motives' and '@' in name:
        w, v = name.split('@'); v = re.sub(r'\D', '', v); return [x for x in L if x['who'] == w and str(x['vol']) == v], L
    if key == 'calendar':
        v = re.sub(r'\D', '', name); return [x for x in L if str(x['vol']) == v], L
    if key == 'relations' and '—' in name:
        a, b = name.split('—'); return [x for x in L if {x['a'], x['b']} == {a, b}], L
    if key == 'prehistory':
        return [x for x in L if x['when'] == name], L
    return [x for x in L if x.get('name') == name], L
好 = 坏 = 0
栏名 = {'去向': 'fate', '所瞒': 'secret', '揭于页': 'revealed_ch', '揭於页': 'revealed_ch'}
式 = {'terms': ['name', 'def', 'first_ch', 'payoff_ch'], 'items': ['name', 'look', 'use', 'rules', 'first_ch', 'fate'], 'prehistory': ['when', 'event', 'who', 'revealed_ch']}
新 = {}
for 席 in ('一', '二', '三'):
    for p in (果.get(席) or {}).get('patches', []):
        p = dict(p, field=栏名.get(p['field'], p['field']))
        if p['key'] not in 数['域'][p['domain']]:
            print('· 略（json 无此类，md 为准）：%s.%s「%s」' % (p['domain'], p['key'], p['name'])); continue
        hit, L = 找(p['domain'], p['key'], p['name'])
        if not hit and p['key'] in 式 and p['field'] in 式[p['key']]:
            k = (p['domain'], p['key'], p['name'])
            if k not in 新:
                x = {f: (0 if f in 整 else '') for f in 式[p['key']]}; x['when' if p['key'] == 'prehistory' else 'name'] = p['name']
                L.append(x); 新[k] = x; print('＋ 新条：%s.%s「%s」' % k)
            hit = [新[k]]
        v = int(p['value']) if p['field'] in 整 and re.fullmatch(r'-?\d+', p['value'].strip()) else p['value']
        if not hit:
            print('⚠ 无其条：%s.%s「%s」.%s' % (p['domain'], p['key'], p['name'], p['field'])); 坏 += 1; continue
        for x in hit:
            if p['field'] not in x: print('⚠ 无其栏：%s.%s「%s」.%s' % (p['domain'], p['key'], p['name'], p['field'])); 坏 += 1; break
            x[p['field']] = v
        else:
            好 += 1
json.dump(数, open(os.path.join(根, '圣经_稿.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('套：成 %d、不合 %d' % (好, 坏))
