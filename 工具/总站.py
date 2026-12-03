# -*- coding: utf-8 -*-
"""总站（零 token·W940 环2）：二稿唯一圣经之机读（设定/书脑/二稿圣经.json）＋全书新纲（设定/书脑/新纲.json）＋二稿正文之进度（二稿/第NNN章*.md）
→ 三页：九鼎镇气_总站.html（总图：十卷之路、每卷之人律物鼎伏笔、九鼎谱、世界之律、揭示之线、全书之钟、前史、地与物、写作进度）、
         九鼎镇气_人物册.html（逐人之档、系、知情之时序）、九鼎镇气_动机图.html（人×卷：所欲、所为、所瞒）。
三页⛔手改：改圣经（设定/00_九鼎镇气_圣经.md 与其 json）再跑本器；卷後.py 每十章单元随跑。
用：python3 工具/总站.py [--源 <json>]｜--自测"""
import os as _o, sys as _s
_s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__)))
try:
    import _账  # 跑账·自记
except Exception:
    pass
import html, json, os, re, sys, glob, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
源默 = os.path.join(ROOT, '设定', '书脑', '二稿圣经.json')
纲默 = os.path.join(ROOT, '设定', '书脑', '新纲.json')
总章数 = 288
CSS = r''':root{color-scheme:light dark;--bg:light-dark(#f6f1e6,#14130f);--ink:light-dark(#1c1a16,#ece5d6);--mute:light-dark(#6b6354,#a59d8c);--line:light-dark(#d9cfbb,#3a362d);--br:light-dark(#2f5d50,#6fb09c);--brs:light-dark(#dfe9e3,#1d2a26);--cin:light-dark(#b3261e,#ef6a5f);--card:light-dark(#fbf8f1,#1b1a15)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16.5px/1.8 "Noto Sans SC",system-ui,sans-serif;overflow-x:clip}
.band{padding-block:clamp(24px,4vw,56px);padding-left:max(5vw,16px,env(safe-area-inset-left,0px));padding-right:max(5vw,16px,env(safe-area-inset-right,0px))}
.in{max-width:1240px;margin:0 auto}
h1,h2,h3,h4{font-family:"Noto Serif SC",serif;line-height:1.2;letter-spacing:-.01em;margin:0}
h1{font-size:clamp(32px,5vw,52px);font-weight:900}
h2{font-size:clamp(24px,3vw,32px);margin-bottom:16px}
h3{font-size:22px;margin-bottom:10px}
h3 small,h4 small{font:500 14px "Noto Sans SC",sans-serif;color:var(--mute);margin-left:6px}
.top{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,1fr);gap:clamp(20px,4vw,56px);align-items:end}
.lede{font-size:18px;margin:14px 0 0;max-width:40em}
.seal{display:inline-block;border:2px solid var(--cin);color:var(--cin);font:700 14px "Noto Serif SC",serif;padding:2px 8px;border-radius:3px;margin-bottom:14px}
.note{color:var(--mute);font-size:14px;margin-top:10px}
.sr{display:grid;grid-template-columns:minmax(0,11em) minmax(0,1fr) 3em 6em;gap:10px;align-items:center;font-size:14px;padding:5px 0;border-bottom:1px solid var(--line)}
.sr small{display:block;color:var(--mute);font-size:13px;line-height:1.3}
.sn{line-height:1.35}
.sb{height:12px;background:var(--brs);border-radius:2px;overflow:hidden}
.sb i{display:block;height:100%;background:color-mix(in srgb,var(--br) 45%,var(--bg))}
.win .sb i{background:var(--cin)}
.win .sn,.win .sv{font-weight:700;color:var(--cin)}
.sv{font-variant-numeric:tabular-nums;text-align:right}
.sf{color:var(--mute);white-space:nowrap}
.road{margin-top:clamp(24px,3vw,40px);display:flex;gap:3px;background:var(--br);padding:3px;border-radius:4px}
.st{display:flex;flex-direction:column;justify-content:space-between;min-height:132px;padding:10px 8px;background:var(--brs);color:var(--ink);text-decoration:none;border-radius:2px;position:relative}
.st:hover,.st:focus-visible{background:var(--card);outline:2px solid var(--cin)}
.st b{font:700 18px/1.2 "Noto Serif SC",serif}
.st span{font-size:13px;color:var(--mute);line-height:1.3}
.st em{font-style:normal;font-size:13px;font-variant-numeric:tabular-nums;color:var(--br)}
.road-cap{display:flex;justify-content:space-between;font-size:13px;color:var(--mute);margin-top:6px}
.main{display:grid;grid-template-columns:minmax(0,15em) minmax(0,1fr);gap:clamp(20px,4vw,56px)}
.toc{position:sticky;top:16px;align-self:start;font-size:14px;border-left:2px solid var(--br);padding-left:14px}
.toc a{display:block;color:var(--ink);text-decoration:none;padding:3px 0}
.toc a:hover{color:var(--cin)}
.read{max-width:46em}
.vol{padding:20px 0 14px;border-top:1px solid var(--line)}
.vol p{margin:0 0 12px}
.k{padding-left:4.2em;text-indent:-4.2em}
.k span{display:inline-block;width:3.6em;text-indent:0;margin-right:.6em;font-weight:700;color:var(--br)}
.k-兑现 span{color:var(--cin)}
.k-新谜 span{color:var(--ink)}
.box{background:var(--card);border:1px solid var(--line);border-radius:4px;padding:18px 20px;margin:0 0 20px}
.box p{margin:0 0 10px}
.scroll{overflow-x:auto}
table{border-collapse:collapse;width:100%;font-size:15px}
th,td{text-align:left;vertical-align:top;padding:9px 10px;border-bottom:1px solid var(--line)}
th{font-weight:700;color:var(--mute);font-size:14px}
td.n{font-variant-numeric:tabular-nums;white-space:nowrap}
td:first-child{font-weight:700;white-space:nowrap}
.vcs{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}
.vc{background:var(--card);border:1px solid var(--line);border-radius:4px;padding:16px 18px}
.vc h4{font-size:18px;margin-bottom:8px}
.vc dl{margin:0;font-size:15px}
.vc dt{font-weight:700;color:var(--br);margin-top:8px}
.vc dd{margin:0}
details{border-top:1px solid var(--line);padding:12px 0}
summary{cursor:pointer;font:700 18px "Noto Serif SC",serif}
details[open] summary{margin-bottom:12px}
.alt{background:var(--brs)}
@media(max-width:900px){.top{grid-template-columns:minmax(0,1fr)}.main{grid-template-columns:minmax(0,1fr)}.toc{position:static;display:flex;flex-wrap:wrap;gap:4px 14px;border-left:0;padding-left:0}.vcs{grid-template-columns:minmax(0,1fr)}}
@media(max-width:700px){.road{flex-direction:column}.st{flex:none!important;min-height:0;flex-direction:row;align-items:baseline;gap:10px}.st span{flex:1}.sr{grid-template-columns:minmax(0,1fr) 3em 5.5em}.sb{grid-column:1/-1;grid-row:2}}
.tabs{display:flex;flex-wrap:wrap;gap:6px 14px;font-size:15px;margin:10px 0 0}.tabs a{color:var(--br);text-decoration:none;border-bottom:1px solid var(--line)}.tabs a:hover{color:var(--cin)}
.prog{height:10px;background:var(--brs);border-radius:3px;overflow:hidden;margin:8px 0}.prog i{display:block;height:100%;background:var(--cin)}
.lad{position:relative;height:18px;margin:3px 0;background:var(--brs);border-radius:2px}.lad i{position:absolute;top:3px;height:12px;background:var(--br);border-radius:2px}.lad b{position:absolute;top:-1px;font:500 12px 'Noto Sans SC';color:var(--ink);white-space:nowrap}
.lrow{display:grid;grid-template-columns:minmax(0,9em) minmax(0,1fr);gap:10px;align-items:center;font-size:14px}
.card{background:var(--card);border:1px solid var(--line);border-radius:4px;padding:16px 18px}.card h3{font-size:20px}.card dl{margin:6px 0 0;font-size:15px}.card dt{font-weight:700;color:var(--br);margin-top:6px}.card dd{margin:0}
.cards{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}.mini{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
.mx td{font-size:13.5px;min-width:11em}.mx th{position:sticky;top:0;background:var(--bg)}
.tag{display:inline-block;font-size:12.5px;border:1px solid var(--line);border-radius:3px;padding:0 6px;margin:2px 4px 2px 0;color:var(--mute)}
@media(max-width:900px){.cards{grid-template-columns:minmax(0,1fr)}.mini{grid-template-columns:minmax(0,1fr)}}'''
e = lambda s: html.escape(str(s if s is not None else ''))

