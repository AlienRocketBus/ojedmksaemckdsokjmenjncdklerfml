# -*- coding: utf-8 -*-
"""总站（书脑之面·零 token）：直读唯一书脑 九鼎镇气/书脑.md（Markdown 唯一真本）＋正文之进度 → 四页（出于仓根）：
  九鼎镇气_总站.html   总览与进度、全书十卷、各卷逐章（可展开）、伏笔埋兑账（点伏笔见埋于何章、兑于何章；未兑标出）、章录
  九鼎镇气_人物册.html 每人一卡：一览、动机（逐卷）、逐卷所知、关系、全档
  九鼎镇气_动机图.html 人 × 卷：所欲、所为、所瞒、凭什么
  九鼎镇气_书脑.html   书脑全文（每节带锚）
四页互链：凡「〔类·名〕」之标，点之即到其节。四页⛔手改：改 九鼎镇气/书脑.md 再跑本器；卷後.py 每单元随跑。
用：python3 工具/总站.py [--源 <书脑.md>]｜--自测"""
import os as _o, sys as _s
_s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__)))
try:
    import _账  # 跑账·自记
except Exception:
    pass
import html, os, re, sys, glob, tempfile, shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
源默 = os.path.join(ROOT, '九鼎镇气', '书脑.md')
总章数 = 288
汉数 = '〇一二三四五六七八九十'
标类 = '总|部|世|鼎|律|人册|人|知|动|时|地|物|史|纲|卷|单|章|录|伏|兑|联|改|待'
标式 = re.compile(r'〔((?:%s)·[^〔〕\n]{1,60})〕' % 标类)
题式 = re.compile(r'^(#{1,6})\s+(.*?)(?:\s*〔((?:%s)·[^〔〕]+)〕)?\s*$' % 标类)
页们 = (('总站', '九鼎镇气_总站.html'), ('人物册', '九鼎镇气_人物册.html'), ('动机图', '九鼎镇气_动机图.html'), ('书脑', '九鼎镇气_书脑.html'),
        ('脉络', '九鼎镇气_脉络.html'))   # 〔1210〕脉络一页由 工具/脉络.py 自出（本器只供其导与式）
档 = dict(页们)

CSS = r''':root{color-scheme:light dark;--bg:light-dark(#f6f1e6,#14130f);--ink:light-dark(#1c1a16,#ece5d6);--mute:light-dark(#6b6354,#a59d8c);--line:light-dark(#d9cfbb,#3a362d);--br:light-dark(#2f5d50,#6fb09c);--brs:light-dark(#dfe9e3,#1d2a26);--cin:light-dark(#b3261e,#ef6a5f);--card:light-dark(#fbf8f1,#1b1a15);--hl:light-dark(#fff1b8,#4a3f12)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
@media (prefers-color-scheme:dark){:root:not([data-theme=light]){--bg:#14130f;--ink:#ece5d6;--mute:#a59d8c;--line:#3a362d;--br:#6fb09c;--brs:#1d2a26;--cin:#ef6a5f;--card:#1b1a15;--hl:#4a3f12}}
:root[data-theme=dark]{--bg:#14130f;--ink:#ece5d6;--mute:#a59d8c;--line:#3a362d;--br:#6fb09c;--brs:#1d2a26;--cin:#ef6a5f;--card:#1b1a15;--hl:#4a3f12}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.8 "Noto Sans SC",system-ui,sans-serif;overflow-x:clip}
a{color:var(--br)}a:hover{color:var(--cin)}
.band{padding-block:clamp(20px,3.5vw,48px);padding-inline:max(5vw,16px)}
.in{max-width:1240px;margin:0 auto}
h1,h2,h3,h4,h5,summary{font-family:"Noto Serif SC",serif;line-height:1.3;margin:0}
h1{font-size:clamp(30px,5vw,50px);font-weight:900}
h2{font-size:clamp(22px,3vw,30px);margin:36px 0 14px}
h3{font-size:21px;margin:24px 0 8px}h4{font-size:18px;margin:18px 0 6px}h5{font-size:16px;margin:14px 0 4px}
.lede{font-size:18px;margin:12px 0 0;max-width:46em}
.seal{display:inline-block;border:2px solid var(--cin);color:var(--cin);font:700 14px "Noto Serif SC",serif;padding:2px 8px;border-radius:3px;margin-bottom:12px}
.note{color:var(--mute);font-size:14px}
.tabs{display:flex;flex-wrap:wrap;gap:6px 16px;font-size:15px;margin:14px 0 0}.tabs a{text-decoration:none;border-bottom:1px solid var(--line)}.tabs a.on{color:var(--cin);border-color:var(--cin)}
.prog{height:10px;background:var(--brs);border-radius:3px;overflow:hidden;margin:10px 0 4px;max-width:40em}.prog i{display:block;height:100%;background:var(--cin)}
.road{margin-top:20px;display:flex;gap:3px;background:var(--br);padding:3px;border-radius:4px}
.st{display:flex;flex-direction:column;justify-content:space-between;min-height:110px;padding:8px;background:var(--brs);color:var(--ink);text-decoration:none;border-radius:2px}
.st:hover{background:var(--card);outline:2px solid var(--cin)}.st b{font:700 17px/1.2 "Noto Serif SC",serif}.st span,.st em{font-size:12.5px;color:var(--mute);font-style:normal;line-height:1.3}.st.done{background:color-mix(in srgb,var(--br) 28%,var(--brs))}
.main{display:grid;grid-template-columns:minmax(0,14em) minmax(0,1fr);gap:clamp(18px,3.5vw,48px)}
.toc{position:sticky;top:12px;align-self:start;font-size:14px;border-left:2px solid var(--br);padding-left:12px;max-height:calc(100vh - 24px);overflow:auto}
.toc a{display:block;color:var(--ink);text-decoration:none;padding:2px 0}.toc a.s{padding-left:1em;color:var(--mute);font-size:13px}.toc a:hover{color:var(--cin)}
.read{max-width:52em}.wide{max-width:none}
.read p,.read li{margin:0 0 8px}.read ul,.read ol{padding-left:1.4em;margin:0 0 10px}
blockquote{margin:0 0 12px;padding:6px 14px;border-left:3px solid var(--line);color:var(--mute)}
code{font-size:.9em;background:var(--brs);padding:0 4px;border-radius:3px}
img.fig{display:block;max-width:100%;height:auto;margin:6px 0 14px;border:1px solid var(--line);border-radius:6px}
.scroll{overflow-x:auto;margin:0 0 14px}
table{border-collapse:collapse;width:100%;font-size:14.5px}
th,td{text-align:left;vertical-align:top;padding:7px 9px;border-bottom:1px solid var(--line)}
th{font-weight:700;color:var(--mute);font-size:13.5px;background:var(--bg);position:sticky;top:0}
.tg{text-decoration:none;font-size:.86em;color:var(--br);white-space:nowrap}.tg.x{color:var(--mute)}
.hid{font-size:12px;color:var(--mute);font-weight:400;margin-left:6px}
:target{background:var(--hl);scroll-margin-top:12px}
details{border-top:1px solid var(--line);padding:8px 0}details>summary{cursor:pointer;font-size:17px}details[open]>summary{margin-bottom:8px}
.vol{background:var(--card);border:1px solid var(--line);border-radius:4px;padding:14px 18px;margin:0 0 14px}
.badge{display:inline-block;font:500 12.5px "Noto Sans SC",sans-serif;border-radius:3px;padding:0 7px;margin-left:8px;vertical-align:middle;border:1px solid var(--line);color:var(--mute)}
.badge.ok{border-color:var(--br);color:var(--br)}.badge.no{border-color:var(--cin);color:var(--cin)}
.cards{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}.mini{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
.card{background:var(--card);border:1px solid var(--line);border-radius:4px;padding:14px 16px}.card h3{margin:0 0 6px;font-size:20px}
.card dl{margin:4px 0 0;font-size:14.5px}.card dt{font-weight:700;color:var(--br);margin-top:6px}.card dd{margin:0}
.card details{font-size:14.5px}.card details>summary{font-size:15px}
.mx td{font-size:13px;min-width:12em}.mx td:first-child{min-width:5em;font-weight:700;position:sticky;left:0;background:var(--bg)}
.flt{display:flex;flex-wrap:wrap;gap:6px;margin:6px 0 10px}.flt button{font:inherit;font-size:14px;padding:2px 10px;border:1px solid var(--line);background:var(--card);color:var(--ink);border-radius:3px;cursor:pointer}.flt button.on{border-color:var(--cin);color:var(--cin)}
tr.un td:last-child{color:var(--cin);font-weight:700}
@media(max-width:900px){.main{grid-template-columns:minmax(0,1fr)}.toc{position:static;max-height:none;border-left:0;padding-left:0;display:flex;flex-wrap:wrap;gap:2px 12px}.toc a.s{display:none}.cards,.mini{grid-template-columns:minmax(0,1fr)}}
@media(max-width:700px){.road{flex-direction:column}.st{flex:none!important;min-height:0;flex-direction:row;gap:10px;align-items:baseline}}'''
e = lambda s: html.escape(str(s if s is not None else ''))


