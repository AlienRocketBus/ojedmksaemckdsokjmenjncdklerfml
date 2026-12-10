# -*- coding: utf-8 -*-
"""小说（正版之面·零 token）：读 九鼎镇气/正文/第NNN章_*.md（每章唯一之正版＝最新稿，工具/改稿.py 守之）
→ 生一页 九鼎镇气_小说.html（出于仓根）。作者已亲审封版之章（正文/封版录.json）不标；未在封版录者标「待你审定」。
每章题下标「最新稿·第N版·改于月日」（取 正文/改稿录.json）。

  页：左一栏目录（按卷分，点哪章到哪章；窄屏收成「目录」一钮），右是正文；
      字号可调、深浅可换、记读到何处（只记在读者自己的浏览器里，取不到也照常读）；
      不引任何外部之档（字体、脚本俱无），下载下来离线即读。
  只收正文/ 之正版（1210 作者令「最新稿一定要作为小说的这个最新稿」）：旧稿、改前之存⛔入。
  自动：工具/githooks/pre-commit 见正文之章、封版录或本器入提交即重生并入同一提交；
        全测「小说网页」之格查本页与重生之果逐字相同（不同即红）——不会旧。
  卷名与章段照 九鼎镇气/书脑.md 之〔卷·N〕与〔录·N卷〕（取不到则只列章）。

用：python3 工具/小说.py            # 重生 九鼎镇气_小说.html
    python3 工具/小说.py --验       # 只比：本页与重生之果同否（0 同｜1 不同）
    python3 工具/小说.py --出 <档>  # 生到别处（全测用）
    python3 工具/小说.py --自测"""
import html, json, os, re, sys, tempfile, shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
正文 = os.path.join(ROOT, '九鼎镇气', '正文')
录档 = os.path.join(正文, '封版录.json')
书脑 = os.path.join(ROOT, '九鼎镇气', '书脑.md')
出默 = os.path.join(ROOT, '九鼎镇气_小说.html')
总章数 = 288
汉 = '一二三四五六七八九十'


def 卷表(脑=书脑):
    """→ [(卷序, 卷名, 起章, 止章)]；取自书脑〔卷·N〕之名与〔录·N卷〕之段。"""
    if not os.path.exists(脑):
        return []
    t = open(脑, encoding='utf-8').read()
    名 = {}
    for m in re.finditer(r'^#### 第(.)卷 (\S+) 〔卷·.〕\s*$', t, re.M):
        名[m.group(1)] = m.group(2)
    表 = []
    for m in re.finditer(r'^#### 第(.)卷（第(\d+)—(\d+)章）章录', t, re.M):
        k = m.group(1)
        if k in 汉:
            表.append((汉.index(k) + 1, 名.get(k, ''), int(m.group(2)), int(m.group(3))))
    return sorted(set(表))


def 读录(录=录档):
    d = json.load(open(录, encoding='utf-8'))
    章们 = sorted(d.get('章', []), key=lambda x: int(x['号']))
    号们 = [int(x['号']) for x in 章们]
    assert len(号们) == len(set(号们)), '封版录有重号'
    return 章们


def 析章(路):
    """→ (章题, 页头, [段])；段：('p', 文) 或 ('hr', '')。"""
    行们 = open(路, encoding='utf-8').read().replace('\r\n', '\n').split('\n')
    题, 头, 段, 缓 = '', '', [], []

    def 收():
        if 缓:
            段.append(('p', ''.join(x.strip() for x in 缓)))
            缓.clear()
    for 行 in 行们:
        s = 行.strip()
        if not 题 and s.startswith('# '):
            题 = s[2:].strip(); continue
        if 题 and not 头 and not 段 and not 缓 and s and not s.startswith('---'):
            头 = s; continue
        if not s:
            收(); continue
        if re.fullmatch(r'-{3,}|\*{3,}', s):
            收(); 段.append(('hr', '')); continue
        缓.append(s)
    收()
    return 题, 头, 段


def 行内(s):
    s = html.escape(s, quote=False)
    return re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)


