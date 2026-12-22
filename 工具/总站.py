# -*- coding: utf-8 -*-
"""总站（书脑的网页·零 token）：直读唯一书脑 九鼎镇气/书脑.md（Markdown 唯一真本）→ 九鼎镇气_书脑.html（出于仓根）：全文一页，每节带锚，凡「〔类·名〕」之标点之即到其节。
⛔手改网页：改 九鼎镇气/书脑.md 再跑本器。
用：python3 工具/总站.py [--源 <书脑.md>]｜--自测"""
import os as _o, sys as _s
_s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__)))
try:
    import _账  # 跑账·自记
except Exception:
    pass
import html, os, re, sys, tempfile, shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
源默 = os.path.join(ROOT, '九鼎镇气', '书脑.md')
标类 = '总|部|世|鼎|律|人册|人|知|动|时|地|物|史|纲|卷|单|章|录|伏|兑|联|改|待'
标式 = re.compile(r'〔((?:%s)·[^〔〕\n]{1,60})〕' % 标类)
题式 = re.compile(r'^(#{1,6})\s+(.*?)(?:\s*〔((?:%s)·[^〔〕]+)〕)?\s*$' % 标类)
页们 = (('书脑', '九鼎镇气_书脑.html'), ('小说', '九鼎镇气_小说.html'))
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
@media(max-width:900px){.main{grid-template-columns:minmax(0,1fr)}.toc{position:static;max-height:none;border-left:0;padding-left:0;display:flex;flex-wrap:wrap;gap:2px 12px}.toc a.s{display:none}}
'''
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
    """标之锚：页内有之即链到其节。"""
    def __init__(s, 全标):
        s.全 = 全标

    def href(s, t):
        return '#' + 锚(t)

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


# ———————————— 生 ————————————
def 生(源, 出):
    根 = 读书脑(源)
    全 = [n for n in 根.诸() if n.标]
    重 = sorted({n.标 for n in 全 if sum(1 for m in 全 if m.标 == n.标) > 1})
    全标 = {n.标 for n in 全}
    文 = open(源, encoding='utf-8').read()
    伏兑 = set(re.findall(r'〔((?:伏|兑)·\d{3}·\d{2})〕', 文))
    悬 = sorted({t for t in 标式.findall(文) if t not in 全标 | 伏兑 and '章号' not in t})
    L = 链(全标)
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
    return {'重': 重, '悬': 悬, '标': len(全标), '伏': len(伏兑)}


# ———————————— 自测 ————————————
样 = '''# 《测》书脑

## 总览 〔总·览〕

- **一句话之书**：「秦始皇找了一辈子不死药。」
- 见〔地·老宅〕，又见〔人·无此人〕

## 二、人物 〔部·二〕

### 苏衍 〔人·苏衍〕

| 人 | 身份 |
|---|---|
| 苏衍 | 记者，见〔地·老宅〕 |

## 三、时地物 〔部·三〕

### 老宅 〔地·老宅〕

土院。

![图一](图/一.png)

#### 第1章 守灵 〔章·001〕

- **埋**：
  - 〔伏·001·01〕回字→3
'''


def 自测():
    R = []
    t = tempfile.mkdtemp()
    try:
        源 = os.path.join(t, '书脑.md')
        open(源, 'w', encoding='utf-8').write(样)
        r = 生(源, t)
        经 = open(os.path.join(t, 档['书脑']), encoding='utf-8').read()
        R.append(('全文入页：句、表、列', all(x in 经 for x in ('秦始皇找了一辈子不死药', '<td>苏衍</td>', '回字→3'))))
        R.append(('每节带锚、标可点', 'id="t-地·老宅"' in 经 and 'href="#t-地·老宅"' in 经))
        R.append(('书目：二三级之节入目', '<a class="s" href="#t-人·苏衍">苏衍</a>' in 经))
        R.append(('图照现（页在仓根，前加 九鼎镇气/）', 'src="九鼎镇气/图/一.png"' in 经))
        R.append(('悬标不链且报', 'href="#t-人·无此人"' not in 经 and r['悬'] == ['人·无此人']))
        R.append(('两页互导、有暗色之令牌', all(f in 经 for f in 档.values()) and 'prefers-color-scheme' in 经))
        open(源, 'a', encoding='utf-8').write('\n### 又一处老宅 〔地·老宅〕\n')
        R.append(('一标两节即报重', 生(源, t)['重'] == ['地·老宅']))
    finally:
        shutil.rmtree(t)
    for nm, ok in R: print('  %s %s' % ('✓' if ok else '⛔', nm))
    print('总站·自测 %d/%d' % (sum(o for _, o in R), len(R))); return all(o for _, o in R)


if __name__ == '__main__':
    a = sys.argv[1:]
    if '--自测' in a: sys.exit(0 if 自测() else 1)
    源 = a[a.index('--源') + 1] if '--源' in a else 源默
    r = 生(源, ROOT)
    if r['重']: print('⚠ 重标：%s' % '、'.join(r['重'][:20]))
    if r['悬']: print('⚠ 悬标（引而无节）：%s' % '、'.join(r['悬'][:20]))
    print('✓ %s（自 九鼎镇气/书脑.md：标 %d、伏与兑 %d）' % (档['书脑'], r['标'], r['伏']))
    sys.exit(1 if r['重'] else 0)
