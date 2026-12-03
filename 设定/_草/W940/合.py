#!/usr/bin/env python3
"""合（零 token）：设定/_草/W940/圣经_果.json（W940 圣经工作流之果）→ 设定/00_九鼎镇气_圣经.md（二稿唯一圣经）＋ 设定/书脑/二稿圣经.json（机读：总站、人物册、动机图之源）。
验：四域俱在；data 诸键俱在；data 之名俱见於 md；md 无一稿之痕（改单号、裁号、旧章:行、闸名）。
用：python3 设定/_草/W940/合.py [--验只]｜--自测"""
import json, os, re, sys, subprocess
根 = os.path.dirname(os.path.abspath(__file__)); 仓 = os.path.abspath(os.path.join(根, '..', '..', '..'))
域名 = [('A', '世界之机与九鼎'), ('B1', '要角七人'), ('B2', '余角与前三十章诸人'), ('C', '时空、前史与物')]
键 = {'A': ['terms', 'rules', 'ding'], 'B1': ['characters', 'relations', 'motives', 'knowledge'], 'B2': ['characters', 'relations', 'motives', 'knowledge'], 'C': ['calendar', 'prehistory', 'places', 'items']}
痕 = re.compile(r'改单#|G\d{4}-\d|裁_\d{4}|剧情庭|段案|封版|\b\d{3}:\d{1,3}\b|圣经:\d+')
def 验(稿):
    坏 = []
    if len(稿) != 4: 坏.append('域数 %d≠4' % len(稿))
    for (k, n), s in zip(域名, 稿):
        if not s: 坏.append('%s 缺' % k); continue
        for x in 键[k]:
            if x not in s.get('data', {}): 坏.append('%s.data 缺 %s' % (k, x))
        md = s.get('md', '')
        for x in ('characters', 'ding', 'places', 'items'):
            for r in s.get('data', {}).get(x, []):
                nm = (r.get('name') or '').split('（')[0].split('(')[0].strip()
                if nm and nm not in md: 坏.append('%s.%s「%s」不见於 md' % (k, x, nm))
        for m in 痕.finditer(md):
            坏.append('%s 一稿之痕「%s」' % (k, md[max(0, m.start() - 12):m.end() + 12].replace('\n', ' ')))
    return 坏
def 合(果, 出md, 出json, 旧sha):
    稿 = 果['稿']
    头 = ['# 《九鼎镇气》二稿圣经（唯一设定之源）', '',
          '> 二稿依 `设定/全书新纲_W939.md`（裁定版）从头重写。本册是执笔者写每一章都要翻、要信的设定；总站、人物册、动机图由 `工具/总站.py` 自 `设定/书脑/二稿圣经.json` 生成（⛔手改三页）。',
          '> 改设定：改本册与其 json 之源（`设定/_草/W940/圣经_果.json` 或其後继），再跑 `python3 工具/总站.py`。改一条须有足由：令书更好看、逻辑讲得通。书名只是书名，⛔影响剧情。',
          '> 旧圣经（一稿·340 万字）已汰；其末版在 git：`git show %s:设定/00_镇冢秘术_唯一总圣经.md`。' % 旧sha, '',
          '## 目', ''] + ['- %s　%s' % (k, n) for k, n in 域名] + ['- 附　所改之旧设定、待定之事', '']
    体 = []
    for (k, n), s in zip(域名, 稿):
        md = re.sub(r'^(#{1,5}) ', lambda m: '#' + m.group(1) + ' ', s['md'].strip(), flags=re.M)  # 降一级
        体 += ['# %s　%s' % (k, n), '', md, '']
    附 = ['# 附　所改之旧设定、待定之事', '']
    for (k, n), s in zip(域名, 稿):
        附 += ['## %s·所改' % k, ''] + ['- **%s**：%s → %s（%s）' % (c['what'], c['old'], c['new'], c['why']) for c in s['changes']] + ['']
        o = list(s.get('open', [])) + ['（未治）' + x for x in s.get('unfixed', [])]
        if o: 附 += ['## %s·待定' % k, ''] + ['- ' + x for x in o] + ['']
    open(出md, 'w', encoding='utf-8').write('\n'.join(头 + 体 + 附) + '\n')
    数 = {'书名': '九鼎镇气', '源': '设定/_草/W940/圣经_果.json', '域': {}}
    for (k, n), s in zip(域名, 稿):
        数['域'][k] = {'名': n, **s['data']}
    json.dump(数, open(出json, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
def 自测():
    import tempfile
    好 = [{'md': '## 一\n雍鼎在柏冢。苏衍。玉。', 'changes': [{'what': 'x', 'old': 'a', 'new': 'b', 'why': 'c'}], 'open': [],
          'data': {k: ([{'name': '雍鼎'}] if k == 'ding' else [{'name': '苏衍'}] if k == 'characters' else [{'name': '玉'}] if k in ('items',) else []) for k in 键[d]}} for d, _ in 域名]
    R = []
    R.append(('四域俱好→无坏', 验(好) == []))
    坏1 = json.loads(json.dumps(好)); 坏1[0]['data'].pop('ding')
    R.append(('缺键→坏', any('缺 ding' in x for x in 验(坏1))))
    坏2 = json.loads(json.dumps(好)); 坏2[1]['data']['characters'] = [{'name': '霍钧'}]
    R.append(('名不见於 md→坏', any('霍钧' in x for x in 验(坏2))))
    坏3 = json.loads(json.dumps(好)); 坏3[2]['md'] += '见 376:77 与 改单#G1008-01'
    R.append(('一稿之痕→坏', sum('一稿之痕' in x for x in 验(坏3)) >= 2))
    d = tempfile.mkdtemp(); 合({'稿': 好}, d + '/a.md', d + '/a.json', 'abc')
    t = open(d + '/a.md', encoding='utf-8').read(); j = json.load(open(d + '/a.json'))
    R.append(('合出 md 与 json', '# A　世界之机与九鼎' in t and '### 一' in t and j['域']['A']['ding'][0]['name'] == '雍鼎'))
    for n, ok in R: print('  %s %s' % ('✓' if ok else '⛔', n))
    print('合·自测 %d/%d' % (sum(o for _, o in R), len(R))); return all(o for _, o in R)
if __name__ == '__main__':
    if '--自测' in sys.argv: sys.exit(0 if 自测() else 1)
    果 = json.load(open(os.path.join(根, '圣经_果.json'), encoding='utf-8'))
    坏 = 验(果['稿'])
    for x in 坏: print('⛔', x)
    if '--验只' in sys.argv or 坏 and '--强合' not in sys.argv:
        print('验：坏 %d' % len(坏)); sys.exit(1 if 坏 else 0)
    sha = subprocess.run(['git', 'log', '-1', '--format=%h', '--', '设定/00_镇冢秘术_唯一总圣经.md'], cwd=仓, capture_output=True, text=True).stdout.strip()
    合(果, os.path.join(仓, '设定', '00_九鼎镇气_圣经.md'), os.path.join(仓, '设定', '书脑', '二稿圣经.json'), sha)
    print('✓ 设定/00_九鼎镇气_圣经.md、设定/书脑/二稿圣经.json')
