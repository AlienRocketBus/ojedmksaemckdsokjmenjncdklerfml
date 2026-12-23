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
总章数 = 278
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


DOC_RE = re.compile(
    r'^(门交给你了。|平安。|不限。|专业排险区。|引导性试接。|正式接入。|苏衍。|黎东来。|他没有跑。|'
    r'07-照。|护住他，送他走。|别让他知道是谁叫你护的。|一个秦朝的死人，为什么不埋？|'
    r'我得活到答得上这一句。|左鬓有一绺白发。|补给。|前置工序：柏冢。|'
    r'补给按作业人员一名计，随行人员不计。|雍。定盘。|启阵。苏君自撤其位。主者困。|'
    r'白光，一绺。|读墙，一口气，不还。|越次，一齐咬。|正月十八·余九股。|'
    r'二〇〇[五六]年.+日。|（一）|（二）|（三）|（四）|（五）)$'
)

CSS = r''':root{color-scheme:light dark;--bg:#f3ece0;--paper:#fcf9f2;--panel:#ebe2d2;--ink:#27211b;--mute:#6c6052;--faint:#968979;--line:rgba(74,58,42,.15);--acc:#8f3622;--acc-bg:rgba(143,54,34,.11);--shadow:0 8px 28px rgba(42,32,22,.08);--fs:19px;--lh:1.95;--w:780px;--font-serif:"Songti SC","STSong","Source Han Serif SC","Noto Serif CJK SC","Noto Serif SC","SimSun",Georgia,serif;--font-sans:-apple-system,BlinkMacSystemFont,"PingFang SC","Hiragino Sans GB","Microsoft YaHei",system-ui,sans-serif;--font-body:var(--font-serif)}
:root[data-theme=white]{--bg:#f5f6f8;--paper:#ffffff;--panel:#eff1f4;--ink:#1f2328;--mute:#59636e;--faint:#8c959f;--line:rgba(31,35,40,.12);--acc:#9a3412;--acc-bg:rgba(154,52,18,.09);--shadow:0 6px 24px rgba(0,0,0,.06)}
:root[data-theme=green]{--bg:#e3eee0;--paper:#eef5ec;--panel:#d7e6d3;--ink:#212f22;--mute:#4c624e;--faint:#748c76;--line:rgba(33,47,34,.13);--acc:#2c6e49;--acc-bg:rgba(44,110,73,.11);--shadow:0 8px 26px rgba(24,42,26,.08)}
:root[data-theme=dark]{--bg:#121417;--paper:#1a1d22;--panel:#22262e;--ink:#cfd5df;--mute:#8f98a8;--faint:#646d7d;--line:rgba(207,213,223,.11);--acc:#d88469;--acc-bg:rgba(216,132,105,.15);--shadow:0 10px 34px rgba(0,0,0,.48)}
:root[data-font=sans]{--font-body:var(--font-sans)}
:root[data-font=serif]{--font-body:var(--font-serif)}
:root[data-width=narrow]{--w:640px}
:root[data-width=medium]{--w:780px}
:root[data-width=wide]{--w:960px}
*{box-sizing:border-box;min-width:0;-webkit-tap-highlight-color:transparent}
html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font-family:var(--font-body);-webkit-font-smoothing:antialiased;text-rendering:optimizeLegibility;overflow-x:clip;padding-bottom:calc(56px + env(safe-area-inset-bottom));transition:background-color .2s ease,color .2s ease}
a{color:inherit;text-decoration:none}
.js-only{display:none!important}
html.has-js .js-only{display:inline-flex!important}
html.has-js .nojs-only{display:none!important}
.progress-track{position:fixed;top:0;left:0;right:0;height:3px;z-index:120;pointer-events:none}
.progress-bar{height:100%;width:0%;background:var(--acc);transition:width .1s linear}
.topbar{position:sticky;top:0;z-index:90;background:var(--paper);border-bottom:1px solid var(--line);padding:env(safe-area-inset-top) 14px 0;font-family:var(--font-sans)}
.topbar-inner{max-width:1040px;margin:0 auto;height:50px;display:flex;align-items:center;justify-content:space-between;gap:8px}
.topbar-left,.topbar-right{display:flex;align-items:center;gap:8px;min-width:0}
.brand{font-weight:700;font-size:15px;letter-spacing:.04em;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.brand small{font-weight:400;color:var(--mute);margin-left:6px;font-size:12.5px}
.btn{appearance:none;border:1px solid var(--line);background:var(--bg);color:var(--ink);font-family:var(--font-sans);font-size:13px;line-height:1;min-height:36px;padding:0 12px;border-radius:9px;cursor:pointer;display:inline-flex;align-items:center;justify-content:center;gap:5px;white-space:nowrap}
.btn.active,.btn:active{background:var(--acc-bg);color:var(--acc);border-color:var(--acc)}
main{max-width:var(--w);margin:0 auto;padding:18px 16px 0}
.cover{background:var(--paper);border:1px solid var(--line);border-radius:16px;box-shadow:var(--shadow);padding:34px 24px 28px;text-align:center;margin-bottom:18px}
.cover-seal{display:inline-block;font-family:var(--font-sans);font-size:12px;letter-spacing:.2em;color:var(--acc);background:var(--acc-bg);padding:5px 14px;border-radius:999px;margin-bottom:12px}
.cover h1{margin:0 0 10px;font-size:clamp(34px,8vw,52px);letter-spacing:.18em;font-weight:900;line-height:1.18}
.cover-quote{margin:0 auto 18px;max-width:480px;font-size:15px;line-height:1.8;padding:12px 16px;background:var(--bg);border-radius:10px;border:1px solid var(--line)}
.cover-stats{font-family:var(--font-sans);font-size:12.5px;color:var(--mute);margin-bottom:18px;line-height:1.8}
.cover-actions{display:flex;flex-wrap:wrap;justify-content:center;gap:10px;font-family:var(--font-sans)}
.cta-primary{display:inline-flex;align-items:center;justify-content:center;min-height:44px;padding:0 22px;border-radius:11px;background:var(--acc);color:#fff;font-size:14.5px;font-weight:600}
.cta-secondary{display:inline-flex;align-items:center;justify-content:center;min-height:44px;padding:0 18px;border-radius:11px;border:1px solid var(--line);background:var(--bg);color:var(--ink);font-size:14px}
.toc-box{background:var(--paper);border:1px solid var(--line);border-radius:16px;box-shadow:var(--shadow);margin-bottom:22px;overflow:hidden;font-family:var(--font-sans)}
.toc-box summary{list-style:none;cursor:pointer;padding:15px 18px;font-weight:700;font-size:15px;display:flex;align-items:center;justify-content:space-between;background:var(--panel);user-select:none}
.toc-box summary::-webkit-details-marker{display:none}
.toc-box summary::after{content:"点击展开 / 收起";font-size:12px;font-weight:400;color:var(--mute)}
.toc-body{padding:14px 16px 18px}
.toc-body h3{margin:14px 0 8px;font-size:13px;color:var(--acc);letter-spacing:.05em;padding-left:8px;border-left:3px solid var(--acc)}
.toc-body h3:first-child{margin-top:2px}
.toc-body ol{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}
.toc-body li a{display:flex;align-items:center;padding:10px 12px;border-radius:10px;border:1px solid var(--line);background:var(--bg);min-height:44px;font-size:14.5px;font-weight:600}
.toc-body li a:hover,.toc-body li a:active{border-color:var(--acc);background:var(--acc-bg);color:var(--acc)}
.empty{color:var(--mute);font-size:14px;padding:16px;text-align:center}
article{background:var(--paper);border:1px solid var(--line);border-radius:16px;box-shadow:var(--shadow);padding:38px 42px 32px;margin-bottom:24px;scroll-margin-top:62px}
html.single-mode article{display:none}
html.single-mode article.is-current{display:block}
.ch-head{padding-bottom:16px;margin-bottom:22px;border-bottom:1px solid var(--line);text-align:center}
article h2{font-size:clamp(22px,5.2vw,30px);margin:0 0 .35em;letter-spacing:.06em;font-weight:800;line-height:1.32}
article .hd{color:var(--mute);font-size:.92em;margin:0 0 .45em;letter-spacing:.05em;font-family:var(--font-sans)}
article .ver{color:var(--faint);font-size:11.5px;margin:0;font-family:var(--font-sans);letter-spacing:.03em}
article .ver b{color:var(--acc)}
article p{margin:0 0 .94em;text-indent:2em;line-height:var(--lh);font-size:var(--fs);letter-spacing:.025em;text-align:justify;word-break:break-word}
article p.doc-line{text-indent:0;padding:10px 15px;margin:1.15em 0;background:var(--panel);border-left:3px solid var(--acc);border-radius:0 8px 8px 0;font-size:.94em;letter-spacing:.04em}
article p.appendix-note{text-indent:0;margin:2em 0 1em;padding-top:1.1em;border-top:1px dashed var(--line);color:var(--mute);font-size:.88em;font-family:var(--font-sans)}
article p.appendix-p{color:var(--mute)}
article hr{border:0;text-align:center;margin:1.9em 0}
article hr::before{content:"◇";color:var(--acc);font-size:13px;opacity:.7}
.pn{display:grid;grid-template-columns:1fr auto 1fr;gap:8px;margin-top:28px;padding-top:18px;border-top:1px solid var(--line);font-family:var(--font-sans);font-size:13.5px}
.pn a,.pn span.pn-end{display:flex;align-items:center;justify-content:center;min-height:44px;padding:8px 12px;border-radius:10px;border:1px solid var(--line);background:var(--bg);color:var(--ink);font-weight:600;text-align:center}
.pn a:hover,.pn a:active{border-color:var(--acc);background:var(--acc-bg);color:var(--acc)}
.pn a.pn-mid{font-weight:500;color:var(--mute)}
.pn span.pn-end{color:var(--faint);font-weight:400}
.backdrop{position:fixed;inset:0;background:rgba(0,0,0,.45);z-index:100;opacity:0;pointer-events:none;transition:opacity .2s ease}
.backdrop.open{opacity:1;pointer-events:auto}
nav.drawer{position:fixed;top:0;left:0;bottom:0;width:min(86vw,340px);background:var(--paper);border-right:1px solid var(--line);z-index:110;transform:translateX(-105%);transition:transform .22s ease;display:flex;flex-direction:column;font-family:var(--font-sans);padding-top:env(safe-area-inset-top);padding-bottom:env(safe-area-inset-bottom)}
nav.drawer.open{transform:translateX(0)}
.drawer-head{padding:14px 16px;border-bottom:1px solid var(--line);display:flex;align-items:center;justify-content:space-between}
.drawer-search{padding:10px 14px;border-bottom:1px solid var(--line)}
.drawer-search input{width:100%;height:38px;padding:0 12px;border-radius:9px;border:1px solid var(--line);background:var(--bg);color:var(--ink);font-size:14px;outline:none}
.drawer-scroll{flex:1;overflow-y:auto;-webkit-overflow-scrolling:touch;padding:12px 12px 24px}
.drawer-scroll h3{margin:12px 6px 6px;font-size:12px;color:var(--acc);letter-spacing:.05em}
.drawer-scroll ol{list-style:none;margin:0;padding:0}
.drawer-scroll li a{display:block;padding:10px 12px;border-radius:9px;font-size:14px;min-height:42px;line-height:1.4}
.drawer-scroll li a:hover,.drawer-scroll li a.on{background:var(--acc-bg);color:var(--acc);font-weight:700}
.sheet{position:fixed;left:50%;bottom:0;transform:translate(-50%,105%);width:min(100vw,460px);background:var(--paper);border:1px solid var(--line);border-bottom:0;border-radius:18px 18px 0 0;box-shadow:0 -10px 36px rgba(0,0,0,.22);z-index:115;padding:16px 18px calc(20px + env(safe-area-inset-bottom));font-family:var(--font-sans);transition:transform .22s ease}
.sheet.open{transform:translate(-50%,0)}
.sheet-head{display:flex;align-items:center;justify-content:space-between;margin-bottom:14px}
.sheet-row{display:flex;align-items:center;justify-content:space-between;gap:10px;margin-bottom:12px}
.sheet-row:last-child{margin-bottom:0}
.sheet-label{font-size:13.5px;color:var(--mute);white-space:nowrap}
.seg{display:flex;gap:6px;flex-wrap:wrap;justify-content:flex-end}
.swatch{min-width:56px;height:36px;border-radius:9px;border:1.5px solid var(--line);font-size:12.5px;font-weight:600;cursor:pointer;padding:0 10px}
.swatch.on{border-color:var(--acc);box-shadow:0 0 0 2px var(--acc-bg)}
.sw-paper{background:#f3ece0;color:#27211b}.sw-white{background:#ffffff;color:#1f2328}.sw-green{background:#e3eee0;color:#212f22}.sw-dark{background:#1a1d22;color:#cfd5df}
.fab-top{position:fixed;right:14px;bottom:calc(18px + env(safe-area-inset-bottom));width:42px;height:42px;border-radius:50%;border:1px solid var(--line);background:var(--paper);color:var(--ink);box-shadow:var(--shadow);display:inline-flex;align-items:center;justify-content:center;font-family:var(--font-sans);font-size:15px;z-index:80}
@media (max-width:720px){
 :root{--fs:18.5px}
 .brand small{display:none}
 main{padding:10px 0 0}
 .cover,.toc-box{margin:0 10px 12px;border-radius:14px}
 .toc-body ol{grid-template-columns:1fr}
 article{border-radius:0;border-left:0;border-right:0;box-shadow:none;padding:28px 18px 26px;margin-bottom:14px}
 .pn{grid-template-columns:1fr 1fr}
 .pn a.pn-mid{grid-column:1/-1;order:3;min-height:40px}
}
@media print{.topbar,nav.drawer,.sheet,.backdrop,.fab-top,.pn,.progress-track{display:none!important}body{background:#fff;color:#000;padding:0}article{display:block!important;border:0;box-shadow:none;page-break-after:always}}
'''