def 页(题, 体, 述=''):
    return ('<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            '<title>%s</title><link rel="preconnect" href="https://fonts.googleapis.com">'
            '<link href="https://fonts.googleapis.com/css2?family=Noto+Serif+SC:wght@500;700;900&family=Noto+Sans+SC:wght@400;500;700&display=swap" rel="stylesheet">'
            '<style>%s</style></head><body>%s</body></html>') % (e(题), CSS, 体)

def 导(当):
    return '<nav class="tabs">' + ''.join('<a href="%s"%s>%s</a>' % (f, ' style="color:var(--cin)"' if n == 当 else '', n) for n, f in (
        ('总站', '九鼎镇气_总站.html'), ('人物册', '九鼎镇气_人物册.html'), ('动机图', '九鼎镇气_动机图.html'))) + '</nav>'

def 进度(root):
    fs = glob.glob(os.path.join(root, '二稿', '第[0-9][0-9][0-9]章*.md'))
    return sorted({int(re.search(r'第(\d{3})章', os.path.basename(f)).group(1)) for f in fs})

def 表(头, 行):
    return '<div class="scroll"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (
        ''.join('<th>%s</th>' % e(h) for h in 头), ''.join('<tr>%s</tr>' % ''.join('<td>%s</td>' % e(c) for c in r) for r in 行))