CSS = r''':root{color-scheme:light dark;--bg:#f7f2e7;--paper:#fffdf7;--ink:#1d1b17;--mute:#7a7161;--line:#e2d8c3;--acc:#8c2f1f;--side:#f1eadb;--hl:#efe3c6}
:root[data-theme=dark]{--bg:#121110;--paper:#1a1917;--ink:#e9e2d3;--mute:#a39a89;--line:#34302a;--acc:#e0806b;--side:#171614;--hl:#2b2620}
@media (prefers-color-scheme:dark){:root:not([data-theme=light]){--bg:#121110;--paper:#1a1917;--ink:#e9e2d3;--mute:#a39a89;--line:#34302a;--acc:#e0806b;--side:#171614;--hl:#2b2620}}
*{box-sizing:border-box;min-width:0}
html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font-family:"Songti SC","STSong","Noto Serif CJK SC","Source Han Serif SC","SimSun",serif;overflow-x:clip}
a{color:inherit;text-decoration:none}
.wrap{display:grid;grid-template-columns:280px 1fr;min-height:100vh}
nav{position:sticky;top:0;height:100vh;overflow:auto;background:var(--side);border-right:1px solid var(--line);padding:28px 18px 40px;font-family:system-ui,"PingFang SC","Microsoft YaHei",sans-serif}
nav .bk{font-size:26px;font-weight:800;letter-spacing:.12em;font-family:"Songti SC","STSong","Noto Serif CJK SC","SimSun",serif}
nav .st{color:var(--mute);font-size:13px;margin:6px 0 20px;line-height:1.6}
nav h3{font-size:13px;color:var(--mute);font-weight:600;margin:18px 0 6px;letter-spacing:.06em}
nav ol{list-style:none;margin:0;padding:0}
nav li a{display:block;padding:7px 10px;border-radius:6px;font-size:15px;line-height:1.4}
nav li a:hover{background:var(--hl)}
nav li a.on{background:var(--hl);color:var(--acc);font-weight:700}
nav .empty{color:var(--mute);font-size:13px;padding:4px 10px}
.tools{display:flex;gap:6px;margin-top:22px;flex-wrap:wrap}
.tools button{font:inherit;font-size:13px;padding:6px 10px;border:1px solid var(--line);background:var(--paper);color:var(--ink);border-radius:6px;cursor:pointer}
main{padding:32px max(2.5vw,16px) 120px}
article{max-width:var(--w,1240px);margin:0 auto 48px;background:var(--paper);border:1px solid var(--line);border-radius:10px;padding:clamp(24px,3.5vw,56px) clamp(18px,3vw,48px)}
article h2{font-size:1.7em;text-align:center;margin:0 0 .4em;letter-spacing:.08em;font-weight:800}
article .hd{text-align:center;color:var(--mute);font-size:.92em;margin:0 0 .5em;letter-spacing:.06em}
article .ver{text-align:center;color:var(--mute);font-size:12px;margin:0 0 2.2em;font-family:system-ui,sans-serif;letter-spacing:.04em}
article .ver b{color:var(--acc)}
article p{margin:0 0 .9em;text-indent:2em;line-height:1.95;font-size:var(--fs,19px)}
article hr{border:0;text-align:center;margin:1.8em 0}
article hr::before{content:"◇";color:var(--mute);font-size:14px}
.pn{display:flex;justify-content:space-between;gap:12px;margin-top:2.4em;padding-top:1.2em;border-top:1px solid var(--line);font-family:system-ui,sans-serif;font-size:14px}
.pn a{color:var(--acc)}
.cover{max-width:var(--w,1240px);margin:0 auto 40px;text-align:center;padding:32px 16px}
.cover h1{font-size:clamp(40px,8vw,72px);letter-spacing:.2em;margin:0;font-weight:900}
.cover p{color:var(--mute);font-family:system-ui,sans-serif;font-size:15px;line-height:1.8}
.menu{display:none}
@media (max-width:820px){
 .wrap{grid-template-columns:1fr}
 nav{position:fixed;inset:0 auto 0 0;width:min(86vw,320px);z-index:20;padding-top:64px;transform:translateX(-105%);transition:transform .2s;box-shadow:0 0 40px rgba(0,0,0,.25)}
 nav.open{transform:none}
 .menu{display:block;position:fixed;top:12px;left:12px;z-index:21;font:inherit;font-family:system-ui,sans-serif;font-size:14px;padding:8px 14px;border-radius:20px;border:1px solid var(--line);background:var(--paper);color:var(--ink)}
 main{padding-top:64px}
}
@media print{nav,.menu,.pn,.tools{display:none}.wrap{display:block}article{border:0;page-break-after:always}}
'''