# ———————————— 解析书脑 ————————————
class 节:
    def __init__(s, 级, 题, 标, 父=None):
        s.级, s.题, s.标, s.父, s.体, s.子 = 级, 题, 标, 父, [], []

    def 全行(s):
        """本节体与诸子节之原行（含子节之题）。"""
        出 = list(s.体)
        for c in s.子:
            出.append('#' * c.级 + ' ' + c.题 + (' 〔%s〕' % c.标 if c.标 else ''))
            出 += c.全行()
        return 出

    def 诸(s):
        yield s
        for c in s.子:
            yield from c.诸()


def 读书脑(path):
    根 = 节(0, '', None)
    栈 = [根]
    for l in open(path, encoding='utf-8').read().split('\n'):
        m = 题式.match(l)
        if m:
            n = 节(len(m.group(1)), m.group(2).strip(), m.group(3))
            while 栈[-1].级 >= n.级:
                栈.pop()
            n.父 = 栈[-1]; 栈[-1].子.append(n); 栈.append(n)
        else:
            栈[-1].体.append(l)
    return 根


def 表们(lines):
    """→ [(头, 行们)]：lines 中诸 Markdown 表。"""
    出, i = [], 0
    while i < len(lines):
        if lines[i].lstrip().startswith('|') and i + 1 < len(lines) and re.match(r'^\s*\|[\s:\-|]+\|\s*$', lines[i + 1]):
            头 = 切行(lines[i]); 行 = []; i += 2
            while i < len(lines) and lines[i].lstrip().startswith('|'):
                行.append(切行(lines[i])); i += 1
            出.append((头, 行))
        else:
            i += 1
    return 出


def 切行(l):
    l = l.strip()
    if l.startswith('|'): l = l[1:]
    if l.endswith('|'): l = l[:-1]
    return [c.strip() for c in l.split('|')]


# ———————————— 渲染 ————————————
class 链:
    """标之归处：tag → 页；当前页内有之即本页锚。"""
    def __init__(s, 全标, 归):
        s.全, s.归, s.当 = 全标, 归, '书脑'

    def href(s, t):
        p = s.当 if s.当 == '书脑' else s.归.get(t, '书脑')
        return ('' if p == s.当 else 档[p]) + '#' + 锚(t)

    def 行内(s, txt):
        x = e(txt)
        # 图：书脑里写 ![名](图/…png)（路相对於 九鼎镇气/）；页在仓根，故前加「九鼎镇气/」（1215 作者令：图存进书脑）
        x = re.sub(r'!\[([^\]\n]*)\]\(([^)\s]+)\)', lambda m: '<a href="九鼎镇气/%s"><img class="fig" src="九鼎镇气/%s" alt="%s" loading="lazy"></a>' % (m.group(2), m.group(2), m.group(1)), x)
        x = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', x)
        x = re.sub(r'`([^`]+)`', r'<code>\1</code>', x)
        def 换(m):
            t = m.group(1)
            if t in s.全:
                return '<a class="tg" href="%s">〔%s〕</a>' % (e(s.href(t)), t)
            return '〔%s〕' % t
        return 标式.sub(换, x)


