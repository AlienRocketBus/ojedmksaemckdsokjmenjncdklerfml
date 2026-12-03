#!/usr/bin/env python3
"""网页（零 token）：构_果.json 之方案五 → 设定/总剧情/W939_方案五_网页.html（作者亲审之页）。用：python3 设定/_草/W939/网页.py"""
import json, os, re, html
根 = os.path.dirname(os.path.abspath(__file__)); 仓 = os.path.abspath(os.path.join(根, '..', '..', '..'))
d = json.load(open(os.path.join(根, '构_果.json'), encoding='utf-8')); d = d.get('result', d)
x = [c for c in d['构'] if c['席'] == '五'][0]
e = lambda s: html.escape(str(s or ''))
def 文(s): return ''.join('<p>%s</p>' % e(l) for l in str(s).split('\n') if l.strip())
# 读者之分
印 = open(os.path.join(根, '判_印.txt'), encoding='utf-8').read()
分 = re.findall(r'  (\S) Borda ([\d.]+)（SE [\d.]+）·首 (\d+)/12', 印)
模 = {c['席']: c['模'] for c in d['构']}; 题 = {c['席']: c['title'] for c in d['构']}
分行 = ''.join('<div class="sr%s"><span class="sn">%s</span><span class="sb"><i style="width:%.1f%%"></i></span><span class="sv">%s</span><span class="sf">%s 人首选</span></div>' % (
    ' win' if n == '五' else '', e(('方案%s《%s》' % (n, 题[n])) if n in 题 else '原书大纲') + ('<small>%s</small>' % ('Fable 5.2' if 模.get(n) == 'fable' else 'Opus 5.5' if n in 模 else '一稿 1—510 章')),
    float(b) / 6 * 100, b, f) for n, b, f in 分)
# 十卷之路
卷 = x['volumes']; 总 = 卷[-1]['chapters'][1]
路 = ''.join('<a class="st" href="#v%d" style="flex:%d"><b>%s</b><span>%s</span><em>%d—%d</em></a>' % (
    i, v['chapters'][1] - v['chapters'][0] + 1, e(re.sub(r'^第.卷\s*', '', v['name']).split('（')[0]), e(v['name'].split('（')[1].rstrip('）').split('·')[0] if '（' in v['name'] else ''),
    v['chapters'][0], v['chapters'][1]) for i, v in enumerate(卷))
# 全书剧情
段们 = re.split(r'\n(?=【)', x['outline'].strip())
def 段(s, i):
    行 = s.split('\n'); h = 行[0].strip('【】')
    m = re.match(r'【(.+?)】(.*)', 行[0])
    h, sub = (m.group(1), m.group(2)) if m else (h, '')
    体 = ''
    for l in 行[1:]:
        if not l.strip(): continue
        k = re.match(r'^(许诺|经过|兑现|新谜|尾声)：(.*)', l)
        体 += ('<p class="k k-%s"><span>%s</span>%s</p>' % (k.group(1), k.group(1), e(k.group(2)))) if k else '<p>%s</p>' % e(l)
    return '<section class="vol" id="v%d"><h3>%s <small>%s</small></h3>%s</section>' % (i - 1, e(h), e(sub.strip('·')), 体)
剧 = ''.join(段(s, i) for i, s in enumerate(段们))
上页 = ''.join('<tr><td>%s</td><td class="n">%s</td><td class="n">%s</td><td>%s</td></tr>' % (e(r['term']), e(r['first_on_page']), e(r['payoff_ch']), e(r['how'])) for r in x['reveal_ladder'])
卷表 = ''.join('<div class="vc"><h4>%s <small>第%d—%d章</small></h4><dl><dt>许诺</dt><dd>%s</dd><dt>兑现</dt><dd>%s</dd><dt>新悬念</dt><dd>%s</dd><dt>读者此时知道</dt><dd>%s</dd></dl></div>' % (
    e(v['name']), v['chapters'][0], v['chapters'][1], e(v['promise']), e(v['payoff']), e(v['new_mystery']), e(v['reader_knows'])) for v in 卷)
页 = open(os.path.join(根, '网页_壳.html'), encoding='utf-8').read()
for k, v in {'{{分}}': 分行, '{{路}}': 路, '{{剧}}': 剧, '{{钟}}': 文(x['clock']), '{{三十}}': 文(x['first30']), '{{敌}}': 文(x['antagonist_arc']),
             '{{上页}}': 上页, '{{卷表}}': 卷表, '{{长}}': 文(x['length']), '{{为何}}': 文(x['why_best']), '{{取}}': 文(x['reuse']), '{{计}}': 文(x['rewrite_plan'])}.items():
    页 = 页.replace(k, v)
open(os.path.join(仓, '设定', '总剧情', 'W939_方案五_网页.html'), 'w', encoding='utf-8').write(页)
print('✓ 设定/总剧情/W939_方案五_网页.html', len(页))