def 卷名(v):
    return re.sub(r'^第.卷\s*', '', v['name']).split('（')[0]

def 生(数, 纲, 写, 出):
    域 = 数['域']; A, B1, B2, C = (域.get(k, {}) for k in ('A', 'B1', 'B2', 'C'))
    人 = list(B1.get('characters', [])) + list(B2.get('characters', []))
    动 = list(B1.get('motives', [])) + list(B2.get('motives', []))
    知 = list(B1.get('knowledge', [])) + list(B2.get('knowledge', []))
    系 = list(B1.get('relations', [])) + list(B2.get('relations', []))
    卷 = 纲['volumes']; 鼎 = {d['vol']: d for d in A.get('ding', [])}; 历 = {c['vol']: c for c in C.get('calendar', [])}
    在 = lambda ch, v: v['chapters'][0] <= (ch or 0) <= v['chapters'][1]
    n写 = len(写)
    # —— 总站 ——
    路 = ''.join('<a class="st" href="#v%d" style="flex:%d"><b>%s</b><span>%s</span><em>%d—%d</em></a>' % (
        i + 1, v['chapters'][1] - v['chapters'][0] + 1, e(卷名(v)), e((鼎.get(i + 1) or {}).get('name', '')),
        v['chapters'][0], v['chapters'][1]) for i, v in enumerate(卷))
    卷块 = []
    for i, v in enumerate(卷, 1):
        谁 = sorted({m['who'] for m in 动 if m.get('vol') == i})
        律 = [r['name'] for r in A.get('rules', []) if 在(r.get('first_shown_ch'), v)]
        埋 = [t['name'] for t in A.get('terms', []) if 在(t.get('first_ch'), v)]
        兑 = [t['name'] for t in A.get('terms', []) if 在(t.get('payoff_ch'), v)]
        物 = [x['name'] for x in C.get('items', []) if 在(x.get('first_ch'), v)]
        地 = [p['name'] for p in C.get('places', []) if p.get('vol') == i]
        d = 鼎.get(i) or {}; c = 历.get(i) or {}
        w = sum(1 for n in 写 if 在(n, v))
        tag = lambda xs: ''.join('<span class="tag">%s</span>' % e(x) for x in xs) or '<span class="note">—</span>'
        卷块.append('<section class="vol" id="v%d"><h3>%s <small>第%d—%d章｜%s｜已写 %d/%d</small></h3>'
                    '<p class="k k-许诺"><span>许诺</span>%s</p><p class="k k-兑现"><span>兑现</span>%s</p><p class="k k-新谜"><span>新谜</span>%s</p>'
                    '<p class="k"><span>鼎</span>%s</p><p class="k"><span>钟</span>%s</p>'
                    '<dl class="card" style="margin-top:8px"><dt>出场之人</dt><dd>%s</dd><dt>首演之律</dt><dd>%s</dd><dt>计划初见之词（可提前）</dt><dd>%s</dd><dt>兑现之词</dt><dd>%s</dd><dt>计划初见之物（可提前）</dt><dd>%s</dd><dt>地</dt><dd>%s</dd></dl></section>' % (
            i, e(v['name']), v['chapters'][0], v['chapters'][1], e(c.get('strands', '')), w, v['chapters'][1] - v['chapters'][0] + 1,
            e(v['promise']), e(v['payoff']), e(v['new_mystery']),
            e('%s（%s）·职：%s·病：%s·物：%s' % (d.get('name', '—'), d.get('place', ''), d.get('duty', ''), d.get('sickness', ''), d.get('creature', ''))) if d else '—',
            e('%s → %s｜%s｜%s' % (c.get('start', ''), c.get('end', ''), c.get('season', ''), c.get('notes', ''))) if c else '—',
            tag(谁), tag(律), tag(埋), tag(兑), tag(物), tag(地)))
    梯 = []
    for t in sorted(A.get('terms', []), key=lambda t: (t.get('first_ch') or 999)):
        a, b = t.get('first_ch') or 0, t.get('payoff_ch') or 0
        if not a: continue
        b = max(a, b)
        梯.append('<div class="lrow"><span>%s <small class="note">%d→%s</small></span><div class="lad"><i style="left:%.2f%%;width:%.2f%%"></i></div></div>' % (
            e(t['name']), a, b if b != a else '', (a - 1) / 总章数 * 100, max(0.6, (b - a + 1) / 总章数 * 100)))
    鼎表 = 表(['鼎', '所在', '卷', '章', '职', '病', '物', '代价', '当面之问', '答'], [
        (d['name'], d['place'], d['vol'], '%s—%s' % (d['ch_from'], d['ch_to']), d['duty'], d['sickness'], d['creature'], d['cost'], d['question'], d['answer']) for d in A.get('ding', [])])
    律表 = 表(['律', '律文', '首演', '代价'], [(r['name'], r['statement'], r.get('first_shown_ch') or '—', r.get('cost', '')) for r in A.get('rules', [])])   # 〔1203〕⛔栏（forbid·禁写之清单）删：律只书正面之实
    钟表 = 表(['卷', '起', '止', '节令', '股', '记'], [(c['vol'], c['start'], c['end'], c['season'], c['strands'], c['notes']) for c in C.get('calendar', [])])
    史表 = 表(['何时', '何事', '谁', '揭於'], [(p['when'], p['event'], p['who'], p['revealed_ch'] or '—') for p in C.get('prehistory', [])])
    地表 = 表(['地', '卷', '章', '样子', '事'], [(p['name'], p['vol'], '%s—%s' % (p['ch_from'], p['ch_to']), p['look'], p['events']) for p in C.get('places', [])])
    物表 = 表(['物', '样', '用', '律', '计划初见（可提前）', '去向'], [(x['name'], x['look'], x['use'], x['rules'], x['first_ch'] or '—', x['fate']) for x in C.get('items', [])])
    词表 = 表(['词', '义', '计划初见（可提前）', '兑现'], [(t['name'], t['def'], t['first_ch'] or '—', t['payoff_ch'] or '—') for t in A.get('terms', [])])
    体 = ('<header class="band"><div class="in"><div class="seal">二稿 · 总站即总图</div><h1>《九鼎镇气》总站</h1>'
          '<p class="lede">全书一张图：十卷、九鼎、诸律、伏笔与兑现、人物与动机、时间与地，俱自二稿唯一圣经与全书新纲自动生成；每写完十章随更。</p>'
          '<div class="prog" aria-label="写作进度"><i style="width:%.2f%%"></i></div><p class="note">二稿已写 %d / %d 章%s。源：设定/00_九鼎镇气_圣经.md（机读 设定/书脑/二稿圣经.json）、设定/全书新纲_W939.md。</p>%s'
          '<nav class="road" aria-label="十卷之路">%s</nav><div class="road-cap"><span>正月·关中守灵</span><span>每段宽度按章数</span><span>除夕·骊山</span></div></div></header>'
          '<main class="band"><div class="in main"><nav class="toc"><a href="#map">总图·十卷</a><a href="#ding">九鼎谱</a><a href="#rules">世界之律</a><a href="#ladder">揭示之线</a><a href="#clock">全书之钟</a><a href="#pre">前史</a><a href="#place">地之册</a><a href="#item">物之册</a><a href="#term">术语</a></nav><div class="read" style="max-width:none">'
          '<h2 id="map">总图·十卷</h2>%s<h2 id="ding" style="margin-top:40px">九鼎谱</h2>%s<h2 id="rules" style="margin-top:40px">世界之律</h2>%s'
          '<h2 id="ladder" style="margin-top:40px">揭示之线（词之计划初见（可提前）→兑现·横轴第1—288章）</h2>%s<h2 id="clock" style="margin-top:40px">全书之钟</h2>%s'
          '<h2 id="pre" style="margin-top:40px">前史年表</h2>%s<h2 id="place" style="margin-top:40px">地之册</h2>%s<h2 id="item" style="margin-top:40px">物之册</h2>%s<h2 id="term" style="margin-top:40px">术语</h2>%s'
          '</div></div></main>') % (n写 / 总章数 * 100, n写, 总章数, ('（第%d—%d章）' % (min(写), max(写))) if 写 else '', 导('总站'), 路,
                                  ''.join(卷块), 鼎表, 律表, ''.join(梯), 钟表, 史表, 地表, 物表, 词表)
    open(os.path.join(出, '九鼎镇气_总站.html'), 'w', encoding='utf-8').write(页('九鼎镇气总站', 体))
    # —— 人物册 ——
    def 卡(p, 大):
        mine = sorted([k for k in 知 if k['who'] == p['name']], key=lambda k: k['ch'] or 0)
        rel = [r for r in 系 if p['name'] in (r['a'], r['b'])]
        f = [('又名', p['aliases']), ('身份', p['role']), ('岁', p['age']), ('计划初见（可提前）', p['first_ch'] or '—'), ('样子', p['look']), ('声口', p['voice']),
             ('所欲', p['want']), ('所惧', p['fear']), ('所瞒', p['secret']), ('病根', p['flaw']), ('全书之弧', p['arc']), ('终局', p['fate'])]
        dl = ''.join('<dt>%s</dt><dd>%s</dd>' % (e(a), e(b)) for a, b in f if b not in ('', None))
        if rel: dl += '<dt>与诸人</dt><dd>%s</dd>' % '；'.join(e('%s：%s' % (r['b'] if r['a'] == p['name'] else r['a'], r['how'])) for r in rel)
        if mine and 大: dl += '<dt>知情之时序</dt><dd>%s</dd>' % '<br>'.join(e('第%s章：%s' % (k['ch'] or '?', k['learns'])) for k in mine)
        return '<div class="card" id="p-%s"><h3>%s</h3><dl>%s</dl></div>' % (e(p['name']), e(p['name']), dl)
    体 = ('<header class="band"><div class="in"><div class="seal">二稿 · 人物册</div><h1>《九鼎镇气》人物册</h1><p class="lede">要角七人与诸人之唯一档案：样子、声口、所欲所惧所瞒、全书之弧、知情之时序。自圣经自动生成。</p>%s</div></header>'
          '<main class="band"><div class="in"><h2>要角七人</h2><div class="cards">%s</div><h2 style="margin-top:40px">诸人</h2><div class="mini">%s</div></div></main>') % (
        导('人物册'), ''.join(卡(p, True) for p in B1.get('characters', [])), ''.join(卡(p, True) for p in B2.get('characters', [])))
    open(os.path.join(出, '九鼎镇气_人物册.html'), 'w', encoding='utf-8').write(页('九鼎镇气人物册', 体))
    # —— 动机图 ——
    谁序 = [p['name'] for p in 人 if any(m['who'] == p['name'] for m in 动)]
    格 = {(m['who'], m['vol']): m for m in 动}
    头 = '<tr><th>人</th>%s</tr>' % ''.join('<th>%s<br><small>%s</small></th>' % (e(卷名(v)), '第%d—%d章' % tuple(v['chapters'])) for v in 卷)
    行 = ''.join('<tr><td><a href="九鼎镇气_人物册.html#p-%s">%s</a></td>%s</tr>' % (e(w), e(w), ''.join(
        ('<td><b>欲</b> %s<br><b>为</b> %s<br><b>瞒</b> %s</td>' % (e(格[(w, i)]['want']), e(格[(w, i)]['does']), e(格[(w, i)]['hides']))) if (w, i) in 格 else '<td class="note">—</td>'
        for i in range(1, len(卷) + 1))) for w in 谁序)
    体 = ('<header class="band"><div class="in"><div class="seal">二稿 · 动机图</div><h1>《九鼎镇气》动机图</h1><p class="lede">人 × 卷：每人每卷所欲、所为、所瞒——凭什么这样做。自圣经自动生成。</p>%s</div></header>'
          '<main class="band"><div class="in"><div class="scroll"><table class="mx"><thead>%s</thead><tbody>%s</tbody></table></div></div></main>') % (导('动机图'), 头, 行)
    open(os.path.join(出, '九鼎镇气_动机图.html'), 'w', encoding='utf-8').write(页('九鼎镇气动机图', 体))
    return n写