def 锚(t):
    return 't-' + t


def md(lines, L):
    """简 Markdown → HTML（题、段、列、表、引）。"""
    出, i, 段 = [], 0, []
    def 收段():
        if 段:
            出.append('<p>%s</p>' % '<br>'.join(L.行内(x) for x in 段)); 段.clear()
    while i < len(lines):
        l = lines[i]
        if not l.strip():
            收段(); i += 1; continue
        m = 题式.match(l)
        if m:
            收段(); 级 = min(6, max(3, len(m.group(1))))
            t = m.group(3)
            出.append('<h%d%s>%s%s</h%d>' % (级, (' id="%s"' % e(锚(t))) if t else '', L.行内(m.group(2)),
                                          ('<span class="hid">〔%s〕</span>' % e(t)) if t else '', 级)); i += 1; continue
        if l.lstrip().startswith('|') and i + 1 < len(lines) and re.match(r'^\s*\|[\s:\-|]+\|\s*$', lines[i + 1]):
            收段(); 头 = 切行(l); i += 2; rows = []
            while i < len(lines) and lines[i].lstrip().startswith('|'):
                rows.append(切行(lines[i])); i += 1
            出.append('<div class="scroll"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (
                ''.join('<th>%s</th>' % L.行内(h) for h in 头), ''.join('<tr>%s</tr>' % ''.join('<td>%s</td>' % L.行内(c) for c in r) for r in rows)))
            continue
        if re.match(r'^\s*([-*]|\d+\.)\s+', l):
            收段(); items = []
            while i < len(lines) and (re.match(r'^\s*([-*]|\d+\.)\s+', lines[i]) or (lines[i].startswith('   ') and lines[i].strip())):
                mm = re.match(r'^(\s*)([-*]|\d+\.)\s+(.*)$', lines[i])
                if mm: items.append((len(mm.group(1)), mm.group(2)[0].isdigit(), mm.group(3)))
                elif items: items[-1] = (items[-1][0], items[-1][1], items[-1][2] + ' ' + lines[i].strip())
                i += 1
            出.append(列(items, L)); continue
        if l.startswith('>'):
            收段(); q = []
            while i < len(lines) and lines[i].startswith('>'):
                q.append(lines[i][1:].strip()); i += 1
            出.append('<blockquote>%s</blockquote>' % '<br>'.join(L.行内(x) for x in q)); continue
        段.append(l.strip()); i += 1
    收段()
    return ''.join(出)


def 列(items, L):
    出, 栈 = [], []
    for ind, num, txt in items:
        while 栈 and 栈[-1][0] > ind:
            出.append('</li></%s>' % 栈.pop()[1])
        if not 栈 or 栈[-1][0] < ind:
            tag = 'ol' if num else 'ul'; 栈.append((ind, tag)); 出.append('<%s><li>' % tag)
        else:
            出.append('</li><li>')
        出.append(L.行内(txt))
    while 栈:
        出.append('</li></%s>' % 栈.pop()[1])
    return ''.join(出)


def 页(题, 当, 体, 述=''):
    导 = '<nav class="tabs">' + ''.join('<a href="%s"%s>%s</a>' % (f, ' class="on"' if n == 当 else '', n) for n, f in 页们) + '</nav>'
    return ('<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            '<title>%s</title><meta name="description" content="%s"><link rel="preconnect" href="https://fonts.googleapis.com">'
            '<link href="https://fonts.googleapis.com/css2?family=Noto+Serif+SC:wght@500;700;900&family=Noto+Sans+SC:wght@400;500;700&display=swap" rel="stylesheet">'
            '<style>%s</style></head><body>%s</body></html>') % (e(题), e(述), CSS, 体.replace('<!--导-->', 导))


# ———————————— 数据 ————————————
def 卷之区(根):
    """〔卷·一〕…〔卷·十〕之 (号, 题, 起, 止, 节)。"""
    出 = []
    for n in 根.诸():
        m = re.match(r'^卷·([一二三四五六七八九十]+)$', n.标 or '')
        if m:
            txt = '\n'.join(n.体)
            r = re.search(r'第(\d+)—(\d+)章', txt)
            出.append((汉数.index(m.group(1)) if len(m.group(1)) == 1 else 10, n.题, int(r.group(1)) if r else 0, int(r.group(2)) if r else 0, n))
    return sorted(出, key=lambda x: x[0])


def 章之卷(卷们, ch):
    for k, _, a, b, _ in 卷们:
        if a <= ch <= b:
            return k
    return None


def 首数(s):
    m = re.search(r'\d+', s or '')
    return int(m.group(0)) if m else None


def 卷号(s):
    s = (s or '').strip()
    if s.isdigit(): return int(s)
    if s in ('十',): return 10
    return 汉数.index(s) if len(s) == 1 and s in 汉数 else None


def 名正(s):
    return re.sub(r'（[^）]*）', '', s or '').strip()


def 进度(root, 根):
    fs = glob.glob(os.path.join(root, '九鼎镇气', '正文', '**', '第[0-9][0-9][0-9]章*.md'), recursive=True) + \
         glob.glob(os.path.join(root, '二稿', '第[0-9][0-9][0-9]章*.md'))
    写 = {int(re.search(r'第(\d{3})章', os.path.basename(f)).group(1)) for f in fs}
    写 |= {int(n.标[2:]) for n in 根.诸() if n.标 and re.match(r'^录·\d{3}$', n.标)}
    return sorted(写)