JS = r'''(function(){
var R=document.documentElement,S=null;try{S=window.localStorage}catch(e){}
function g(k){try{return S&&S.getItem(k)}catch(e){return null}}function p(k,v){try{S&&S.setItem(k,v)}catch(e){}}
var fs=parseInt(g('jd_fs')||'19',10);function setfs(v){fs=Math.max(15,Math.min(28,v));R.style.setProperty('--fs',fs+'px');p('jd_fs',fs)}setfs(fs);
var WS=[['中','900px'],['宽','1240px'],['满','100%']],wi=parseInt(g('jd_w')||'1',10);if(!(wi>=0&&wi<3))wi=1;function setw(i){wi=i;R.style.setProperty('--w',WS[i][1]);p('jd_w',i);var b=document.getElementById('ww');if(b)b.textContent='宽窄：'+WS[i][0]}setw(wi);
document.getElementById('ww').onclick=function(){setw((wi+1)%3)};
var th=g('jd_th');if(th)R.setAttribute('data-theme',th);
document.getElementById('fp').onclick=function(){setfs(fs+1)};document.getElementById('fm').onclick=function(){setfs(fs-1)};
document.getElementById('tt').onclick=function(){var d=R.getAttribute('data-theme');var dark=d?d==='dark':matchMedia('(prefers-color-scheme: dark)').matches;var n=dark?'light':'dark';R.setAttribute('data-theme',n);p('jd_th',n)};
var nav=document.querySelector('nav'),mb=document.querySelector('.menu');mb.onclick=function(){nav.classList.toggle('open')};
nav.addEventListener('click',function(e){if(e.target.closest('a'))nav.classList.remove('open')});
var arts=[].slice.call(document.querySelectorAll('article')),links={};
[].slice.call(nav.querySelectorAll('a[href^="#c"]')).forEach(function(a){links[a.getAttribute('href').slice(1)]=a});
if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){for(var k in links)links[k].classList.remove('on');var l=links[e.target.id];if(l){l.classList.add('on');p('jd_at',e.target.id)}}})},{rootMargin:'0px 0px -70% 0px'});arts.forEach(function(a){io.observe(a)})}
var at=g('jd_at');if(at&&!location.hash&&document.getElementById(at)){var b=document.getElementById('goon');if(b){b.style.display='inline';b.onclick=function(){document.getElementById(at).scrollIntoView()}}}
})();'''


def 版之(n):
    p = os.path.join(正文, '改稿录.json')
    if not os.path.exists(p):
        return None
    vs = json.load(open(p, encoding='utf-8')).get('章', {}).get(str(n))
    return (len(vs), vs[-1]['日'], vs[-1]['指'][:12]) if vs else None


def 生(出=出默, 录=录档, 脑=书脑):
    封们 = {int(x['号']): x.get('封', '') for x in (读录(录) if os.path.exists(录) else [])}
    卷们 = 卷表(脑)
    书 = []
    for f in sorted(os.listdir(正文)):
        m = re.match(r'^第(\d{3})章_[^/]+\.md$', f)
        if not m or re.search(r'改前|旧定稿|放开稿|封版前', f):
            continue
        n = int(m.group(1))
        题, 头, 段 = 析章(os.path.join(正文, f))
        书.append((n, 题 or '第%d章' % n, 头, 段, 封们.get(n)))

    def 卷之(n):
        for k, nm, a, b in 卷们:
            if a <= n <= b:
                return k, nm, a, b
        return 0, '', 0, 0
    # 目录
    目 = []
    已卷 = {}
    for n, 题, *_ in 书:
        已卷.setdefault(卷之(n), []).append((n, 题))
    for key in sorted(已卷):
        k, nm, a, b = key
        if k:
            目.append('<h3>第%s卷　%s（第%d—%d章）</h3>' % (汉[k - 1], html.escape(nm), a, b))
        目.append('<ol>' + ''.join('<li><a href="#c%03d">%s</a></li>' % (n, html.escape(题)) for n, 题 in 已卷[key]) + '</ol>')
    if not 书:
        目.append('<div class="empty">尚无正文</div>')
    # 正文
    体 = []
    for i, (n, 题, 头, 段, 封) in enumerate(书):
        k, nm, a, b = 卷之(n)
        前 = '<a href="#c%03d">← %s</a>' % (书[i - 1][0], html.escape(书[i - 1][1])) if i else '<a href="#top">↑ 卷首</a>'
        后 = '<a href="#c%03d">%s →</a>' % (书[i + 1][0], html.escape(书[i + 1][1])) if i + 1 < len(书) else '<span>（下一章写好后自动收入）</span>'
        块 = ['<article id="c%03d">' % n, '<h2>%s</h2>' % html.escape(题)]
        if 头:
            块.append('<div class="hd">%s</div>' % html.escape(头))
        v = 版之(n)
        块.append('<div class="ver">最新稿%s%s</div>' % ('·第%d版·改于%s·指纹 %s' % v if v else '', '' if 封 is not None else '　<b>待你审定</b>'))
        for t, s in 段:
            块.append('<hr>' if t == 'hr' else '<p>%s</p>' % 行内(s))
        块.append('<div class="pn">%s%s</div></article>' % (前, 后))
        体.append('\n'.join(块))
    待 = sum(1 for x in 书 if x[4] is None)
    状 = '已写 %d 章 · 全书 %d 章' % (len(书), 总章数) + ('<br>其中待你审定 %d 章' % 待 if 待 else '<br>俱已经你审定')
    页 = '''<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>九鼎镇气</title><meta name="description" content="《九鼎镇气》正版全文（每章最新稿；随改随更新）">
<style>%s</style></head>
<body id="top"><button class="menu" type="button">☰ 目录</button>
<div class="wrap"><nav aria-label="目录"><div class="bk">九鼎镇气</div><div class="st">%s</div>%s
<div class="tools"><button id="fm" type="button">字 −</button><button id="fp" type="button">字 ＋</button><button id="tt" type="button">深 / 浅</button><button id="ww" type="button">宽窄：宽</button></div></nav>
<main><div class="cover"><h1>九鼎镇气</h1><p>秦始皇找了一辈子不死药。他找着了。他没用上。</p><p>%s　<a id="goon" href="#" style="display:none;color:var(--acc)">接着上回读 →</a></p></div>
%s
</main></div><script>%s</script></body></html>
''' % (CSS, 状, '\n'.join(目), 状.replace('<br>', '　'), '\n'.join(体), JS)
    open(出, 'w', encoding='utf-8').write(页)
    return len(书)