JS = r'''(function(){
var R=document.documentElement,S=null;R.classList.add('has-js');
try{S=window.localStorage}catch(e){}
function g(k,d){try{var v=S&&S.getItem(k);return v===null?d:v}catch(e){return d}}
function p(k,v){try{if(S)S.setItem(k,String(v))}catch(e){}}
var isMob=window.innerWidth<=720;
var th=g('jd_th','paper'),ft=g('jd_ft','serif'),lh=g('jd_lh','1.95'),md=g('jd_md','scroll'),wd=g('jd_wd','medium');
var fs=parseFloat(g('jd_fs',isMob?'18.5':'19'))||19;
var arts=[].slice.call(document.querySelectorAll('article[id^="c"]'));
var links={};[].slice.call(document.querySelectorAll('nav.drawer a[href^="#c"]')).forEach(function(a){links[a.getAttribute('href').slice(1)]=a});
var curId=g('jd_at',arts.length?arts[0].id:'');
var drawer=document.getElementById('drawer'),sheet=document.getElementById('sheet'),bd=document.getElementById('backdrop');
var pb=document.getElementById('progressBar'),bm=document.getElementById('btnMode'),fv=document.getElementById('fsVal');
function setTh(v){th=v;if(v==='paper')R.removeAttribute('data-theme');else R.setAttribute('data-theme',v);p('jd_th',v);[].slice.call(document.querySelectorAll('[data-th]')).forEach(function(b){b.classList.toggle('on',b.getAttribute('data-th')===v)})}
function setFt(v){ft=v;R.setAttribute('data-font',v);p('jd_ft',v);[].slice.call(document.querySelectorAll('[data-ft]')).forEach(function(b){b.classList.toggle('active',b.getAttribute('data-ft')===v)})}
function setFs(v){fs=Math.max(15,Math.min(28,Math.round(v*2)/2));R.style.setProperty('--fs',fs+'px');if(fv)fv.textContent=fs+'px';p('jd_fs',fs)}
function setLh(v){lh=v;R.style.setProperty('--lh',v);p('jd_lh',v);[].slice.call(document.querySelectorAll('[data-lh]')).forEach(function(b){b.classList.toggle('active',b.getAttribute('data-lh')===v)})}
function setWd(v){wd=v;R.setAttribute('data-width',v);p('jd_wd',v);[].slice.call(document.querySelectorAll('[data-wd]')).forEach(function(b){b.classList.toggle('active',b.getAttribute('data-wd')===v)})}
function mark(id){curId=id;p('jd_at',id);for(var k in links)links[k].classList.toggle('on',k===id)}
function show(id,sc){if(!arts.length)return;var el=document.getElementById(id)||arts[0];arts.forEach(function(a){a.classList.toggle('is-current',a===el)});mark(el.id);if(sc)el.scrollIntoView({behavior:'auto',block:'start'});updProg()}
function setMd(v){md=v;R.classList.toggle('single-mode',v==='single');if(bm)bm.textContent=v==='single'?'单章':'连读';[].slice.call(document.querySelectorAll('[data-md]')).forEach(function(b){b.classList.toggle('active',b.getAttribute('data-md')===v)});p('jd_md',v);show(curId,false)}
function closeAll(){if(drawer)drawer.classList.remove('open');if(sheet)sheet.classList.remove('open');if(bd)bd.classList.remove('open')}
var b1=document.getElementById('btnDrawer'),b2=document.getElementById('btnSheet'),b3=document.getElementById('btnCloseDrawer'),b4=document.getElementById('btnCloseSheet');
if(b1)b1.onclick=function(){closeAll();drawer.classList.add('open');bd.classList.add('open')};
if(b2)b2.onclick=function(){closeAll();sheet.classList.add('open');bd.classList.add('open')};
if(b3)b3.onclick=closeAll;if(b4)b4.onclick=closeAll;if(bd)bd.onclick=closeAll;
if(bm)bm.onclick=function(){setMd(md==='single'?'scroll':'single')};
[].slice.call(document.querySelectorAll('[data-th]')).forEach(function(b){b.onclick=function(){setTh(b.getAttribute('data-th'))}});
[].slice.call(document.querySelectorAll('[data-ft]')).forEach(function(b){b.onclick=function(){setFt(b.getAttribute('data-ft'))}});
[].slice.call(document.querySelectorAll('[data-lh]')).forEach(function(b){b.onclick=function(){setLh(b.getAttribute('data-lh'))}});
[].slice.call(document.querySelectorAll('[data-wd]')).forEach(function(b){b.onclick=function(){setWd(b.getAttribute('data-wd'))}});
[].slice.call(document.querySelectorAll('[data-md]')).forEach(function(b){b.onclick=function(){setMd(b.getAttribute('data-md'))}});
var fm=document.getElementById('fm'),fp=document.getElementById('fp');
if(fm)fm.onclick=function(){setFs(fs-1)};if(fp)fp.onclick=function(){setFs(fs+1)};
document.addEventListener('click',function(e){var a=e.target.closest('a[href^="#c"]');if(!a)return;var id=a.getAttribute('href').slice(1);if(!document.getElementById(id))return;closeAll();if(md==='single'){e.preventDefault();show(id,true)}else{mark(id)}});
var si=document.getElementById('tocSearch');
if(si)si.addEventListener('input',function(){var q=si.value.trim().toLowerCase();for(var k in links){var a=links[k];a.parentElement.style.display=(!q||a.textContent.toLowerCase().indexOf(q)!==-1)?'':'none'}});
function updProg(){if(!pb)return;var h=document.documentElement.scrollHeight-window.innerHeight;var pct=h>0?Math.min(100,Math.max(0,(window.scrollY/h)*100)):0;pb.style.width=pct.toFixed(1)+'%'}
window.addEventListener('scroll',updProg,{passive:true});
if('IntersectionObserver' in window&&arts.length){var io=new IntersectionObserver(function(es){if(md==='single')return;es.forEach(function(e){if(e.isIntersecting)mark(e.target.id)})},{rootMargin:'-15% 0px -70% 0px'});arts.forEach(function(a){io.observe(a)})}
var go=document.getElementById('goon');
if(go&&curId&&arts.length>1&&curId!==arts[0].id&&document.getElementById(curId)){go.setAttribute('href','#'+curId);go.style.display='inline-flex'}
var itoc=document.getElementById('toc');if(itoc&&isMob&&arts.length)itoc.removeAttribute('open');
setTh(th);setFt(ft);setFs(fs);setLh(lh);setWd(wd);setMd(md);updProg();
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
    目串 = '\n'.join(目)

    体 = []
    总字 = 0
    for i, (n, 题, 头, 段, 封) in enumerate(书):
        前 = '<a href="#c%03d">← %s</a>' % (书[i - 1][0], html.escape(书[i - 1][1])) if i else '<a href="#top">↑ 卷首</a>'
        中 = '<a class="pn-mid" href="#toc">目录 · 第 %d / %d 章</a>' % (i + 1, len(书))
        后 = '<a href="#c%03d">%s →</a>' % (书[i + 1][0], html.escape(书[i + 1][1])) if i + 1 < len(书) else '<span class="pn-end">（下一章写好后自动收入）</span>'
        章字 = sum(len(s) for t, s in 段 if t == 'p')
        总字 += 章字
        块 = ['<article id="c%03d">' % n, '<div class="ch-head">', '<h2>%s</h2>' % html.escape(题)]
        if 头:
            块.append('<div class="hd">%s</div>' % html.escape(头))
        v = 版之(n)
        块.append('<div class="ver">最新稿%s%s · 约 %d 字</div>' % (
            '·第%d版·改于%s·指纹 %s' % v if v else '',
            '' if 封 is not None else '　<b>待你审定</b>',
            章字,
        ))
        块.append('</div>')
        附页中 = False
        for t, s in 段:
            if t == 'hr':
                块.append('<hr>')
            elif s.startswith('（附页：'):
                附页中 = True
                块.append('<p class="appendix-note">%s</p>' % 行内(s))
            elif 附页中:
                块.append('<p class="appendix-p">%s</p>' % 行内(s))
            elif DOC_RE.match(s):
                块.append('<p class="doc-line">%s</p>' % 行内(s))
            else:
                块.append('<p>%s</p>' % 行内(s))
        块.append('<div class="pn">%s%s%s</div></article>' % (前, 中, 后))
        体.append('\n'.join(块))

    待 = sum(1 for x in 书 if x[4] is None)
    字述 = '约 %.2f 万字' % (总字 / 10000.0) if 总字 >= 10000 else '%d 字' % 总字
    状 = '已收 %d 章（%s）· 全书 %d 章' % (len(书), 字述, 总章数) + (' · 其中待你审定 %d 章' % 待 if 待 else ' · 俱已审定')
    首章锚 = '#c%03d' % 书[0][0] if 书 else '#toc'

    页 = (
        '<!doctype html>\n'
        '<html lang="zh-CN" data-font="serif" data-width="medium"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'
        '<meta name="format-detection" content="telephone=no">'
        '<title>九鼎镇气 · 手机阅读版</title>'
        '<meta name="description" content="《九鼎镇气》正版全文（纯固态单文件，手机离线即读）">'
        '<style>__CSS__</style></head>\n'
        '<body id="top">'
        '<div class="progress-track"><div class="progress-bar" id="progressBar"></div></div>'
        '<header class="topbar"><div class="topbar-inner">'
        '<div class="topbar-left">'
        '<a class="btn nojs-only" href="#toc">☰ 目录</a>'
        '<button class="btn js-only" id="btnDrawer" type="button">☰ 目录</button>'
        '<a class="brand" href="#top">《九鼎镇气》<small>纯固态离线阅读版</small></a>'
        '</div>'
        '<div class="topbar-right">'
        '<a class="btn nojs-only" href="#top">↑ 顶部</a>'
        '<button class="btn js-only" id="btnMode" type="button">连读</button>'
        '<button class="btn js-only" id="btnSheet" type="button">Aa 排版</button>'
        '</div></div></header>\n'
        '<main>'
        '<section class="cover">'
        '<div class="cover-seal">正版全文 · 手机友好纯固态版</div>'
        '<h1>九鼎镇气</h1>'
        '<p class="cover-quote">秦始皇找了一辈子不死药。他找着了。他没用上。</p>'
        '<div class="cover-stats">__STAT__</div>'
        '<div class="cover-actions">'
        '<a class="cta-primary" href="__FIRST__">开始阅读 →</a>'
        '<a class="cta-secondary js-only" id="goon" href="__FIRST__" style="display:none">继续上次阅读 →</a>'
        '<a class="cta-secondary" href="#toc">全书目录</a>'
        '</div></section>\n'
        '<details class="toc-box" id="toc" open><summary>目录（点击章节直达）</summary><div class="toc-body">__TOC__</div></details>\n'
        '__BODY__\n'
        '</main>\n'
        '<a class="fab-top" href="#top" aria-label="回到顶部">↑</a>'
        '<div class="backdrop" id="backdrop"></div>'
        '<nav class="drawer" id="drawer" aria-label="目录">'
        '<div class="drawer-head"><strong>《九鼎镇气》目录</strong><button class="btn" id="btnCloseDrawer" type="button">关闭</button></div>'
        '<div class="drawer-search"><input id="tocSearch" type="search" placeholder="搜章名…" autocomplete="off"></div>'
        '<div class="drawer-scroll">__TOC__</div></nav>\n'
        '<section class="sheet" id="sheet" aria-label="阅读排版设置">'
        '<div class="sheet-head"><strong>阅读排版设置</strong><button class="btn" id="btnCloseSheet" type="button">完成</button></div>'
        '<div class="sheet-row"><span class="sheet-label">背景主题</span><div class="seg">'
        '<button class="swatch sw-paper" type="button" data-th="paper">纸墨</button>'
        '<button class="swatch sw-white" type="button" data-th="white">素白</button>'
        '<button class="swatch sw-green" type="button" data-th="green">豆沙</button>'
        '<button class="swatch sw-dark" type="button" data-th="dark">暗黑</button></div></div>'
        '<div class="sheet-row"><span class="sheet-label">字号大小</span><div class="seg">'
        '<button class="btn" id="fm" type="button">A−</button>'
        '<span class="btn" id="fsVal" style="pointer-events:none;min-width:54px">19px</span>'
        '<button class="btn" id="fp" type="button">A＋</button></div></div>'
        '<div class="sheet-row"><span class="sheet-label">行距松紧</span><div class="seg">'
        '<button class="btn" type="button" data-lh="1.75">紧凑</button>'
        '<button class="btn" type="button" data-lh="1.95">舒朗</button>'
        '<button class="btn" type="button" data-lh="2.18">宽松</button></div></div>'
        '<div class="sheet-row"><span class="sheet-label">字体风格</span><div class="seg">'
        '<button class="btn" type="button" data-ft="serif">宋体</button>'
        '<button class="btn" type="button" data-ft="sans">黑体</button></div></div>'
        '<div class="sheet-row"><span class="sheet-label">版心宽窄</span><div class="seg">'
        '<button class="btn" type="button" data-wd="narrow">窄</button>'
        '<button class="btn" type="button" data-wd="medium">中</button>'
        '<button class="btn" type="button" data-wd="wide">宽</button></div></div>'
        '<div class="sheet-row"><span class="sheet-label">阅读方式</span><div class="seg">'
        '<button class="btn" type="button" data-md="scroll">连读</button>'
        '<button class="btn" type="button" data-md="single">单章</button></div></div>'
        '</section>\n'
        '<script>__JS__</script></body></html>\n'
    ).replace('__CSS__', CSS).replace('__STAT__', 状).replace('__FIRST__', 首章锚).replace('__TOC__', 目串).replace('__BODY__', '\n'.join(体)).replace('__JS__', JS)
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