def 人物(根):
    """→ (人们[(名, 节, 要角否)], 一览{名:dict}, 动{名:{卷:dict}}, 知{名:[(章, 所知, 由)]}, 系{名:[(他, 系)]})"""
    部二 = next((n for n in 根.诸() if n.标 == '部·二'), None)
    人们, 一览, 动, 知, 系 = [], {}, {}, {}, {}
    if not 部二: return 人们, 一览, 动, 知, 系
    要 = True
    for n in 部二.诸():
        if n.标 == '人册·余角': 要 = False
        if n.标 and re.match(r'^人·[^·]+$', n.标):
            人们.append((n.标[2:], n, 要))
    for n in 部二.诸():
        主 = n.标[2:] if n.标 and n.标[:2] in ('知·', '动·') else None
        for 头, 行 in 表们(n.体):
            idx = {h: i for i, h in enumerate(头)}
            g = lambda r, *ks: next((r[idx[k]] for k in ks if k in idx and idx[k] < len(r)), '')
            if n.标 == '人册·一览':
                for r in 行:
                    一览[名正(r[0])] = dict(zip(头, r))
            elif '卷' in idx and ('所欲' in idx or '要' in idx):
                for r in 行:
                    w = 主 or 名正(g(r, '人'))
                    k = 卷号(g(r, '卷'))
                    if w and k:
                        动.setdefault(w, {})[k] = {'欲': g(r, '所欲', '要'), '为': g(r, '所为', '做'), '瞒': g(r, '所瞒', '瞒'), '凭': g(r, '凭什么')}
            elif '所知' in idx or '知道了什么' in idx:
                for r in 行:
                    w = 主 or 名正(g(r, '谁'))
                    if w:
                        知.setdefault(w, []).append((g(r, '章'), g(r, '所知', '知道了什么'), g(r, '由')))
            elif '甲' in idx and '乙' in idx:
                for r in 行:
                    a, b, how = 名正(g(r, '甲')), 名正(g(r, '乙')), g(r, '关系')
                    系.setdefault(a, []).append((b, how)); 系.setdefault(b, []).append((a, how))
            elif '甲—乙' in idx:
                for r in 行:
                    ab = [名正(x) for x in g(r, '甲—乙').split('—')]
                    if len(ab) == 2:
                        系.setdefault(ab[0], []).append((ab[1], g(r, '系'))); 系.setdefault(ab[1], []).append((ab[0], g(r, '系')))
            elif '护' in idx and '毁' in idx:
                for r in 行:
                    w = 名正(g(r, '人'))
                    系.setdefault(w, []).insert(0, ('（主题）', '护：%s；毁：%s；赎：%s' % (g(r, '护'), g(r, '毁'), g(r, '赎'))))
    return 人们, 一览, 动, 知, 系


def 伏账(根):
    """→ [(标, 伏, 埋, [兑], 状)]、[(标, 所兑, 兑于, [埋于])]"""
    伏, 兑 = [], []
    for n in 根.诸():
        if n.标 == '联·伏笔埋兑总账':
            for 头, 行 in 表们(n.体):
                for r in 行:
                    if len(r) >= 5:
                        伏.append((r[0].strip('〔〕'), r[1], r[2], [x for x in re.split(r'[、，,\s]+', r[3]) if re.match(r'\d', x)], r[4]))
        if n.标 == '联·卷内兑之账':
            for 头, 行 in 表们(n.体):
                for r in 行:
                    if len(r) >= 4:
                        兑.append((r[0].strip('〔〕'), r[1], r[2], [x for x in re.split(r'[、，,\s]+', r[3]) if re.match(r'\d', x)]))
    return 伏, 兑