def 验():
    t = tempfile.mkdtemp()
    try:
        p = os.path.join(t, 'x.html')
        生(p)
        旧 = open(出默, encoding='utf-8').read() if os.path.exists(出默) else ''
        return open(p, encoding='utf-8').read() == 旧
    finally:
        shutil.rmtree(t)


def 自测():
    R = []
    t = tempfile.mkdtemp()
    try:
        z = os.path.join(t, '第001章_试.md')
        open(z, 'w', encoding='utf-8').write('# 第1章 试\n\n正月十七·余九股\n\n头一段。\n\n“话。”\n\n---\n\n末段<b>。\n')
        global 正文
        旧正文 = 正文; 正文 = t
        try:
            题, 头, 段 = 析章(z)
            R.append(('析章：题、页头、段、分隔', 题 == '第1章 试' and 头 == '正月十七·余九股' and 段 == [('p', '头一段。'), ('p', '“话。”'), ('hr', ''), ('p', '末段<b>。')]))
            录 = os.path.join(t, '录.json'); json.dump({'章': [{'号': 1, '档': '第001章_试.md', '封': '1209'}]}, open(录, 'w', encoding='utf-8'), ensure_ascii=False)
            open(os.path.join(t, '第001章_试_放开稿_改前1210.md'), 'w', encoding='utf-8').write('# 旧\n')
            o = os.path.join(t, 'o.html'); n = 生(o, 录, os.path.join(t, '无.md'))
            s = open(o, encoding='utf-8').read()
            R.append(('只收正版（旧稿⛔入）、有目录锚', n == 1 and 'href="#c001"' in s and 'id="c001"' in s and '待你审定' not in s))
            open(os.path.join(t, '第002章_新.md'), 'w', encoding='utf-8').write('# 第2章 新\n\n页头\n\n文。\n')
            n = 生(o, 录, os.path.join(t, '无.md')); s = open(o, encoding='utf-8').read()
            R.append(('未审之章亦收、标「待你审定」', n == 2 and 'id="c002"' in s and '待你审定' in s))
            os.remove(os.path.join(t, '第002章_新.md'))
            R.append(('正文转义（⛔注入）', '末段&lt;b&gt;。' in s))
            R.append(('不引外档（离线可读）', 'http://' not in s and 'https://' not in s and '<link' not in s and 'src=' not in s))
            os.remove(z); 生(o, 录, os.path.join(t, '无.md'))
            R.append(('无章亦生', '尚无' in open(o, encoding='utf-8').read()))
        finally:
            正文 = 旧正文
        R.append(('卷表取自书脑', len(卷表()) >= 3))
    finally:
        shutil.rmtree(t)
    for nm, ok in R:
        print('  %s %s' % ('✓' if ok else '⛔', nm))
    print('小说·自测 %d/%d' % (sum(o for _, o in R), len(R)))
    return all(o for _, o in R)


if __name__ == '__main__':
    a = sys.argv[1:]
    if '--自测' in a:
        sys.exit(0 if 自测() else 1)
    if '--验' in a:
        ok = 验(); print('✓ 小说网页与定稿同' if ok else '⛔ 小说网页未随定稿重生：python3 工具/小说.py'); sys.exit(0 if ok else 1)
    出 = a[a.index('--出') + 1] if '--出' in a else 出默
    n = 生(出)
    print('✓ %s（正版 %d 章，读 九鼎镇气/正文/）' % (os.path.relpath(出, ROOT), n))