def 自测():
    R = []
    数 = {'域': {'A': {'ding': [{'name': '雍鼎', 'place': '柏冢', 'vol': 1, 'ch_from': 1, 'ch_to': 30, 'duty': '定盘', 'sickness': '堵', 'creature': '无', 'cost': '白发', 'question': '你是谁', 'answer': '赵阙'}],
                      'rules': [{'name': '次序之律', 'statement': '管接不管站', 'first_shown_ch': 4, 'cost': '血'}], 'terms': [{'name': '鼎', 'def': '闸', 'first_ch': 4, 'payoff_ch': 21}]},
                'B1': {'characters': [{'name': '苏衍', 'aliases': '我', 'role': '主角', 'age': '23', 'first_ch': 1, 'look': '白发', 'voice': '短句', 'want': '活', 'fear': '死', 'secret': '无', 'flaw': '等不起', 'arc': '弧', 'fate': '终'}],
                       'relations': [{'a': '苏衍', 'b': '沈鸢', 'how': '同行'}], 'motives': [{'who': '苏衍', 'vol': 1, 'want': '弄明白', 'does': '下窖', 'hides': '线'}], 'knowledge': [{'who': '苏衍', 'ch': 1, 'learns': '古尸'}]},
                'B2': {'characters': [], 'relations': [], 'motives': [], 'knowledge': []},
                'C': {'calendar': [{'vol': 1, 'start': '正月十七', 'end': '二月初三', 'season': '冬', 'strands': '九→八', 'notes': ''}], 'prehistory': [{'when': '秦', 'event': '启阵', 'who': '赵阙', 'revealed_ch': 25}],
                      'places': [{'name': '老宅', 'vol': 1, 'ch_from': 1, 'ch_to': 3, 'look': '土院', 'events': '守灵'}], 'items': [{'name': '两半玉', 'look': '圆', 'use': '钥', 'rules': '一次', 'first_ch': 1, 'fate': '骊山'}]}}}
    纲 = {'volumes': [{'name': '第一卷 守灵（关中）', 'chapters': [1, 30], 'promise': '三问', 'payoff': '三答', 'new_mystery': '新谜'}]}
    t = tempfile.mkdtemp(); os.makedirs(os.path.join(t, '二稿'))
    open(os.path.join(t, '二稿', '第001章_地窖.md'), 'w').write('x')
    n = 生(数, 纲, 进度(t), t)
    总 = open(os.path.join(t, '九鼎镇气_总站.html'), encoding='utf-8').read()
    人 = open(os.path.join(t, '九鼎镇气_人物册.html'), encoding='utf-8').read()
    动 = open(os.path.join(t, '九鼎镇气_动机图.html'), encoding='utf-8').read()
    R.append(('进度认 二稿/第001章', n == 1 and '已写 1 / 288' in 总))
    R.append(('总图：卷之鼎、人、律、词、物、地俱入', all(x in 总 for x in ('雍鼎', '苏衍', '次序之律', '两半玉', '老宅', '守灵'))))
    R.append(('揭示之线有鼎 4→21', '4→21' in 总))
    R.append(('人物册有档与知情之时序', '等不起' in 人 and '第1章：古尸' in 人))
    R.append(('动机图有格', '弄明白' in 动 and '下窖' in 动))
    R.append(('三页互导', all('九鼎镇气_动机图.html' in x for x in (总, 人, 动))))
    R.append(('有暗色之令牌', 'prefers-color-scheme' in 总 or 'light-dark(' in 总))
    for nm, ok in R: print('  %s %s' % ('✓' if ok else '⛔', nm))
    print('总站·自测 %d/%d' % (sum(o for _, o in R), len(R))); return all(o for _, o in R)

if __name__ == '__main__':
    a = sys.argv[1:]
    if '--自测' in a: sys.exit(0 if 自测() else 1)
    源 = a[a.index('--源') + 1] if '--源' in a else 源默
    数 = json.load(open(源, encoding='utf-8')); 纲 = json.load(open(纲默, encoding='utf-8'))
    n = 生(数, 纲, 进度(ROOT), ROOT)
    print('✓ 九鼎镇气_总站.html、九鼎镇气_人物册.html、九鼎镇气_动机图.html（已写 %d/%d 章）' % (n, 总章数))