# ———————————— 生 ————————————
def 生(源, root, 出):
    根 = 读书脑(源)
    全 = [n for n in 根.诸() if n.标]
    重 = sorted({n.标 for n in 全 if sum(1 for m in 全 if m.标 == n.标) > 1})
    全标 = {n.标 for n in 全}
    文 = open(源, encoding='utf-8').read()
    全标 |= set(re.findall(r'〔((?:伏|兑)·\d{3}·\d{2})〕', 文))
    悬 = sorted({t for t in 标式.findall(文) if t not in 全标 and '章号' not in t})
    卷们 = 卷之区(根)
    写 = 进度(root, 根)
    人们, 一览, 动, 知, 系 = 人物(根)
    伏, 兑 = 伏账(根)
    # 标之归处
    归 = {}
    for t in 全标:
        k = t.split('·')[0]
        if k in ('卷', '单', '章', '伏', '兑', '录') or t in ('总·览', '联·伏笔埋兑总账', '联·卷内兑之账', '联·未兑之列', '部·六', '部·七'):
            归[t] = '总站'
        elif k in ('人', '知', '动') or t == '人册·一览':
            归[t] = '人物册'
    for t in list(归):   # 子节（人·苏衍·底）归人物册之卡
        pass
    L = 链(全标, 归)
    览 = next((n for n in 全 if n.标 == '总·览'), None)
    书一句 = ''
    if 览:
        m = re.search(r'\*\*一句话之书\*\*[：:](.*)', '\n'.join(览.体))
        书一句 = m.group(1).strip() if m else ''
    已定 = {k: (n2 is not None and '待设计' not in n2.题) for k in range(1, 11)
           for n2 in [next((x for x in 全 if x.标 == '卷·%s·设计' % (汉数[k] if k < 10 else '十')), None)]}
    def 卷设计(k):
        return next((x for x in 全 if x.标 == '卷·%s·设计' % (汉数[k] if k < 10 else '十')), None)

    # —— 总站 ——
    L.当 = '总站'
    n写 = len(写)
    路 = ''.join('<a class="st%s" href="#%s" style="flex:%d"><b>%s</b><span>第%d—%d章</span><em>%s｜已写 %d</em></a>' % (
        ' done' if 已定.get(k) else '', e(锚('卷·' + (汉数[k] if k < 10 else '十'))), max(1, b - a + 1), e(re.sub(r'^第.卷\s*', '', 题)), a, b,
        '剧情已定' if 已定.get(k) else '待设计', sum(1 for x in 写 if a <= x <= b)) for k, 题, a, b, _ in 卷们)
    卷块 = []
    for k, 题, a, b, n in 卷们:
        d = 卷设计(k)
        卷块.append('<section class="vol" id="%s"><h3>%s<span class="badge %s">%s</span><span class="badge">已写 %d/%d</span><span class="hid">〔%s〕</span></h3>%s%s</section>' % (
            e(锚(n.标)), e(题), 'ok' if 已定.get(k) else 'no', '剧情已定' if 已定.get(k) else '待设计', sum(1 for x in 写 if a <= x <= b), b - a + 1, e(n.标),
            md(n.体, L), ('<p class="note">本卷剧情设计：<a class="tg" href="#%s">〔%s〕</a></p>' % (e(锚(d.标)), e(d.标))) if d else ''))
    逐章 = []
    for k in range(1, 11):
        d = 卷设计(k)
        if not d: continue
        if not d.子:
            逐章.append('<div class="vol" id="%s"><h3>%s<span class="badge no">待设计</span></h3>%s</div>' % (e(锚(d.标)), L.行内(d.题), md(d.体, L)))
            continue
        内 = [md(d.体, L)]
        for c in d.子:
            摘 = ''
            if c.标 and c.标.startswith('章·'):
                txt = '\n'.join(c.体)
                m1 = re.search(r'\*\*日期\*\*[：:]([^｜\n]*)', txt); m2 = re.search(r'\*\*钩\*\*[：:](.*)', txt)
                摘 = '<span class="hid">%s%s</span>' % (e(m1.group(1).strip()) if m1 else '', ('｜钩：' + e(m2.group(1).strip()[:40]) + '…') if m2 else '')
            内.append('<details id="%s"%s><summary>%s%s</summary>%s</details>' % (
                e(锚(c.标)) if c.标 else '', ' open' if c.标 and c.标.endswith('·书') else '', L.行内(c.题), 摘, md(c.全行(), L)))
        逐章.append('<div class="vol" id="%s"><h3>%s<span class="badge ok">剧情已定</span><span class="hid">〔%s〕</span></h3>%s</div>' % (
            e(锚(d.标)), L.行内(d.题), e(d.标), ''.join(内)))

    def 章链(x):
        n = 首数(x)
        if n is None: return e(x)
        t = '章·%03d' % n
        if t in 全标:
            return '<a href="#%s">%s</a>' % (e(锚(t)), e(x))
        kk = 章之卷(卷们, n)
        if kk:
            tv = '卷·' + (汉数[kk] if kk < 10 else '十')
            return '<a href="#%s" title="第%s卷·%s">%s</a><small class="note">（卷%s）</small>' % (e(锚(tv)), 汉数[kk] if kk < 10 else '十', '剧情已定' if 已定.get(kk) else '待设计', e(x), 汉数[kk] if kk < 10 else '十')
        return e(x)
    伏行 = ''.join('<tr id="%s" class="%s" data-z="%s"><td><a class="tg" href="#%s">〔%s〕</a></td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>' % (
        e(锚(t)), '' if z == '卷内' else 'un', e(z), e(锚(t)), e(t), L.行内(s), 章链(m), '、'.join(章链(x) for x in to) or '—', e(z) if z == '卷内' else '未兑·' + e(z))
        for t, s, m, to, z in 伏)
    兑行 = ''.join('<tr id="%s"><td>〔%s〕</td><td>%s</td><td>%s</td><td>%s</td></tr>' % (
        e(锚(t)), e(t), L.行内(s), 章链(m), '、'.join(章链(x) for x in fr) or '—') for t, s, m, fr in 兑)
    n未 = sum(1 for x in 伏 if x[4] != '卷内')
    未节 = next((n for n in 全 if n.标 == '联·未兑之列'), None)
    录节 = next((n for n in 全 if n.标 == '部·七'), None)
    JS = ('<script>document.querySelectorAll(".flt button").forEach(function(b){b.onclick=function(){var f=b.dataset.f;'
          'document.querySelectorAll(".flt button").forEach(function(x){x.classList.toggle("on",x===b)});'
          'document.querySelectorAll("#fb tr").forEach(function(r){r.style.display=(f==="all"||(f==="un"&&r.classList.contains("un"))||(f==="in"&&!r.classList.contains("un")))?"":"none"})}});'
          'if(location.hash){var t=document.getElementById(decodeURIComponent(location.hash.slice(1)));if(t){var d=t.closest("details");while(d){d.open=true;d=d.parentElement.closest("details")}if(t.tagName==="DETAILS")t.open=true;t.scrollIntoView()}}'
          'window.addEventListener("hashchange",function(){var t=document.getElementById(decodeURIComponent(location.hash.slice(1)));if(t){var d=t.closest("details");while(d){d.open=true;d=d.parentElement.closest("details")}if(t.tagName==="DETAILS")t.open=true}});</script>')
    体 = ('<header class="band"><div class="in"><div class="seal">书脑 · 自书脑生成</div><h1>《九鼎镇气》总站</h1><p class="lede">%s</p>'
          '<div class="prog" aria-label="写作进度"><i style="width:%.2f%%"></i></div><p class="note">正文已写 %d / %d 章%s；剧情已定 %d / 10 卷。源：九鼎镇气/书脑.md（唯一真本）。%s</p><!--导-->'
          '<nav class="road" aria-label="十卷之路">%s</nav></div></header>'
          '<main class="band"><div class="in main"><nav class="toc"><a href="#overview">总览</a><a href="#vols">全书十卷</a><a href="#chs">各卷逐章</a><a href="#fu">伏笔埋兑账</a><a href="#dui">卷内兑之账</a><a href="#lu">章录</a></nav><div class="read wide">'
          '<h2 id="overview">总览</h2><div id="%s">%s</div>'
          '<h2 id="vols">全书十卷</h2>%s<h2 id="chs">各卷逐章</h2><p class="note">点章名展开：开篇、场次、揭示、埋、兑、情、钩。</p>%s'
          '<h2 id="fu">伏笔埋兑账<span class="hid">共 %d 条，未兑（越出本卷或未注兑章）%d 条</span></h2><p class="note">点「埋」「兑」之章即到其章；后卷之章到其卷。正文未写，兑皆为设计所计之章。</p>'
          '<div class="flt"><button data-f="all" class="on">全部</button><button data-f="un">只看未兑</button><button data-f="in">只看卷内已兑</button></div>'
          '<div class="scroll"><table><thead><tr><th>标</th><th>伏</th><th>埋</th><th>兑</th><th>状</th></tr></thead><tbody id="fb">%s</tbody></table></div>%s'
          '<h2 id="dui">卷内兑之账</h2><div class="scroll"><table><thead><tr><th>标</th><th>所兑</th><th>兑于</th><th>埋于</th></tr></thead><tbody>%s</tbody></table></div>'
          '<h2 id="lu">章录</h2><details><summary>章录之式与总表（%d/%d 已写）</summary>%s</details>'
          '</div></div></main>%s') % (
        L.行内(书一句) or '全书一张图，自书脑自动生成。', n写 / 总章数 * 100, n写, 总章数, ('（第%d—%d章）' % (min(写), max(写))) if 写 else '', sum(已定.values()),
        ('⚠ 重标 %d、悬标 %d' % (len(重), len(悬))) if (重 or 悬) else '诸标俱通。', 路,
        e(锚('总·览')), md(览.体, L) if 览 else '', ''.join(卷块), ''.join(逐章), len(伏), n未, 伏行,
        ('<div id="%s">%s</div>' % (e(锚('联·未兑之列')), md(未节.体, L))) if 未节 else '', 兑行, n写, 总章数,
        md(录节.全行(), L) if 录节 else '', JS)
    open(os.path.join(出, 档['总站']), 'w', encoding='utf-8').write(页('九鼎镇气总站', '总站', 体, '《九鼎镇气》书脑：总览、十卷、逐章、伏笔埋兑'))

    # —— 人物册 ——
    L.当 = '人物册'
    for 名, n, _ in 人们:
        for c in n.诸():
            if c.标: 归[c.标] = '人物册'
    def 卡(名, n, 大):
        r = 一览.get(名) or next((v for k, v in 一览.items() if k.startswith(名)), {})
        dl = ''.join('<dt>%s</dt><dd>%s</dd>' % (e(k), L.行内(r[k])) for k in ('又名', '身份', '岁', '首见', '所欲', '所惧', '所瞒', '病根', '全书之弧', '终局')
                     if r.get(k) and r[k] not in ('—', '无'))
        mv = 动.get(名, {})
        if mv:
            dl += '<dt>动机（逐卷）</dt><dd>%s</dd>' % '<br>'.join('<b>卷%s</b> 欲：%s；为：%s；瞒：%s%s' % (
                汉数[k] if k < 10 else '十', L.行内(v['欲']), L.行内(v['为']), L.行内(v['瞒']), ('；凭：' + L.行内(v['凭'])) if v['凭'] else '') for k, v in sorted(mv.items()))
        kn = 知.get(名, [])
        if kn:
            组 = {}
            for ch, what, why in kn:
                c0 = 首数(ch); kk = 章之卷(卷们, c0) if c0 else None
                组.setdefault(kk, []).append((ch, what, why))
            dl += '<dt>逐卷所知</dt><dd>%s</dd>' % ''.join('<details><summary>%s（%d）</summary>%s</details>' % (
                ('卷' + (汉数[kk] if kk < 10 else '十')) if kk else '章未定', len(v),
                '<br>'.join('第%s章：%s%s' % (e(ch), L.行内(w), ('〔由：%s〕' % e(y)) if y else '') for ch, w, y in v)) for kk, v in sorted(组.items(), key=lambda x: x[0] or 99))
        rel = 系.get(名, [])
        if rel:
            dl += '<dt>关系</dt><dd>%s</dd>' % '<br>'.join('<b>%s</b>：%s' % (('<a href="#%s">%s</a>' % (e(锚('人·' + o)), e(o))) if '人·' + o in 全标 else e(o), L.行内(h)) for o, h in rel)
        全档 = '<details><summary>全档</summary>%s</details>' % md(n.全行(), L)
        return '<div class="card" id="%s"><h3>%s<span class="hid">〔%s〕</span></h3><dl>%s</dl>%s</div>' % (e(锚(n.标)), e(n.题), e(n.标), dl, 全档)
    有节 = {名 for 名, _, _ in 人们}
    诸人 = ''.join('<div class="card"><h3>%s</h3><dl>%s</dl></div>' % (e(k), ''.join('<dt>%s</dt><dd>%s</dd>' % (e(h), L.行内(v)) for h, v in r.items() if h != '人' and v not in ('—', '无', '')))
                 for k, r in 一览.items() if not any(k.startswith(x) for x in 有节))
    体 = ('<header class="band"><div class="in"><div class="seal">书脑 · 人物册</div><h1>《九鼎镇气》人物册</h1><p class="lede">每人一卡：所欲所惧所瞒、逐卷动机、逐卷所知、关系、全档。自书脑〔部·二〕自动生成。</p><!--导--></div></header>'
          '<main class="band"><div class="in"><h2 id="%s">要角</h2><div class="cards">%s</div><h2>余角</h2><div class="cards">%s</div>%s</div></main>%s') % (
        e(锚('人册·一览')), ''.join(卡(a, b, True) for a, b, c in 人们 if c), ''.join(卡(a, b, False) for a, b, c in 人们 if not c),
        ('<h2>诸人</h2><div class="mini">%s</div>' % 诸人) if 诸人 else '', JS)
    # 知·X、动·X 之锚落于卡
    体 = 体.replace('</main>', ''.join('<span id="%s"></span>' % e(锚(t)) for t in sorted(全标) if t.split('·')[0] in ('知', '动') and 锚(t) not in 体) + '</main>')   # 〔1210〕sorted：集合之序随进程变，网页随稿之验须逐字同
    open(os.path.join(出, 档['人物册']), 'w', encoding='utf-8').write(页('九鼎镇气人物册', '人物册', 体, '《九鼎镇气》人物册'))

    # —— 动机图 ——
    L.当 = '动机图'
    谁序 = [名 for 名, _, _ in 人们 if 名 in 动] + [w for w in 动 if w not in 有节]
    头 = '<tr><th>人</th>%s</tr>' % ''.join('<th><a href="%s#%s">%s</a><br><small>第%d—%d章</small></th>' % (档['总站'], e(锚(n.标)), e(re.sub(r'^第.卷\s*', '', 题)), a, b) for k, 题, a, b, n in 卷们)
    行 = ''.join('<tr><td>%s</td>%s</tr>' % (('<a href="%s#%s">%s</a>' % (档['人物册'], e(锚('人·' + w)), e(w))) if '人·' + w in 全标 else e(w), ''.join(
        ('<td><b>欲</b> %s<br><b>为</b> %s<br><b>瞒</b> %s%s</td>' % (L.行内(动[w][k]['欲']), L.行内(动[w][k]['为']), L.行内(动[w][k]['瞒']),
                                                                   ('<br><b>凭</b> ' + L.行内(动[w][k]['凭'])) if 动[w][k]['凭'] else '')) if k in 动[w] else '<td class="note">—</td>'
        for k, _, _, _, _ in 卷们)) for w in 谁序)
    体 = ('<header class="band"><div class="in"><div class="seal">书脑 · 动机图</div><h1>《九鼎镇气》动机图</h1><p class="lede">人 × 卷：每人每卷所欲、所为、所瞒、凭什么。自书脑诸「动机之图」自动生成。</p><!--导--></div></header>'
          '<main class="band"><div class="in"><div class="scroll"><table class="mx"><thead>%s</thead><tbody>%s</tbody></table></div></div></main>') % (头, 行)
    open(os.path.join(出, 档['动机图']), 'w', encoding='utf-8').write(页('九鼎镇气动机图', '动机图', 体, '《九鼎镇气》动机图'))

    # —— 书脑全文 ——
    L.当 = '书脑'
    toc = []
    for p in 根.子:
        for c in [p] + (p.子 if p.级 <= 1 else []):
            for cc in ([c] + c.子 if c.级 == 2 else [c]):
                if cc.标 and cc.级 in (2, 3):
                    toc.append('<a class="%s" href="#%s">%s</a>' % ('s' if cc.级 == 3 else '', e(锚(cc.标)), e(cc.题)))
    体 = ('<header class="band"><div class="in"><div class="seal">书脑 · 全文</div><h1>《九鼎镇气》书脑</h1><p class="lede">唯一真本 九鼎镇气/书脑.md 之全文；每节带锚，诸标互链。</p><!--导--></div></header>'
          '<main class="band"><div class="in main"><nav class="toc">%s</nav><div class="read">%s</div></div></main>') % (
        ''.join(toc), md(根.全行(), L))
    open(os.path.join(出, 档['书脑']), 'w', encoding='utf-8').write(页('九鼎镇气书脑', '书脑', 体, '《九鼎镇气》书脑全文'))
    return {'写': n写, '重': 重, '悬': 悬, '人': len(人们), '伏': len(伏), '未兑': n未, '已定': sum(已定.values()), '标': len(全标)}


