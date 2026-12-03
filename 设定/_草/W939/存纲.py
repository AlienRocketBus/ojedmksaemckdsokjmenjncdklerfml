#!/usr/bin/env python3
"""存纲（零 token·作者 1203 令「总剧情，裁定之前的、之后的、网页版，俱认真存 GitHub」）：
构_果.json 之五纲与原书之纲 → 设定/总剧情/W939_*.md；印索引。用：python3 设定/_草/W939/存纲.py"""
import json, os
根 = os.path.dirname(os.path.abspath(__file__)); 仓 = os.path.abspath(os.path.join(根, '..', '..', '..'))
出 = os.path.join(仓, '设定', '总剧情')
d = json.load(open(os.path.join(根, '构_果.json'), encoding='utf-8')); d = d.get('result', d)
名 = {'title': '书名／纲名', 'length': '篇幅', 'outline': '全书剧情', 'volumes': '分卷', 'clock': '主钟（读者随时知道的倒计时）',
      'first30': '前三十章', 'reveal_ladder': '核心之物何章上页', 'antagonist_arc': '反派之弧（赵阙）', 'reuse': '旧书可取之处',
      'rewrite_plan': '重写之计', 'why_best': '设计者自陈：为何最好'}
序 = ['outline', 'volumes', 'clock', 'first30', 'reveal_ladder', 'antagonist_arc', 'length', 'reuse', 'rewrite_plan', 'why_best']
def 段(k, v):
    if k == 'volumes':
        return '\n\n'.join('### %s（第%s—%s章）\n- **许诺**：%s\n- **兑现**：%s\n- **新悬念**：%s\n- **读者此时知道**：%s' % (
            x.get('name'), *(x.get('chapters') or ['?', '?'])[:2], x.get('promise'), x.get('payoff'), x.get('new_mystery'), x.get('reader_knows')) for x in v)
    if k == 'reveal_ladder':
        return '\n'.join('- **%s**：第%s章上页，第%s章兑现——%s' % (x.get('term'), x.get('first_on_page'), x.get('payoff_ch'), x.get('how')) for x in v)
    return v if isinstance(v, str) else json.dumps(v, ensure_ascii=False, indent=1)
import subprocess
印 = open(os.path.join(根, '判_印.txt'), encoding='utf-8').read()
列 = []
for x in d['构']:
    fn = 'W939_方案%s_%s.md' % (x['席'], x['title'])
    t = '# 方案%s《%s》（%s 设计·W939 裁定前）\n\n> 盲读之果见 `设定/总剧情/README.md`。\n\n' % (x['席'], x['title'], 'Fable 5.2' if x['模'] == 'fable' else 'Opus 5.5')
    t += '\n\n'.join('## %s\n\n%s' % (名[k], 段(k, x[k])) for k in 序 if x.get(k))
    open(os.path.join(出, fn), 'w', encoding='utf-8').write(t + '\n'); 列.append((x['席'], x['title'], x['模'], fn))
open(os.path.join(出, 'W939_原书大纲_第1-510章.md'), 'w', encoding='utf-8').write('# 原书（一稿）全书大纲·第1—510章（W939 盲读之对照）\n\n' + d['原']['outline'] + '\n')
读 = d.get('读') or []
评 = '\n'.join('- %s：排序 %s｜为何第一：%s' % (r.get('_label'), ' > '.join(r.get('序') or []), (r.get('why') or '').replace('\n', ' ')) for r in 读 if r)
open(os.path.join(出, 'W939_盲读之评.md'), 'w', encoding='utf-8').write('# W939 盲读：十二位读者之排序与理由\n\n```\n' + 印 + '```\n\n' + 评 + '\n')
print('存：', [f for *_, f in 列], '+ 原书大纲、盲读之评')
