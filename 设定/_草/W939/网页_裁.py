#!/usr/bin/env python3
"""网页_裁（零 token）：裁_果.json（裁定版全书新纲）＋ 盲_果.json（裁後盲读，若在）→ 设定/总剧情/全书新纲_W939_裁定_网页.html。
样式取 网页_壳.html 之 <style>。用：python3 设定/_草/W939/网页_裁.py"""
import json, os, re, html
根 = os.path.dirname(os.path.abspath(__file__)); 仓 = os.path.abspath(os.path.join(根, '..', '..', '..'))
g = json.load(open(os.path.join(根, '裁_果.json'), encoding='utf-8'))['纲']
e = lambda s: html.escape(str(s or ''))
壳 = open(os.path.join(根, '网页_壳.html'), encoding='utf-8').read()
头 = 壳[:壳.index('</style>') + 8].replace('<title>问鼎·全书剧情</title>', '<title>九鼎镇气·裁定版</title>')
def 行内(s):
    s = e(s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s)
    return re.sub(r'`(.+?)`', r'<code>\1</code>', s)
def md(t):
    出, 表, 列, 号 = [], [], None, 0
    def 收():
        nonlocal 表, 列
        if 表:
            rs = [r for r in 表 if not re.match(r'^\|[\s\-:|]+\|$', r)]
            cells = [[c.strip() for c in r.strip('|').split('|')] for r in rs]
            h = ''.join('<th>%s</th>' % 行内(c) for c in cells[0])
            b = ''.join('<tr>%s</tr>' % ''.join('<td>%s</td>' % 行内(c) for c in r) for r in cells[1:])
            出.append('<div class="scroll"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (h, b)); 表 = []
        if 列:
            出.append('<%s>%s</%s>' % (列[0], ''.join('<li>%s</li>' % x for x in 列[1]), 列[0])); 列 = None
    for l in t.split('\n'):
        if l.startswith('|'):
            if 列: 收()
            表.append(l.strip()); continue
        m = re.match(r'^\s*(?:[-*]|(\d+)[.、])\s+(.*)', l)
        if m:
            if 表: 收()
            k = 'ol' if m.group(1) else 'ul'
            if not 列 or 列[0] != k: 收(); 列 = (k, [])
            列[1].append(行内(m.group(2))); continue
        收()
        if not l.strip() or l.startswith('# '): continue
        h = re.match(r'^(#{2,4}) (.*)', l)
        if h:
            n = len(h.group(1)); 号 += 1
            出.append('<h%d id="s%d"%s>%s</h%d>' % (n, 号, ' style="margin-top:40px"' if n == 2 else ' style="margin-top:22px"', 行内(h.group(2)), n)); continue
        出.append('<p>%s</p>' % 行内(l))
    收()
    return '\n'.join(出)
# 读者大纲：按【】分段
def 段(s, i):
    行 = s.split('\n'); m = re.match(r'【(.+?)】(.*)', 行[0])
    h, sub = (m.group(1), m.group(2)) if m else (行[0], '')
    体 = ''
    for l in 行[1:]:
        if not l.strip(): continue
        k = re.match(r'^(许诺|经过|兑现|新谜|尾声)：(.*)', l)
        体 += ('<p class="k k-%s"><span>%s</span>%s</p>' % (k.group(1), k.group(1), e(k.group(2)))) if k else '<p>%s</p>' % e(l)
    return '<section class="vol" id="o%d"><h3>%s <small>%s</small></h3>%s</section>' % (i, e(h), e(sub.strip('·')), 体)
大纲 = ''.join(段(s, i) for i, s in enumerate(re.split(r'\n(?=【)', g['outline'].strip())))
卷 = g['volumes']
路 = ''.join('<a class="st" href="#o%d" style="flex:%d"><b>%s</b><span>%s</span><em>%d—%d</em></a>' % (
    i + 1, v['chapters'][1] - v['chapters'][0] + 1, e(re.sub(r'^第.卷\s*', '', v['name']).split('（')[0]),
    e(v['name'].split('（')[1].rstrip('）').split('·')[0] if '（' in v['name'] else ''), v['chapters'][0], v['chapters'][1]) for i, v in enumerate(卷))
正 = g['text'].split('\n## ', 1)[1] if '\n## ' in g['text'] else g['text']
正 = '## ' + 正
目 = ''.join('<a href="#s%d">%s</a>' % (i, e(t)) for i, t in enumerate(re.findall(r'^#{2,4} (.*)', 正, re.M), 1) if True)
目 = ''.join(a for a in re.findall(r'<a href="#s\d+">[^<]*</a>', 目) if re.search(r'>[①②③④⑤⑥⑦⑧⑨⑩]', a))
# 裁後盲读（若在）
盲 = ''
p = os.path.join(根, '盲_果.json')
if os.path.exists(p):
    b = json.load(open(p, encoding='utf-8')); 配 = json.load(open(os.path.join(根, '盲', '配.json'), encoding='utf-8'))
    名 = {'裁': '裁定版', '五': '方案五原样', '原': '原书大纲'}
    rs = [r for r in b.get('盲') or [] if r]; 分 = {}; 首 = {}
    for r in rs:
        for i, h in enumerate(r['rank']):
            分[配[h]] = 分.get(配[h], 0) + 3 - i
        首[配[r['rank'][0]]] = 首.get(配[r['rank'][0]], 0) + 1
    if rs:
        盲 = '<div>' + ''.join('<div class="sr%s"><span class="sn">%s</span><span class="sb"><i style="width:%.1f%%"></i></span><span class="sv">%.2f</span><span class="sf">%d 人首选</span></div>' % (
            ' win' if k == max(分, key=分.get) else '', 名[k], 分[k] / len(rs) / 3 * 100, 分[k] / len(rs), 首.get(k, 0)) for k in sorted(分, key=分.get, reverse=True))
        盲 += '<p class="note">裁定之后，%d 位读者盲读三本（不知哪本是哪本），按“最会一口气追到底”排序；分数是平均名次分（满分 3）。</p></div>' % len(rs)
if not 盲:
    盲 = '<p class="note">裁后盲读进行中：8 位读者把裁定版、方案五原样、原书大纲三本对比着读，结果出来后更新此页。</p>'
页 = 头 + '''
<header class="band"><div class="in"><div class="top"><div>
<div class="seal">裁定版 · 请作者亲审</div>
<h1>《九鼎镇气》全书剧情·裁定版</h1>
<p class="lede">以读者首选的方案五为骨架，治好二攻挑出的十处硬伤，并从其余四个方案嫁接二十处长处。全书十卷、288 章，从丙戌年正月守灵走到除夕骊山。</p>
<p class="note">书名《九鼎镇气》（1203 作者定）；骨架为方案五「一鼎一问」。全文 markdown 同存 GitHub：设定/总剧情/全书新纲_W939_裁定.md。</p>
</div>%s</div>
<nav class="road" aria-label="十卷之路">%s</nav>
<div class="road-cap"><span>正月·关中守灵</span><span>每段宽度按章数</span><span>除夕·骊山</span></div>
</div></header>
<main class="band"><div class="in main">
<nav class="toc"><a href="#outline">读者大纲</a>%s</nav>
<div class="read">
<h2 id="outline">读者大纲（一口气读完全书）</h2>
%s
<h2 style="margin-top:48px">设计全案</h2>
<p class="note">以下是裁定者写给执笔者的全案：总判与治病、各卷细节、揭示之阶、反派之弧、主角之钟、前三十章逐章、旧书可取、与设定之合、重写之序与费用、圣经改单。</p>
%s
</div></div></main>
''' % (盲, 路, 目, 大纲, md(正))
出 = os.path.join(仓, '设定', '总剧情', '全书新纲_W939_裁定_网页.html')
open(出, 'w', encoding='utf-8').write(页)
print('✓', os.path.relpath(出, 仓), len(页))