# ———————————— 自测 ————————————
样 = '''# 《测》书脑

## 总览 〔总·览〕

- **一句话之书**：「秦始皇找了一辈子不死药。」
- 进度：见〔部·七〕。

## 二、人物 〔部·二〕

### 人物一览 〔人册·一览〕

| 人 | 又名 | 身份 | 所欲 | 所惧 |
|---|---|---|---|---|
| 苏衍 | 衍娃子 | 记者 | 活着出去 | 等不起 |
| 老头（樗里闩） | 独眼的 | 守门人 | 护他 | 说出那二十年 |
| 村文书 | 无 | 村干部 | 照章办事 | 无 |

### 苏衍 〔人·苏衍〕

#### 苏衍·底 〔人·苏衍·底〕
二十三岁，见〔地·老宅〕。

### 老头（樗里闩） 〔人·老头〕

本节体。

### 七人之系 〔人册·七人之系〕

| 甲—乙 | 系 |
|---|---|
| 苏衍—老头 | 托孤与被瞒二十年 |

### 知情之时序 〔人册·知情之时序〕

#### 苏衍所知 〔知·苏衍〕
| 章 | 所知 | 由 |
|---|---|---|
| 1 | 地窖里一个不腐的秦人 | 亲见 |
| 40 | 城怎么死的 | 亲见 |

### 动机之图 〔人册·动机之图〕

#### 苏衍之图 〔动·苏衍〕
| 卷 | 所欲 | 所为 | 所瞒 | 凭什么 |
|---|---|---|---|---|
| 1 | 弄明白 | 独自下窖 | 线 | 不走先烧死 |

### 余角 〔人册·余角〕

### 动机之图 〔人册·余角动机之图〕

| 人 | 卷 | 要 | 做 | 瞒 |
|---|---|---|---|---|
| 老头 | 二 | 跟上 | 垫线 | 那一夜 |

## 三、时地物 〔部·三〕

### 老宅 〔地·老宅〕

土院。

## 五、全书大纲 〔部·五〕

#### 第一卷 守灵 〔卷·一〕

（第1—30章｜关中）

- 许诺：三问。

#### 第二卷 死城 〔卷·二〕

（第31—58章｜楼兰）

- 许诺：城。

## 六、各卷剧情 〔部·六〕

### 第一卷·剧情已定 〔卷·一·设计〕

#### 第1章 守灵 〔章·001〕

- **日期**：正月十七｜**字数**：约 4400
- **埋**：
  - 〔伏·001·01〕回字→3
  - 〔伏·001·02〕「没用上」→跨卷171
- **钩**：头顶脚步。

#### 第3章 出殡 〔章·003〕

- **兑**：
  - 〔兑·003·01〕回字（1）→轮

### 第二卷·待设计 〔卷·二·设计〕

待设计。

## 七、章录 〔部·七〕

### 章录总表 〔录·表〕

| 章 | 状 |
|---|---|
| 001 | 未写 |

## 八、联系账 〔部·八〕

### 伏笔埋兑总账 〔联·伏笔埋兑总账〕

| 标 | 伏 | 埋 | 兑 | 状 |
|---|---|---|---|---|
| 〔伏·001·01〕 | 回字→3 | 1 | 3 | 卷内 |
| 〔伏·001·02〕 | 「没用上」→跨卷171 | 1 | 171 | 跨卷待兑 |

### 卷内兑之账 〔联·卷内兑之账〕

| 标 | 所兑 | 兑于 | 埋于 |
|---|---|---|---|
| 〔兑·003·01〕 | 回字（1）→轮 | 3 | 1 |

### 未兑之列 〔联·未兑之列〕

- **跨卷待兑**（1）：〔伏·001·02〕；又见〔人·无此人〕
'''


def 自测():
    R = []
    t = tempfile.mkdtemp()
    try:
        os.makedirs(os.path.join(t, '九鼎镇气', '正文'))
        源 = os.path.join(t, '九鼎镇气', '书脑.md')
        open(源, 'w', encoding='utf-8').write(样)
        open(os.path.join(t, '九鼎镇气', '正文', '第001章_守灵.md'), 'w', encoding='utf-8').write('x')
        r = 生(源, t, t)
        rd = lambda k: open(os.path.join(t, 档[k]), encoding='utf-8').read()
        总, 人, 动, 经 = rd('总站'), rd('人物册'), rd('动机图'), rd('书脑')
        R.append(('进度认 九鼎镇气/正文/第001章：已写 1 / 288', r['写'] == 1 and '正文已写 1 / 288' in 总))
        R.append(('总览与一句话之书入总站', '秦始皇找了一辈子不死药' in 总 and 'id="t-总·览"' in 总))
        R.append(('十卷：卷名、章区、剧情已定／待设计之标', '守灵' in 总 and '第31—58章' in 总 and '剧情已定' in 总 and '待设计' in 总 and r['已定'] == 1))
        R.append(('逐章可展开（details·章之锚）', '<details id="t-章·001"' in 总 and '头顶脚步' in 总))
        R.append(('伏笔：埋→章链，卷内兑→章链，跨卷→卷链且标未兑',
                  'href="#t-章·003">3<' in 总 and 'href="#t-卷·二"' in 总 and 'class="un"' in 总 and '未兑·跨卷待兑' in 总 and r['未兑'] == 1))
        R.append(('卷内兑之账：埋于之章可点', 'id="t-兑·003·01"' in 总 and 'href="#t-章·001">1<' in 总))
        R.append(('人物卡：一览、逐卷动机、逐卷所知（按卷分组）、关系', all(x in 人 for x in ('id="t-人·苏衍"', '衍娃子', '弄明白', '不走先烧死', '卷一（1）', '卷二（1）', '托孤与被瞒二十年'))))
        R.append(('人物卡：老头（樗里闩）名正而配余角之动机', '垫线' in 人 and '说出那二十年' in 人))
        R.append(('无节之人入诸人', '村文书' in 人 and '照章办事' in 人))
        R.append(('动机图有格（含余角·汉数之卷）', '独自下窖' in 动 and '垫线' in 动 and '不走先烧死' in 动))
        R.append(('互链：人物册之标跨页至书脑，书脑页内即本页锚', 'href="九鼎镇气_书脑.html#t-地·老宅"' in 人 and 'href="#t-地·老宅"' in 经))
        R.append(('互链：总站之〔伏〕本页锚，书脑页之〔人·苏衍〕本页锚', 'href="#t-伏·001·02"' in 总 and 'href="#t-人·苏衍"' in 经))
        R.append(('悬标不链且报', '〔人·无此人〕' in 经 and 'href="#t-人·无此人"' not in 经 and r['悬'] == ['人·无此人']))
        R.append(('四页互导、有暗色之令牌', all(档['动机图'] in x and 档['书脑'] in x for x in (总, 人, 动, 经)) and 'prefers-color-scheme' in 总))
        src = open(os.path.abspath(__file__), encoding='utf-8').read()
        R.append(('源只书脑.md（⛔再读 json）', ('import ' + 'json') not in src and ('.' + 'json') not in src))
    finally:
        shutil.rmtree(t)
    for nm, ok in R: print('  %s %s' % ('✓' if ok else '⛔', nm))
    print('总站·自测 %d/%d' % (sum(o for _, o in R), len(R))); return all(o for _, o in R)


if __name__ == '__main__':
    a = sys.argv[1:]
    if '--自测' in a: sys.exit(0 if 自测() else 1)
    源 = a[a.index('--源') + 1] if '--源' in a else 源默
    r = 生(源, ROOT, ROOT)
    if r['重']: print('⚠ 重标：%s' % '、'.join(r['重'][:20]))
    if r['悬']: print('⚠ 悬标（引而无节）：%s' % '、'.join(r['悬'][:20]))
    print('✓ %s（自 九鼎镇气/书脑.md：标 %d、人 %d、伏 %d（未兑 %d）、剧情已定 %d/10 卷、正文已写 %d/%d 章）' % (
        '、'.join(f for n, f in 页们 if n != '脉络'), r['标'], r['人'], r['伏'], r['未兑'], r['已定'], r['写'], 总章数))
    print('  （脉络一页由 python3 工具/脉络.py 自出；本器只供其导与式）')
    sys.exit(1 if r['重'] else 0)
