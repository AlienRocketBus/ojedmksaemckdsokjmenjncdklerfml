#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""全测——一条命令跑完全部回归，一个结论定去留。

【批115·立】病灶：此前验证须分四次调用（检察官 --selftest／--doctor／全书检、跑轮 --自测），
  四段输出各看各的，遂有「改一处而不知碰坏他处」之隙；本会话已两度自证——
  ZM_REOPEN 所写空 soft 记录令存版必崩、同名夹具后者覆盖前者令二测名义在跑而实测旧局，
  皆是「改bug时造bug」而当时四段输出俱绿。
  故立全测：一条命令、一个退出码；并由 pre-push 钩子强制，不过不许推。

用法：
    python3 工具/全测.py            # 全跑
    python3 工具/全测.py --快        # 略过全书检（仅自检层，供频繁调用）
    python3 工具/全测.py --只 名,名 [--出 档]                 # 只跑所列之格
    python3 工具/全测.py --片数 [--秒表 档]                   # 1027 坑54：GitHub 分片之闸择片数（三或四）
    python3 工具/全测.py --片 k/N --出 档 [--秒表 档]          # 其一片（LPT·诸片之并恰为全表）
    python3 工具/全测.py --并果 目 --候 sha [--账 档 --账出 档 --判 档 --秒表 档 --秒出 档]   # 诸片之果并判（推闸同策）
"""
import time
import os as _o, sys as _s
_s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__)))
try:
    import _账  # 自记
except Exception:
    pass
import os
import re
import sys
import ast
import glob
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# 〔1120 坑64〕pre-push 钩中 git 传 GIT_DIR 诸变於子进程——负测之临时仓（git init、-C t commit、config）承之则写真仓：
#   1120 章界之直推，真仓之 core.bare 被置 true、user 被置 t@t、所推之树被提交「x」三笔。库只由 ROOT 定（cwd），起即去之。
try:
    from 推报 import _定库之变 as _钩境
except Exception:
    _钩境 = ('GIT_DIR', 'GIT_WORK_TREE', 'GIT_INDEX_FILE', 'GIT_COMMON_DIR', 'GIT_OBJECT_DIRECTORY', 'GIT_ALTERNATE_OBJECT_DIRECTORIES')
for _k in tuple(_钩境) + ('GIT_PREFIX',):
    os.environ.pop(_k, None)
ENV = dict(os.environ, ZM_STREAM=os.environ.get('ZM_STREAM', 'streamA-cli'))



def _测数(out, 兜底):
    """★2026-09-03·295第4轮立：从负测自印之首行里取它自己那个「M/N 全通」。
    ★★其立之由：三处 wrapper 把「3/3」「9/9」写死在码里，而 `负测_冷轮同判` 已扩至 7/7；
    全测遂逐日印「3/3 全通」——**器没印的数，令§一②不许说**，而这一处正是全测自己在说。
    ★★★故此後一律回印其自印之数；取不着方退回兜底，且兜底须带「★未取着」以示其疑。"""
    ls = [x for x in (out or '').split('\n') if x.strip()]
    for line in ([ls[0]] if ls else []) + (ls[-1:] if ls else []) + ls:
        m = re.search(r'(\d+/\d+)\s*全通', line)
        if m:
            return m.group(1)
    return '★未取着·' + 兜底

def run(desc, args, timeout=900, 带码=False):
    """跑一件器，返其印；**器崩即返 None**。

    ★2026-09-05·机制总审·八路之陪跑闸审所逮（其红在哪一行）：旧式把 stdout＋stderr 原样返回，
      而 chk_big_questions／chk_person_ledger／chk_two_ledger／chk_grand_audit／chk_huixiu／chk_duiwei（後二 1027 随回修、对位汰）／
      chk_object_roll_all 七项皆只在印里找「⛔」或某个数——**器一崩（traceback／超时），印里既无⛔亦无数，七项齐绿**。
      ★★实测：以一段 traceback 灌此七项，旧式下 7/7 返 True。
      ★★★而这七项里有二项是全书唯二守「读者挂着的旧问」与「不出场之人」者——**它们崩了，81 项里照旧一个 ✓。**
    ★★★★故改二样：①stderr 里见 Traceback 即返 None（凡 hook 皆以 `out is None` 为「运行失败」）；
      ②超时先送 SIGINT 再 kill——**旧式 SIGKILL 令子进程之 finally 不跑，负测在真仓库上改的档就留在盘上**
      （同审之第11条·复现：timeout 杀後档留 MUTATED）。
    ★★★★★而其限（§一⑤）：本函只认「崩」；一件器不崩而印错，仍须各 hook 自验其项名。"""
    import signal
    try:
        p = subprocess.Popen([sys.executable] + args, cwd=ROOT, env=ENV,
                             stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        try:
            out, err = p.communicate(timeout=timeout)
        except subprocess.TimeoutExpired:
            try:
                p.send_signal(signal.SIGINT)
                out, err = p.communicate(timeout=15)
            except subprocess.TimeoutExpired:
                p.kill()
                p.communicate()
            return None
        if 'Traceback (most recent call last)' in (err or ''):
            return None
        return ((out or '') + (err or ''), p.returncode) if 带码 else (out or '') + (err or '')   # 带码：X43⑥ 自测之项须看 rc
    except Exception:
        return None


def _留字快照():
    """★负测留字之查（2026-09-05·机制总审·八路之陪跑闸审第11条）：
    十余份负测在真仓库上改档再复原（FS认账改 canon 之 due、两册对限改到期账、器物点名删 _器物.md……），
    ★而一份负测若中途崩了或被超时杀了，复原那一步不跑，改动就留在盘上——**下一坐拿它当真账。**
    ★★故全测起手先给 设定／版本／正文 每一档记一个 sha256，跑毕再记一回，二者之差即「留字」。
    ★★★实测（2026-09-05）：正常一跑 83 项，内容有变之档 0——故此查常态为零，一响即真。"""
    import hashlib
    snap = {}
    for top in ('设定', '版本', '正文'):
        for dp, dn, fn in os.walk(os.path.join(ROOT, top)):
            if '__pycache__' in dp:
                continue
            for x in fn:
                p = os.path.join(dp, x)
                # ★0924：自进化环之脉（每时由自走／环自写·非负测所改）不入留字之照——
                #   ⛔只免这三档之名，别档一字之变照旧红（推闸 0924 晚被这两档之「留字」拦过一回）
                if os.path.relpath(p, ROOT) in ('设定/自进化环.log', '设定/自进化环_挂账.json', '设定/_自进化环_推.out'):
                    continue
                try:
                    snap[os.path.relpath(p, ROOT)] = hashlib.sha256(open(p, 'rb').read()).hexdigest()
                except Exception:
                    pass
    return snap


def _有席在跑():
    """★0910·作者令「机制不许有 bug」而本查当日被逮出一处真病：
    **它分不出「一份负测偷改了仓库」与「另一席正大光明在写第 310 章」这两件事。**
    ★★而这两件事的差别，在盘上是看得见的：心跳锁在／并发指纹在／末章尚无席记——
    三样中有一样，就是**带席而跑**。
    ★★★**本函不压红，只把话说清楚**：带席而跑时，留字之报转黄并写明是哪几档、为什么；
    　　仓里安静时（无席），它照旧判红——**它要防的那一样，正是在安静时发生的。**
    """
    import glob as _g
    凭 = []
    # ⛔**2026-09-13 同 ㊟ 之法再治一盏**：**旧式只问「`_心跳.json` 这个档在不在」**
    #   ——**而撤锁不删档，它只把「章」写成空**；**故自立心跳之日起，这一凭就一直亮着。**
    #   ★**今问心跳之实，不问档之在**：**章为空＝已撤锁**｜**逾四十五分钟＝其坐已死**
    #   （**限之数不在此处写死，自 `工具/心跳.py` 之 `限 = ` 一行现取**——**本册 ㊖：
    #   判据里不许出现任何「今天才成立」的东西，一个抄来的数也是**）。
    _hb = os.path.join(ROOT, '_心跳.json')
    if os.path.exists(_hb):
        try:
            import json as _j
            import re as _re2
            import time as _t
            _d = _j.load(open(_hb, encoding='utf-8'))
            _s = open(os.path.join(ROOT, '工具', '心跳.py'), encoding='utf-8').read()
            _m = _re2.search(r'^限\s*=\s*(\d+)\s*\*\s*60', _s, _re2.M)
            _lim = int(_m.group(1)) * 60 if _m else 45 * 60
            _age = int(_t.time()) - int(_d.get('时', 0))
            if _d.get('章') is not None and _age <= _lim:
                凭.append('心跳锁在（%d 分钟前报到）' % (_age // 60))
        except Exception:
            凭.append('心跳读不出（作有席论）')
    # ⛔**2026-09-13 去掉「并发指纹在」这一凭**（体检账 ㊟）：
    #   **那一套设施本仓早已自书「建于未经证实之前提，留而不用」**
    #   （`跑轮.py:306`／`十轮精进.py:301` 逐字）——**留而不用，即没有人去清它**；
    #   ★**0913 盘上三份指纹，两份係 08-27 与 09-09 之陈迹**：
    #   **於是「带席而跑」这一句，自那两天起就一直是亮的。**
    #   ⛔**一个永远亮着的灯，不报任何事**：**它只是把「这一回不算数」这句话，
    #   常年挂在每一次全测的头上**（与本册 ㊛ 同骨之反面：**那一道从来没报过，这一道从来没灭过**）。
    #   ★★**故其凭只留两样**：**心跳锁**（**权威·有四十五分钟之限，且有 `--收` 明口**）
    #   与**末章尚无席记**（**自磁盘现算，不留残迹**）。
    #   ★★★**并同日把那几份陈指纹清掉**：**留而不用者，不许再当凭据。**
    try:
        # ★**末章须自正文取，不许自版本目录取**：版本底下有 第999章 这样的试样目录，
        #   拿它当末章，会让本函永远说「有席在跑」——**那就等於把这道闸悄悄关掉了。**
        末 = len([x for x in os.listdir(os.path.join(ROOT, '正文')) if x.endswith('.md')])
        # ★若正文少了一档，末会偏小 → 去查一个早已封版之章 → 查不到凭 → 本函说「无席」→
        #   留字照旧判红。**这个方向是安全的**：宁可严，不可把闸悄悄关掉。
        if 末:
            if not os.path.exists(os.path.join(ROOT, '版本', '第%d章' % 末, '_席记.json')):
                凭.append('第%d章尚无 _席记.json（席未走完）' % 末)
    except Exception:
        pass
    return 凭


def _留字之差(before):
    after = _留字快照()
    changed = sorted(p for p in after if p in before and after[p] != before[p])
    added = sorted(p for p in after if p not in before)
    gone = sorted(p for p in before if p not in after)
    return changed, added, gone


def _器印之头(out, 头, 名):
    """★2026-09-05·机制总审（八路·陪跑闸审第1、2条之「印错之路」）：run() 只认「崩」；一件器不崩而印错（改了标签／半路 sys.exit／读错档）
    则七项 hook 只索「⛔」或某数，取不着即绿。★★故各 hook 先索器自印之头（其律§一⑤：绿只及於器自印之项名）——头不在，即「器未出声」，红。
    返回 None 表示头在；否则返回 (False, 说明)。"""
    if out is None:
        return False, '运行失败'
    if 头 not in (out or ''):
        return False, '器未出声（无其自印之头「%s」）——%s' % (头, (out or '').strip().split('\n')[-1][:60] or '空印')
    return None


大问判行之式 = '「第N章判〔其样〕：还（第M章拍K）」｜「…：展期：<由≥4字>（新限第M章）」｜「…：判废：<由≥4字>」（N≥其限）'   # 〔1119·gates17·复核〕


def chk_push_gate():
    """推闸负测（2026-08-28立·见 工具/负测_推闸.py）：X55 分等——读者可见之红恒拦、只器之红放行而入账。
    ⛔1027 汰跑轮档／封版档之放行口（旧推闸）：旧式回灌（97286329 之全测）认账即放 FS沉默闸，新式恒拦——故非陪跑。"""
    out = run('负测·推闸', ['工具/负测_推闸.py'])
    if out is None:
        return False, '运行失败'
    import re as _r
    m = _r.search(r'负测 (\d+) 项，过 (\d+)，坏 (\d+)', out)
    if not m:
        return False, '未见其数'
    tot, ok, bad = (int(x) for x in m.groups())
    if bad or ok != tot:
        _b = [ln.strip() for ln in out.splitlines() if '⛔' in ln]
        return False, '；'.join(_b[:3]) or '%d/%d' % (ok, tot)
    return True, '%d/%d 全通' % (ok, tot)


def _简测(名, 脚本):
    """★共用之壳：跑一份「N/N 全通」式负测，取其末行之数。"""
    out = run(名, [脚本])
    if out is None:
        return False, '运行失败'
    import re as _r
    m = None
    for _m in _r.finditer(r'(\d+)/(\d+)\s*(全通|⛔未过)', out):
        m = _m
    if not m:
        return False, '未见其数'
    ok, tot = int(m.group(1)), int(m.group(2))
    if ok != tot:
        _b = [ln.strip() for ln in out.splitlines() if ln.strip().startswith('⛔')]
        return False, '%d/%d｜%s' % (ok, tot, '；'.join(_b[:3]))
    return True, '%d/%d 全通' % (ok, tot)


def chk_dangzhong():
    """★档肿哨（2026-09-16 立）：**一个档肿到推不上去，是在它推之前就该看见的事。**
    ⛔**其所由来·0916 之实**：335 案席接手之时 `版本/第335章/_轮记.md` 係
      **113,178,856 字节／424,670 行，而其唯一非空行只 1,385 行**——同一段被追加四十余万行；
      **其果係前二席之 `存底.py --存` 两跑皆被远端拒收**（`remote: error: See https://gh.io/lfs`），
      ⛔**而那两席都当它是网路的事**——**「推不上去」与「档肿了」之间隔着一个人去看一眼 `du`。**
    ★**本器不治那个追加之器**（其处仍在，已交工具席），**只保证下一回再肿是在存底之前看见。**
    ⛔**其判只两条且两条都只看得见的实数**：①字节逾硬界（推不上去之界，非美观之界）；
      ②md 之档非空行摞到唯一非空行四倍以上而行数已过千（追加之器空转之形）。
    ⛔**并及不许学 `chk_wuzha` 之假红**：**不判 `\'⛔\' in out`**——**器自己的栏目之标里就带着那个字。**"""
    out = run('档肿哨·自测', ['工具/档肿哨.py', '--自测'])
    if out is None:
        return False, '运行失败'
    import re as _r
    m = _r.search(r'自测 (\d+)/(\d+)', out)
    if not m or m.group(1) != m.group(2):
        return False, '自测未满格：%s' % (m.group(0) if m else '未见其数')
    out2 = run('档肿哨', ['工具/档肿哨.py'])
    if out2 is None:
        return False, '正路运行失败'
    好, 末 = 判末行(out2, '档肿哨')
    if not 好:
        return False, 末
    return True, ('%s·无肿到推不上去之档' % m.group(0))


def 判末行(out, 项名):
    """★2026-09-16 立：**问那一件器的判语行，不问它印里有没有那一个字。**

    ⛔**其所由来·`chk_wuzha` 之假红**：其判旧作 `if '⛔' in out2`，
    **而 `无闸之卡.py` 自己的栏目之标里就带着那一个字**
    （`ERROR 卡 176 张：有正则 156｜无正则而有验码 1｜⛔无正则亦无验码 19`）——
    **於是它每一回都红，而其末行印的是 `✓ 无闸之卡：无闸者 19 张，账上逐张有名且其数相符`（rc=0）。**
    ★★**更坏的一层**：旧式红了之後去捡「以⛔起头之行」，**一行也捡不着**（那个字在行中不在行首），
    **遂回一句 `账与今数不符`——一句它根本没有验过的话。**⛔**假红比假绿更难查，因为它看着像在干活。**

    ★**本函之判只一条**：**取其末一个非空行，须以 `✓<项名>` 起头。**
    ⛔**不许再拿「印里有没有某个字」去判一件器的成败**——**那个字可能是它栏目的一部分。**
    """
    行 = [l.rstrip() for l in (out or '').splitlines() if l.strip()]
    if not 行:
        return False, '无印'
    末 = 行[-1].strip()
    if 末.startswith('✓' + 项名) or 末.startswith('✓ ' + 项名):
        return True, 末
    return False, 末[:90]


def chk_kengzhang():
    """坑账（1009 立·作者令「每一次都把坑修掉，让虫洞方法成为最好的方法」）：每坑有根有治；已守者守之档与格在；未守者有计带限；三入口档同步；法典不漏坑。见 工具/方法坑账.py。"""
    import subprocess as _sp
    a = _sp.run([sys.executable, '工具/方法坑账.py', '--自测'], cwd=ROOT, capture_output=True, text=True)
    b = _sp.run([sys.executable, '工具/方法坑账.py', '--验'], cwd=ROOT, capture_output=True, text=True)
    return a.returncode == 0 and b.returncode == 0, (a.stdout.strip() + '｜' + b.stdout.strip())[-200:]


def chk_xianxie():
    """〔1203·坑78〕限写之规复立：新书之档（唯一书脑 九鼎镇气/书脑.md 与 九鼎镇气/ 之设计与令）中见禁词表、上页之禁、禁写之口吻即红——读者可见之闸·红即拦推（作者 1203 令「以後这种东西永远不再弄」）。见 工具/方法坑账.py 限写之扫。"""
    import importlib.util as _u
    sp = _u.spec_from_file_location('_坑账', os.path.join(ROOT, '工具', '方法坑账.py'))
    m = _u.module_from_spec(sp); sp.loader.exec_module(m)
    z = m.限写之扫(ROOT)
    return not z, ('0 处' if not z else '；'.join('%s:%d「%s」' % (a, b, c) for a, b, c, _ in z[:5]))


_XZ_SIM = r"""
const fs=require('fs');const src=fs.readFileSync(process.argv[1],'utf8').replace(/^export const meta/m,'const meta');const SHA='a'.repeat(64);
function mk(c){const L=[];const agent=async(p,o={})=>{L.push(o.label||'');if(c.fail&&c.fail(o.label))return null;const s=o.schema;if(!s)return'ok';const q=s.properties;
if(q.issues)return{issues:c.issues?c.issues(o.label):[]};if(q.read)return{read:['x'],fixed:0,notes:''};if(q.rejected)return{fixed:1,rejected:[],dropped_jing:[]};
if(q.rank){const E=q.rank.items.enum;return{per:E.map(v=>({ver:v,first_hesitate:'无',drop_at:'无',best:'',worst:'',want_next:true})),rank:[...E],why:''}}
if(q.pick)return{pick:c.pick?c.pick(o.label):'X',why:'',logic_flaw:'无'};if(q.hesitated)return{hesitated:false,hesitate_where:'无',would_drop:false,best:'',worst:'',want_next:true,score10:8,one_hand:true,one_hand_note:''};
if(q.changed)return{changed:[],notes:''};if(q.items){if(/前验|定稿之印/.test(o.label))return{items:[],notes:SHA};if(/查候稿/.test(o.label))return{items:c.live||['甲','乙','丙'],notes:''};return{items:[],notes:''}}return{}};
return{agent,parallel:async t=>Promise.all(t.map(f=>f().catch(()=>null))),L}}
async function run(a,c={}){const m=mk(c);const f=new Function('args','log','phase','agent','parallel','budget','return (async()=>{'+src+'})()');try{const r=await f(a,()=>{},()=>{},m.agent,m.parallel,{});return{ok:true,r,L:m.L}}catch(e){return{ok:false,e:e.message,L:m.L}}}
(async()=>{const bad=[];const T=[[1,'守灵'],[2,'独眼'],[3,'出殡']];const P=(a,b)=>Array.from({length:b-a+1},(_,i)=>[a+i,'t'+(a+i)]);
let x=await run({run:'t',chs:T});if(!x.ok)bad.push('净跑败:'+x.e);else{const k=x.r.report.map(r=>r.status||Object.keys(r)[0]).join(',');if(k!=='过,过,过,opening')bad.push('净跑之果:'+k);
for(const n of [1,2,3]){const c=x.L.filter(l=>new RegExp('^第'+n+'章·读\\d').test(l)).length;if(c<10)bad.push('第'+n+'章读者'+c);for(const w of ['甲','乙','丙'])if(!x.L.includes('第'+n+'章·写'+w))bad.push('缺写'+w);
for(const s of ['写前之图','熟读之验1','采菁','主笔','菁之核','更新书脑','录之验','过法录'])if(!x.L.includes('第'+n+'章·'+s))bad.push('第'+n+'章缺'+s)}}
x=await run({run:'t',chs:[[1,'守灵']]},{fail:l=>/写前之图/.test(l)});if(x.ok)bad.push('图败而过');
x=await run({run:'t',chs:[[1,'守灵']]},{fail:l=>/·主笔(·重派)?$/.test(l)});if(x.ok)bad.push('主笔败而过');
x=await run({run:'t',chs:[[1,'守灵']]},{fail:l=>/核0·文风统一/.test(l)});if(x.ok)bad.push('镜败而过');
x=await run({run:'t',chs:[[1,'守灵']]},{issues:l=>/核\d·逻辑/.test(l)?[{where:'x',problem:'p',severity:'致命',fix:'f'}]:[]});if(x.ok)bad.push('致命而过');
x=await run({run:'t',chs:[[1,'守灵']]},{pick:()=>'Y'});if(!x.ok||!x.L.some(l=>/原胜修本/.test(l)))bad.push('闸不拦');
x=await run({run:'t',chs:[[1,'守灵']]},{live:['甲']});if(x.ok)bad.push('一版而过');
x=await run({run:'t',chs:[[1,'守灵']]},{issues:l=>/^第1章·核\d·逻辑/.test(l)?[{where:'x',problem:'p',severity:'重',fix:'f'}]:[]});
if(!x.ok)bad.push('重病之跑败');else{x.L.forEach((l,i)=>{if(/·修\d$/.test(l)&&!x.L.slice(i+1).some(z=>/·核\d/.test(z)))bad.push('修而不核')});if(x.r.report[0].status!=='未过')bad.push('余重而不标未过')}
x=await run({run:'t',chs:[[59,'a'],[60,'b']],prev:[...P(1,3),...P(31,58)]});if(!x.ok||x.r.report.map(r=>Object.keys(r)[0]+(r.vol||'')).join(',')!=='ch,ch,unit,vol2')bad.push('单元与通卷之序错');
console.log(JSON.stringify(bad))})()
"""


def chk_xiezhang():
    """〔1208〕写章之法之全与其凭据：作者令「这套方法必须严格执行，靠记是记不住的」。
    一、法之钉：九鼎镇气/写章之法.js 之 sha256 须录於常令（凡改法须同提交常令一条，改动可见）；剥注释後诸步之标俱在。
    二、法之行（行为之验）：以 node 载本法、注入假席，断言：净跑诸步俱在、席败即止、镜败即止、致命即止、闸会拦、一版即止、凡修必核、余重标未过、单元与通卷之序。
    三、过法之凭：走旧法之章（有过法录者）须有 写前之图（首行跑号、末有验记）、执笔摘要、采菁单、过法录（其法之 sha 须录於常令）、_候/<跑号>/ 下至少二版；
        〔1210·令49〕主坐亲写之章（无过法录）不验旧法之凭。凡定稿章俱须书脑〔录·NNN〕；
        开卷三章後须有 开卷连读录 与已定之声口定本；每单元末之後须有 大审录 与〔录·单元·N〕；每卷之通卷（於卷末所在单元大审後）须有 通卷录 与〔录·卷·N〕。
        号最大之章：有「跑中」之过法录者只报黄；全无过法录者红。_脑/作者亲笔.txt 所列章号只报黄。定稿之 sha 与过法录不合者只报黄（作者可亲改）。
    〔1210〕作者令51：每一定稿章须有 _脑/第NNN章_逻辑核查.md（首行「所核之稿：… sha256：…」，录有知之验、硬伤之验、读者之问〔坑81〕）；无录红，核後稿又改只报黄。
    只查流程与凭据，⛔查文字——护法，⛔限写书。"""
    import re as _re, json as _js, glob as _g, hashlib as _h, shutil as _sh, subprocess as _sp
    p = os.path.join(ROOT, '九鼎镇气', '写章之法.js')
    if not os.path.exists(p):
        return False, '九鼎镇气/写章之法.js 不在'
    raw = open(p, encoding='utf-8').read()
    lawsha = _h.sha256(raw.encode('utf-8')).hexdigest()
    ordp = os.path.join(ROOT, '设定', '00_作者常令_不停之律.md')
    orders = open(ordp, encoding='utf-8').read() if os.path.exists(ordp) else ''
    red, yellow = [], []
    if lawsha not in orders:
        red.append('本法之 sha256（%s…）未录於常令——改法须同提交常令一条并录新 sha256' % lawsha[:12])
    code = _re.sub(r'/\*.*?\*/', '', raw, flags=_re.S)
    code = '\n'.join(_re.sub(r'(^|\s)//.*$', '', ln) for ln in code.split('\n'))
    need = ['前验', '跑锁', '写前之图', '熟读之验', '写手之格', "['fable', 'opus', 'sonnet']", '查候稿', '采菁', '菁之核', '菁之守', 'ZHUBI', '文风统一',
            '不退之闸', '原胜修本', '更新书脑', '录之验', '过法录', '声口定本', '开卷', '大审', '通卷', 'BASE_FULL', '前文之呼应', '待裁之裁', '录·单元', '录·卷', '第二道保险']
    miss = [k for k in need if k not in code]
    if miss:
        red.append('法缺：' + '、'.join(miss))
    zp = os.path.join(ROOT, '00_总章.md')
    if not os.path.exists(zp) or '写章之法.js' not in open(zp, encoding='utf-8').read():
        red.append('总章未令用 写章之法.js')
    node = _sh.which('node')
    if node:
        try:
            out = _sp.run([node, '-e', _XZ_SIM, p], capture_output=True, text=True, timeout=120)
            bad = _js.loads(out.stdout.strip().splitlines()[-1]) if out.stdout.strip() else ['无输出:' + out.stderr[-200:]]
        except Exception as e:
            bad = ['行为之验崩:%s' % e]
        if bad:
            red.append('法之行不合：' + '；'.join(bad[:6]))
    else:
        yellow.append('无 node·行为之验未跑')
    tx = os.path.join(ROOT, '九鼎镇气', '正文')
    bible = open(os.path.join(ROOT, '九鼎镇气', '书脑.md'), encoding='utf-8').read()
    chs = sorted(int(_re.match(r'第(\d{3})章_', os.path.basename(f)).group(1)) for f in _g.glob(os.path.join(tx, '第[0-9][0-9][0-9]章_*.md')))
    top = max(chs) if chs else 0
    ap = os.path.join(tx, '_脑', '作者亲笔.txt')
    author = set(int(x) for x in _re.findall(r'\d+', open(ap, encoding='utf-8').read())) if os.path.exists(ap) else set()
    for n in chs:
        k = '%03d' % n
        lack, soft = [], []
        brain = lambda nm: os.path.join(tx, '_脑', '第%s章_%s' % (k, nm))
        lp = brain('过法录.json')
        rec = None
        if os.path.exists(lp):
            try:
                rec = _js.load(open(lp, encoding='utf-8'))
            except Exception as e:
                lack.append('过法录坏:%s' % e)
        # 〔1210·令49〕主坐亲写之章（无过法录）不走旧法：旧法之凭（写前之图、执笔摘要、采菁单、过法录、_候 候稿）只验走旧法之章；
        #   亲写之章所验者，下文之 逻辑核查录（令51）与书脑〔录·NNN〕——此二者护书（後章所凭之实），旧法之凭只证「走过旧法」，强求即限写（坑78）。
        if os.path.exists(lp):
            mp = brain('写前之图.md')
            if not os.path.exists(mp):
                lack.append('无写前之图')
            else:
                mt = open(mp, encoding='utf-8').read()
                if rec and ('跑号：%s' % rec.get('run', '?')) not in mt.split('\n', 1)[0]:
                    lack.append('写前之图首行无本跑号')
                if '验记' not in mt:
                    lack.append('写前之图无验记')
            for nm in ('执笔摘要.md', '采菁单.md'):
                if not os.path.exists(brain(nm)):
                    lack.append('无' + nm)
        if rec:
            if rec.get('law_sha256', '') not in orders or not rec.get('law_sha256'):
                lack.append('过法录之法版未录於常令')
            cands = _g.glob(os.path.join(tx, '_候', str(rec.get('run', '?')), '*', '第%s章.md' % k))
            if len([c for c in cands if os.path.getsize(c) > 1500]) < 2:
                lack.append('_候/%s/ 下候稿不足二' % rec.get('run'))
            if rec.get('status') == '未过':
                soft.append('未过（余重病待大审治）')
            if rec.get('status') == '跑中':
                soft.append('跑中')
            fp = _g.glob(os.path.join(tx, '第%s章_*.md' % k))[0]
            if rec.get('fin_sha256') and _h.sha256(open(fp, 'rb').read()).hexdigest() != rec['fin_sha256']:
                soft.append('定稿已在过法之後改动')
        if '〔录·%s〕' % k not in bible:
            (soft if rec and rec.get('status') == '跑中' else lack).append('书脑无〔录·%s〕' % k)
        hp = brain('逻辑核查.md')   # 〔1210〕作者令51：每章写完必做逻辑核查——录须在、须有知之验与硬伤之验（坑79、坑80之守）
        if not os.path.exists(hp):
            lack.append('无逻辑核查录')
        else:
            ht = open(hp, encoding='utf-8').read()
            for q in ('知之验', '硬伤之验', '读者之问'):   # 〔1210〕读者之问：坑81之守（书脑闭环而页上未交代者亦算漏）
                if q not in ht:
                    lack.append('逻辑核查录缺「%s」' % q)
            m = _re.search(r'所核之稿：(\S+)\s+sha256：([0-9a-f]{64})', ht.split('\n', 1)[0])
            if not m:
                lack.append('逻辑核查录首行无「所核之稿：… sha256：…」')
            else:
                tp = os.path.join(ROOT, m.group(1))
                if not os.path.exists(tp) or _h.sha256(open(tp, 'rb').read()).hexdigest() != m.group(2):
                    soft.append('逻辑核查之後稿又改（改处补核、更新首行）')
        if lack:
            inflight = n == top and rec is not None and rec.get('status') == '跑中'
            (yellow if (inflight or n in author) else red).append('第%d章：%s' % (n, '、'.join(lack)))
        if soft:
            yellow.append('第%d章：%s' % (n, '、'.join(soft)))
    def need_after(end, files, tags, what):
        if not chs or top < end or not all(m in chs for m in range(max(1, end - 9), end + 1)):
            return
        missing = [f for f in files if not os.path.exists(os.path.join(tx, '_脑', f))] + [t for t in tags if t not in bible]
        if missing:
            (yellow if top == end else red).append('%s 缺 %s' % (what, '、'.join(missing)))
    if top >= 3 and all(m in chs for m in (1, 2, 3)):
        sk = '〔写·声口定本〕' in bible and '草·待开卷连读後定' not in bible
        miss = ([] if os.path.exists(os.path.join(tx, '_脑', '开卷连读录.json')) else ['开卷连读录']) + ([] if sk else ['已定之声口定本'])
        if miss:
            (yellow if top == 3 else red).append('开卷 缺 ' + '、'.join(miss))
    for u in range(1, 30):
        a, b = (281, 288) if u == 29 else (u * 10 - 9, u * 10)
        need_after(b, ['单元%02d_大审录.json' % u], ['〔录·单元·%d〕' % u], '单元%d' % u)
    for v, a, b in [(1, 1, 30), (2, 31, 58), (3, 59, 94), (4, 95, 124), (5, 125, 136), (6, 137, 162), (7, 163, 194), (8, 195, 224), (9, 225, 256), (10, 257, 288)]:
        ue = 288 if b > 280 else ((b - 1) // 10 + 1) * 10
        need_after(ue, ['卷%02d_通卷录.json' % v], ['〔录·卷·%d〕' % v], '第%d卷通卷' % v)
    msg = '法钉%s；定稿 %d 章' % (lawsha[:12], len(chs)) + (('；红：' + '；'.join(red[:6])) if red else '') + (('；黄：' + '；'.join(yellow[:6])) if yellow else '')
    return not red, msg


def chk_shoupai():
    """〔W919·坑66〕手排之检：本推（候之 HEAD^1 至 HEAD）把手排之 JSON 账整写即红（器红·只判本推之 diff·⛔延至下推）。见 工具/_手排.py。"""
    import subprocess as _sp
    a = _sp.run([sys.executable, '工具/_手排.py', '--自测'], cwd=ROOT, capture_output=True, text=True)
    b = _sp.run([sys.executable, '工具/_手排.py', '--检', 'HEAD^1'], cwd=ROOT, capture_output=True, text=True)
    return a.returncode == 0 and b.returncode == 0, (a.stdout.strip().split('\n')[-1] + '｜' + b.stdout.strip() + b.stderr.strip())[-200:]


def chk_zanting():
    """暂停令（1009 立·治坑⑭「作者之令只在文里、不在盘上」）：令须引作者原话、其据须真在；接力与自走同认。自测须过。见 工具/暂停令.py。"""
    import subprocess as _sp
    a = _sp.run([sys.executable, '工具/暂停令.py', '--自测'], cwd=ROOT, capture_output=True, text=True)
    b = _sp.run([sys.executable, '工具/暂停令.py', '--查'], cwd=ROOT, capture_output=True, text=True)
    # ★1027 执行之审 #30 #31：--查 之红（交接现状过期、入口档之旧暂停令块）入格之红；其红行先印
    _红 = [l for l in b.stdout.split('\n') if l.startswith('⛔')]
    return a.returncode == 0 and b.returncode == 0, ('｜'.join(_红) if _红 else (a.stdout.strip() + '｜' + b.stdout.strip()))[:240]


def _自测之rc(名, 档):
    """〔W908 环7〕跑一器之 --自测，以 rc 判（其印无「全通」者用之：造式「✓ 造式·自测 n/n」）；崩（Traceback）即红，回印其末行。"""
    跑 = run(名, [档, '--自测'], timeout=300, 带码=True)
    if 跑 is None:
        return False, '运行失败（崩或逾时）'
    out, rc = 跑
    末 = ([x.strip() for x in out.strip().split('\n') if x.strip()] or ['（无印）'])[-1]
    return rc == 0, (('rc=%d｜' % rc) if rc else '') + 末[:170]


def chk_lianzhijian():
    """链之检（坑⑰之 PreToolUse 钩；主环之链之守）、拒即止（X161 之 PreToolUse 钩；工作流之席遭拒即止）——二钩之器之自测须过。"""
    import subprocess as _sp
    c = _sp.run([sys.executable, '工具/链之检.py', '--自测'], cwd=ROOT, capture_output=True, text=True)
    e = _sp.run([sys.executable, '工具/拒即止.py', '--自测'], cwd=ROOT, capture_output=True, text=True)
    return c.returncode == 0 and e.returncode == 0, (c.stdout.strip()[-20:] + '｜' + e.stdout.strip()[-14:])


def chk_cundibao():
    """存底包·自测（1129·X195 屯灰之裁 #9）：`工具/存底包.py --自测`——罕路之兜底（接棒守 候主 rc 2/3 印其令·GitHub 停摆时唯一不经闸之路），
    常路不跑；旧之自测只及单档、且不入全测——真到要用时或已锈。今於临时小仓真跑 打()：tar、bundle create／verify／clone、分卷拼回（约 0.3 秒）。"""
    return _自测之项('存底包·自测', '工具/存底包.py')

def chk_juanhou():
    """卷後（1203 器之大汰立·替旧 封版 --後 之同步之口）：`工具/卷後.py --自测`——诸步之器俱在、参为其器所认、演只印、同步之红只 ⚠、验之红 rc 1。"""
    return _自测之rc('卷後·自测', '工具/卷後.py')


def chk_zhengban():
    """正版与改稿录（1210 作者令53「最新稿一定要作为小说的这个最新稿……旧稿都不能扔，都要保存着，都要有一个修改记录」）：
    正文/第NNN章 即最新稿、指纹等於改稿录末一版；每一版全文俱在 正文/_旧稿/ 且未被改；_候 不藏「活」稿；正文根下不放旧稿；
    封版/ 之每章最终版（md 与 Word）与正版相合。见 工具/改稿.py。
    〔1210 作者令「我扔给你的稿……word文档所有的东西都不能扔……都要有一个时间线」〕往来：作者与我来回的每一份文件原样在 往来/原件/、
    时间线齐、仓里凡 Word 俱已登记、本机之作者上传俱已入。见 工具/往来.py。"""
    import subprocess as _sp
    a = _sp.run([sys.executable, '工具/改稿.py', '--自测'], cwd=ROOT, capture_output=True, text=True)
    b = _sp.run([sys.executable, '工具/改稿.py', '--验'], cwd=ROOT, capture_output=True, text=True)
    c = _sp.run([sys.executable, '工具/往来.py', '--自测'], cwd=ROOT, capture_output=True, text=True)
    d = _sp.run([sys.executable, '工具/往来.py', '--验'], cwd=ROOT, capture_output=True, text=True)
    ok = all(x.returncode == 0 for x in (a, b, c, d))
    return ok, (a.stdout.strip().splitlines()[-1] + '｜' + b.stdout.strip() + '｜' + (c.stdout.strip().splitlines() or [''])[-1] + '｜' + d.stdout.strip())[-400:]


def chk_wangye():
    """网页随稿（1210 作者令「HTML 只收最终定稿版……一旦封版就自动更新，像书脑的 HTML 一样」）：
    九鼎镇气_小说.html 须与 工具/小说.py 照 正文/封版录.json 重生之果逐字同；书脑四页（总站、人物册、动机图、书脑）须与 工具/总站.py 照书脑重生之果同。
    不同即红（提交时 工具/githooks/pre-commit 自会重生并入提交；红即是钩没挂上或手改了网页）。"""
    import subprocess as _sp, tempfile as _tf, shutil as _sh
    a = _sp.run([sys.executable, '工具/小说.py', '--自测'], cwd=ROOT, capture_output=True, text=True)
    b = _sp.run([sys.executable, '工具/小说.py', '--验'], cwd=ROOT, capture_output=True, text=True)
    bad = []
    if a.returncode != 0: bad.append('小说.py 自测红')
    if b.returncode != 0: bad.append('小说网页未随定稿重生（python3 工具/小说.py）')
    t = _tf.mkdtemp()
    try:
        c = _sp.run([sys.executable, '-c', 'import sys;sys.path.insert(0,"工具");import 总站 as Z;Z.生(Z.源默,Z.ROOT,sys.argv[1])', t], cwd=ROOT, capture_output=True, text=True)
        if c.returncode != 0:
            bad.append('总站.py 生不出')
        else:
            for f in ('九鼎镇气_总站.html', '九鼎镇气_人物册.html', '九鼎镇气_动机图.html', '九鼎镇气_书脑.html'):
                x = os.path.join(t, f); y = os.path.join(ROOT, f)
                if not os.path.exists(y) or open(x, encoding='utf-8').read() != open(y, encoding='utf-8').read():
                    bad.append('%s 未随书脑重生（python3 工具/总站.py）' % f)
    finally:
        _sh.rmtree(t, ignore_errors=True)
    return (not bad), ('；'.join(bad) if bad else '✓ 小说网页与定稿同、书脑四页与书脑同')


def chk_mailuo():
    """脉络（1210 作者令「这个脉络本身就是逻辑闭环……一定要反复的核查，千万不要出错」）：
    九鼎镇气/脉络.md 须与 工具/脉络.py 照书脑重生之果逐字同（书脑一改即须 python3 工具/脉络.py）；
    其负测须过；其「红」（章号不连、一标两埋、去向越界）即拦推。⛔手改脉络.md——改书脑。"""
    import subprocess as _sp
    bad = []
    a = _sp.run([sys.executable, '工具/脉络.py', '--验'], cwd=ROOT, capture_output=True, text=True)
    if a.returncode != 0:
        bad.append('脉络.py 负测红：' + (a.stdout.strip().splitlines() or [''])[-1][:120])
    try:
        import importlib.util as _iu
        _sp2 = _iu.spec_from_file_location('_ml', os.path.join(ROOT, '工具', '脉络.py'))
        _ml = _iu.module_from_spec(_sp2); _sp2.loader.exec_module(_ml)
        同, 说 = _ml.同步(ROOT)
        if not 同:
            bad.append(说)
        红, 报 = _ml.核(ROOT)
        bad += ['脉络之红：' + x for x in 红]
        n报 = len(报)
    except Exception as e:
        bad.append('脉络.py 载不起：%s' % e); n报 = -1
    return (not bad), ('；'.join(bad) if bad else '✓ 脉络.md 与书脑同、负测过、无红（须治而不拦者 %d 条，见〔脉·核〕）' % n报)


def chk_daiban():
    """待办之账（1210 作者令「所有做好的东西都要及时存在这个 GitHub 里面，及时跟书脑融合，
    千万不要丢」）：书脑〔改·待办之账〕须在，且其所引之仓中之路须件件真在仓里。
    病灶实证：1210 之前，验伤 43 条双证、盲评五题之料、逐章料十二册只躺在沙盒里——
    容器一回收即全没，两百余万 token 之工白做。此检只钉一件事：账上写的料，仓里找得到。"""
    import re as _re
    f = os.path.join(ROOT, '九鼎镇气', '书脑.md')
    if not os.path.exists(f):
        return False, '书脑.md 不在'
    t = open(f, encoding='utf-8').read()
    # ⛔用 t.find('〔改·待办之账〕')：此标在〔联·闭环三档〕里先被引过一回，
    # 那样取到的是互引之句、不是本节（1210 实测：只扒出 0 处路而仍绿）。只认节之题行。
    m0 = _re.search(r'^### [^\n]*〔改·待办之账〕[^\n]*$', t, _re.M)
    if not m0:
        return False, '书脑无〔改·待办之账〕一节（1210 作者令：做出来的东西须及时融书脑、料须在仓）'
    i = m0.start()
    j = t.find('\n### ', i + 4)
    体 = t[i: j if j > 0 else len(t)]
    缺 = []
    见 = set()
    for m in _re.finditer(r'`([^`]+)`', 体):
        c = m.group(1).strip()
        if '/' not in c:
            continue
        if c.startswith('python3 ') or c.startswith('tar ') or c.startswith('git '):
            continue
        if any(x in c for x in ('…', '*', '<', '>', ' ')):
            continue      # 省略号、通配、占位之路不检
        c = c.rstrip('/')
        # 〔1210 实测〕枝名（claude/the-novel-review-4dtuit）、网址之段亦含「/」而形如路——
        # 只认首段确在仓根者，余者不检（空转之防仍在下面的「少于五处即红」）。
        if not os.path.exists(os.path.join(ROOT, c.split('/')[0])):
            continue
        if c in 见:
            continue
        见.add(c)
        if not os.path.exists(os.path.join(ROOT, c)):
            缺.append(c)
    if 缺:
        return False, '待办之账所引之料不在仓里（丢了或未入仓）：' + '、'.join(缺[:6])
    if len(见) < 5:
        # 节被掏空、或路不再写成 `仓中之路` 之形——此检即成空转，与红同论
        return False, '待办之账只扒出 %d 处仓中之路（当有五处以上）：节被掏空，或路之写法改了，此检已成空转' % len(见)
    return True, '✓ 待办之账在、所引之料 %d 处件件在仓' % len(见)


def chk_dup_defs():
    """重名定义扫描。
    病灶实证：批113所加之 s_withlog／s_nolog／s_reopen 落在批114替换区之外而与新写者重名，
    后定义者覆盖前者，令二条负测名义在跑而实测旧局。此类错不报错、不崩、静默改变行为，
    非专测不可得。"""
    bad = []
    for f in sorted(glob.glob(os.path.join(ROOT, '工具', '*.py'))):
        try:
            tree = ast.parse(open(f, encoding='utf-8').read())
        except SyntaxError as e:
            bad.append('%s 语法错误 %s' % (os.path.basename(f), e))
            continue
        for node in ast.walk(tree):
            body = getattr(node, 'body', None)
            if not isinstance(body, list):
                continue
            seen = {}
            for st in body:
                if isinstance(st, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                    if st.name in seen:
                        bad.append('%s: %s 于同一作用域重复定义（行%d 覆盖 行%d）'
                                   % (os.path.basename(f), st.name, st.lineno, seen[st.name]))
                    seen[st.name] = st.lineno
    return not bad, ('；'.join(bad) if bad else '工具目录内无重名定义')


def chk_hookspath():
    """钩子须挂上：容器每次重建后 .git 皆新，故 hooksPath 须指向受版本管理之目录。

    ⛔**此项不是寻常一项**：`core.hooksPath` 指不对，`pre-push` 就不跑；
      **`pre-push` 不跑，全测不跑，於是本仓所有的闸一齐失效而无人知道。**
    ⛔**并把本项之限写在这儿，⛔叫读它的人先看见**：
      **本项在路不对之时自己挂回去而後 `return True`——即它永远红不了**（自愈之故）。
      ★**自愈是对的治法**，⛔**而其价是**：**一份全绿的全测，证不了「这一跑之前钩子一直挂着」**，
      **它只证得了「这一跑跑完之後钩子是挂着的」**。
    ★★**唯一红得起来的一路**：**`工具/githooks/pre-push` 不在盘上**。
    """
    want = '工具/githooks'
    try:
        r = subprocess.run(['git', 'config', '--get', 'core.hooksPath'],
                           cwd=ROOT, capture_output=True, text=True, timeout=30)
        cur = r.stdout.strip()
    except Exception as e:
        return False, '读取失败 %s' % e
    hook = os.path.join(ROOT, want, 'pre-push')
    if not os.path.exists(hook):
        return False, '缺 %s' % want + '/pre-push'
    if cur != want:
        subprocess.run(['git', 'config', 'core.hooksPath', want],
                       cwd=ROOT, capture_output=True, text=True, timeout=30)
        return True, '原为「%s」，已自动挂回 %s' % (cur or '未设', want)
    if not os.access(hook, os.X_OK):
        os.chmod(hook, 0o755)
        return True, '已挂，并补回执行位'
    return True, '已挂 %s' % want



# ═══ 推闸（2026-08-28 立·作者令「改钩子之策」；X55·1021 分等；1027 汰跑轮档／封版档）═══
# ★今只一判：读者可见之闸红即拦；只器之红放行而入器红账（本地并 备份/报 之 报/器红账.json·坑54），首见逾三章仍红即拦。
#   旧之跑轮档（回执未交而放⑥·冷轮之欠、第零轮、FS沉默闸）与封版档（放⑭）随十三轮、冷眼轮 1027 汰。
def _末章():
    """★末一有正文之章（无正文者不算）。"""
    import glob as _g, os as _o, re as _r
    CN = {'一': 1, '二': 2, '三': 3, '四': 4, '五': 5,
          '六': 6, '七': 7, '八': 8, '九': 9, '十': 10}
    best = 0
    for _p in _g.glob(os.path.join(ROOT, '正文', '*.md')):
        m = _r.search(r'第([零〇一二三四五六七八九十百]+)章', _o.path.basename(_p))
        if not m:
            continue
        t = n = 0
        for ch in m.group(1):
            if ch in CN and ch != '十':
                n = CN[ch]
            elif ch == '十':
                t += (n or 1) * 10
                n = 0
            elif ch == '百':
                t += (n or 1) * 100
                n = 0
        best = max(best, t + n)
    return best


# 【X55·1021 作者亲授】推闸分二等：读者可见之闸（稿之存亡、书停、守闸之闸）红即拦；〔1203 器之二汰〕一稿正文、书脑之诸检删；
#   器之负测诸器之红只报不拦，入器红账限三章治（⛔删一检；1027 坑54：首见逾三章仍红即拦）。
读者可见之闸 = {
    # 〔1203 器之大汰〕作者令「伤书的……全都给我废掉」：检察官、质量三闸、分量闸、外声闸、FS闸、亮点诸器、净重对表、正文硬守，
    #   与旧流水线之 自走、接力、封版、续跑之守、承、段序之守、大审 俱删，其格随去。
    # 〔1203 器之二汰〕一稿正文、书脑之诸检（书级之检、管档之单、抄袭、引号、字数、含拍、数、约之到期）俱删——其所读係旧正文、旧圣经
    '钩子挂载', '负测留字', '写章之法',   # 〔1208〕唯一写章之法之全与其凭据——红即拦
    '网页随稿',   # 〔1210〕作者令：小说网页只收定稿、随封版自动更新；书脑网页随书脑——红即拦
    '脉络',       # 〔1210〕作者令：脉络即逻辑闭环，须随书脑重出、反复核查——不同步或有红即拦
    '待办之账',   # 〔1210〕作者令：做出来的东西须及时入仓、及时融书脑——账上之料不在仓即拦
    '正版与改稿录',   # 〔1210〕作者令53：正文即最新稿、每版俱存俱记——红即拦
    '负测·存底', '负测·会话之守', '负测·存底守',   # 1021·402 之失：稿之存亡係读者读得到与否——红即拦
    '负测·席在跑吗', '负测·接棒守', '负测·心跳', '暂停令', '负测·推闸中', '负测·推',   # 1022：书停即读者无书可读
    # 〔1203〕「坑账」（三入口档同步之账）出读者可见之闸：记账之事⛔拦推（只器红·只报）
    '限写复立',   # 1203 坑78：限写书之规复立即拦推（作者令「永远不再弄」）
    '负测·重取',   # 1024·盘坏：容器之盘坏块即稿与库读不出、存底亦死——红即拦
    '负测·autopush',   # 1027 坑51：主枝之进係读者读得到与否——守闸之闸，红即拦
    '负测·全测并',   # 1027 坑54：GitHub 分片之闸——守闸之闸，红即拦
    '负测·账并',   # 1119 坑63（治6）：两写者之账之并器——红即拦
}


def 分等(fails):
    """★返回 (读者可见之红, 器之红)。"""
    return [f for f in fails if f in 读者可见之闸], [f for f in fails if f not in 读者可见之闸]


# 【1027 坑54】器红账之限方真行：旧账在 设定/器红账.json（.gitignore）——GitHub 之机每跑皆新、首见恒为本章、⛔逾限，X55「限三章治」空转。
#   今账落 备份/报 之 报/器红账.json（GitHub 之并判读之、判毕写回）；沙盒之判（--直 之钩）读本地并云端之账（首见取早）。
#   一格首见之後逾三章仍红（章 > 首见＋三）即拦——X55 之本意；末章（限之章）仍红即预警。
器红之限 = 3
器红账档 = os.path.join(ROOT, '设定', '器红账.json')
报之器红账 = '报/器红账.json'


def 器红之判(器红, 章, 账, 跑过=None):
    """纯判（⛔读写盘）→ (新账, 逾限之名们)。器红者入账：首见留旧、末见＝章、限＝首见＋三；
    已绿者销——⛔未跑之格不动其笔（跑过给出者只销其中已绿者；快测、只跑数格⛔误销他格之账）。"""
    新 = {}
    for k, v in (账 or {}).items():
        if k in 器红 or (跑过 is not None and k not in 跑过):
            新[k] = dict(v) if isinstance(v, dict) else {}
    for k in 器红:
        v = 新.setdefault(k, {})
        try:
            首 = int(v.get('首见', 章))
        except (TypeError, ValueError):
            首 = 章
        v.update({'首见': min(首, 章), '末见': 章, '限': min(首, 章) + 器红之限})
    return 新, sorted(k for k in 器红 if 章 > 新[k]['限'])


def 并账(*诸账):
    """诸账（本地、云端）合一：同格首见取早、末见取晚。"""
    合 = {}
    for 账 in 诸账:
        for k, v in (账 or {}).items():
            if not isinstance(v, dict):
                continue
            try:
                首, 末 = int(v.get('首见')), int(v.get('末见') or v.get('首见'))
            except (TypeError, ValueError):
                continue
            旧 = 合.get(k)
            合[k] = {'首见': min(首, 旧['首见']) if 旧 else 首, '末见': max(末, 旧['末见']) if 旧 else 末}
            合[k]['限'] = 合[k]['首见'] + 器红之限
    return 合


def 读器红账():
    """沙盒之账：本地 设定/器红账.json 并云端 origin/备份/报 之 报/器红账.json（取至末一回 fetch 者；⛔此处另取——候主、推.py 之取已带之）。"""
    import json as _j
    本 = 云 = {}
    try:
        本 = _j.load(open(器红账档, encoding='utf-8'))
    except (OSError, ValueError):
        pass
    try:
        r = subprocess.run(['git', 'show', 'refs/remotes/origin/备份/报:' + 报之器红账], cwd=ROOT,
                           capture_output=True, text=True, timeout=30)
        云 = _j.loads(r.stdout) if r.returncode == 0 and r.stdout.strip() else {}
    except Exception:
        pass
    return 并账(本 if isinstance(本, dict) else {}, 云 if isinstance(云, dict) else {})


def _读红之判(fails):
    """读者可见之红之判（X55：恒拦）——沙盒之 推闸 与 GitHub 之 推闸判 同取此一处。
    ⛔1027 汰旧推闸之跑轮档／封版档（旧推闸与其四助）：X55 以来读者可见之红必先至此而拦——其放行之口不可达，只余死码。"""
    读红, 器红 = 分等(fails)
    return False, ('⛔推闸：读者可见之闸红 %d（%s）——逐条治，⛔绕、⛔弱化%s'
                   % (len(读红), '、'.join(读红), ('；另器之红 %d（%s）' % (len(器红), '、'.join(器红))) if 器红 else ''))


def _器红之语(器红, 逾, 账=None, 章=None):
    """只器之红之判语：逾限即拦（⛔推闸·器红逾限），否则放行（✓推闸·分等：放行——pre-push、推报 俱认此首）。"""
    if 逾:
        return False, ('⛔推闸·器红逾限：%s——X55「器之红限三章治」到期：逐条治（⛔删一检、⛔弱化）'
                       % '、'.join(('%s（首见第%s章、限第%s章）' % (k, 账[k]['首见'], 账[k]['限'])) if 账 and k in 账 else k for k in 逾))
    将 = [k for k in 器红 if 账 and k in 账 and 账[k].get('限') == 章]
    return True, ('✓推闸·分等：放行——只器之红 %d（%s），只报不拦，已入器红账限三章治%s'
                  % (len(器红), '、'.join(器红), ('；⚠本章即限、下章仍红即拦：' + '、'.join(将)) if 将 else ''))


def 推闸判(fails, 账, 章, 跑过=None):
    """★推闸之策（纯判，⛔读写盘）→ (放行否, 语, 新账)。GitHub 之并判（全测并.并判）取之；沙盒之 推闸() 同其三支（读红、逾限、放行）。
    读者可见之红恒拦；只器之红放行而入账；器红逾限（首见之後三章仍红）即拦。"""
    读红, 器红 = 分等(fails)
    新账, 逾 = 器红之判(器红, 章, 账, 跑过)
    if 读红:
        ok, 语 = _读红之判(fails)
        return ok, 语, 新账
    ok, 语 = _器红之语(器红, 逾, 新账, 章)
    return ok, 语, 新账


def _器红入账(器红, 章, 跑过=None):
    """沙盒之账：读本地并云端之器红账、器红之判、写回本地 → 逾限之名们。"""
    import json as _j
    新账, 逾 = 器红之判(器红, 章, 读器红账(), 跑过)
    try:
        _j.dump(新账, open(器红账档, 'w', encoding='utf-8'), ensure_ascii=False, indent=1, sort_keys=True)
    except OSError:
        pass
    return 逾


def 推闸(fails, 跑过=None):
    """沙盒之推闸（全测、全测并之末；--直 之 pre-push 据其语）：读红即拦（账⛔动）；只器之红入账（本地并云端），逾限即拦。"""
    读红, 器红 = 分等(fails)
    if 读红:
        return _读红之判(fails)
    逾 = _器红入账(器红, _末章() or 0) if 跑过 is None else _器红入账(器红, _末章() or 0, 跑过)
    return _器红之语(器红, 逾)


# ═══ 空跑闸（2026-09-08·本坐亲犯而立）═══
# ★病灶：本坐把三个新检的 def 插进了 main() 中间，**main() 被截成两半**——
#   `items = [...]` 之後即函数末，全测遂 **rc=0、一行不印**，而本坐先看的是退出码。
# ★★这一病最毒的地方：**它长得跟「全绿」一模一样**。ast.parse 过、无重名、无异常。
# ★★★故立此闸：全测自己数它到底跑了几件；**跑不满 %d 件即判红**，
#   且此下限是**当场由 items 之长算的**（不许钉成常数——§二十八：活数钉成常数，闸即死）。
# ★★★★而更要紧的一条写在这儿备忘：**退出码不是印。器印了什么，才是它说的话（令§一②）。**
最少件数 = 23          # 〔1204 作者令〕再删六器：全表 30 → 23 项、快测 9 → 6 项（全表之长即其下限·诸项增删须同改）
快测最少件数 = 6


def _自测之项(名, 档):
    """★W60·X33⑦：跑一器之 --自测，须印「全通」且无「未过」（器崩→None→红）；回印其自印之数（令§一②）。
    ★X43⑥：且 rc 须 0——器印「全通」而以非零退（其末之判红、sys.exit(1)；或印在前而後崩於无 Traceback 之退）旧照绿。"""
    跑 = run(名, [档, '--自测'], timeout=300, 带码=True)
    if 跑 is None:
        return False, '运行失败（崩或逾时）'
    out, rc = 跑
    末 = [x.strip() for x in out.strip().split('\n') if x.strip()]
    if rc != 0:
        return False, ('rc=%d｜' % rc + (末[-1] if 末 else '（无印）'))[:170]
    if '全通' not in out or '未过' in out:
        return False, (末[-1] if 末 else '（无印）')[:170]
    return True, _测数(out, '?/?') + ' 全通'


def chk_xintiao_neg():
    """负测·心跳（W60·X33⑦·同上）：`工具/心跳.py --自测`——限只一处、push 只一处且目标只心跳枝（强推係无父提交之所需·X44 裁）、mktree 只一 blob、
    X21 撤 N 之锁⛔清 N+1（本地、远端取其新者）、收先问可收。"""
    return _自测之项('负测·心跳', '工具/心跳.py')


def chk_cundi_neg():
    """负测·存底（1021·402 之失）：`工具/存底.py --自测`——临时之远端与工作仓真跑两机一锁：顶他机之底先挂旧链、
    他坐持写书之锁即推己之旁枝、lease 防盲覆、云端读不出⛔推主、只续本坐之鲜锁。"""
    return _自测之项('负测·存底', '工具/存底.py')


def chk_huihuashou_neg():
    """负测·会话之守（1021·402 之失）：`工具/会话之守.py --自测`——归档会话一律拦（两写之名俱中、钩崩亦拦）、
    打断须五分钟内 get_session、他坐持锁⛔新开会话；settings 之 permissions.deny 与 PreToolUse 钩俱在。"""
    return _自测之项('负测·会话之守', '工具/会话之守.py')


def chk_tui_neg():
    """负测·推（1022 坑㊺：会话起於游离之 HEAD、推旧枝而 non-fast-forward 三回）：`工具/推.py --自测`——枝正：游离而枝为其祖即挪枝检出；
    1027 坑51：默交 GitHub（治-<sha12>）、--候 零 token（坏报即早返）、--直 兜底。"""
    return _自测之项('负测·推', '工具/推.py')


def chk_autopush_neg():
    """负测·autopush（1027 坑51：autopush 一树二跑闸、无取无重试而恒败，主枝只由沙盒直推而进）：`工具/推报.py --自测`——
    静验 autopush.yml 与 pre-push（一试一闸、被拒即取而判已在或并而再试至多三、改 workflows 先判拒、报写 备份/报、只删治枝、
    触含 章-*／治-*、钩只免三暂存之前缀而主枝照闸），旧 yml（540c1c91）回灌须红；桩闸真跑 yml 之 bash 於临时裸库（成、主动、已在、红、拒）。"""
    return _自测之项('负测·autopush', '工具/推报.py')


def chk_zhangbing_neg():
    """负测·账并（1119 执行之制 治6·坑63：章-472／473 入主之并俱败於两写者之账——费账、法用册、方法账——472 迟 56 分、473 手并）：
    `工具/账并.py --自测`——键级三方并（两侧所增俱在且各一、一删一改／两侧改同字而异即败、union 之果须语义全、写器 dump1／拼、
    内建之净并而值错置者以键级纠之）、md表之块并与行集之验；章-473（532afe332＋128eb20a0）三账、章-472（de2715a62＋f743735c6）费账之真冲突片段回放；
    真 git merge 之装与退路（driver 未设即同内建；只设 driver 一键·半装即 fatal 之防；写不成即 rc 1；python3 缺、器崩即留冲突之标）；
    两版俱留之漏（键字两改）、结构之不判照内建之净并；有史即全档回放（81e49e8c1、322f93409 逐字同）；
    .gitattributes 与册同、推.py 每推前装、gate.yml 备候 git merge 前装（末章 ≥ 476 而未装即红·坑63）。"""
    return _自测之项('负测·账并', '工具/账并.py')


def chk_quance_bing_neg():
    """负测·全测并（1027 坑54：GitHub 分片之闸）：`工具/全测并.py --自测`——分片恰一（N＝1..4，定式）、择片数（三或四）、
    并判之四形（俱绿过｜只器红过而入账｜读者红拦｜器红逾三章拦）与败形（片缺、树非候、一格二片、片未毕、表纹不一）、
    器红账（本地并云端首见取早、快测⛔销未跑之格）、片跑往返（真 片跑 三片 → --并果 之口）。守闸之闸——红即拦。"""
    return _自测之项('负测·全测并', '工具/全测并.py')


def chk_tuizhazhong_neg():
    """负测·推闸中（1022·推闸之全测中写 设定／版本／正文 而留字红、推被拦）：`工具/推闸中.py --自测`——
    推闸在跑时 Edit／Write／Bash 之写管目即拦、读照放、pid 死即⛔拦；pre-push 记 pid、settings 挂钩。"""
    return _自测之项('负测·推闸中', '工具/推闸中.py')


def chk_xizaipao_neg():
    """负测·席在跑吗（1022·402 封後书停五时半）：Stop 钩之判路——己持写书之锁而无席、无後台之活即拦（⛔以己锁充他人在跑）。"""
    return _自测之项('负测·席在跑吗', '工具/席在跑吗.py')


def chk_jiebang_neg():
    """负测·接棒守（1022·同上）：交棒者後台候新会话接锁——他坐接即成、三十分无人接即醒交棒者重开、一时只一守。"""
    return _自测之项('负测·接棒守', '工具/接棒守.py')


def chk_cundishou_neg():
    """负测·存底守（1021·402 之失）：`工具/存底守.py --自测`——後台每十五分自存底、flock 唯一、脱离之进程、
    只续本坐鲜锁且在写者；会话开头之钩起之。"""
    return _自测之项('负测·存底守', '工具/存底守.py')


def chk_chongqu_neg():
    """负测·重取（1024 省 token·C 组·盘坏之哨）：`工具/重取.py --自测`——见盘坏之旗只印重 clone 换目之步，⛔自跑。"""
    return _自测之项('负测·重取', '工具/重取.py')


def _记器账(录, quick):
    """★1015 W35·作者令「工具也要有升级和进化之机制，发现其 bug 与瑕疵」——虹吸：每推本就跑全测，顺手记每检之果、之秒、之红，
    器之健康之数自流（零 token）。
    档 `_器之账.json` 係跑起来的痕（.gitignore；存底.py 强塞入存底枝），⛔入主枝。记坏⛔碍全测。"""
    try:
        import json as _j
        p = os.path.join(ROOT, '_器之账.json')
        账 = _j.load(open(p, encoding='utf-8')) if os.path.exists(p) else {}
        今 = time.strftime('%m%d %H:%M')
        for 名, ok, 秒, 说 in 录:
            x = 账.setdefault(名, {'跑': 0, '红': 0, '秒均': 0.0, '红史': []})
            x['跑'] += 1
            if not quick:
                x['秒均'] = round(秒 if x['跑'] == 1 else 0.7 * x['秒均'] + 0.3 * 秒, 2)
                x['秒末'] = round(秒, 2)
            x['末跑'] = 今
            if not ok:
                x['红'] += 1
                x['红史'] = (x['红史'] + [[今, 说[:200]]])[-10:]
        _j.dump(账, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    except Exception as e:
        print('  ⚠ 器之账未记（%s）——不碍全测' % e)


def 诸项(quick):
    """★1017 W51：诸项之表抽出——串行之 main 与并行之 `工具/全测并.py`（经 `--只`）同取此一表，⛔两份。"""
    items = [('重名定义扫描', chk_dup_defs), ('钩子挂载', chk_hookspath)]
    # 1008 总编辑：快测须含设定层诸闸——否则改设定後快测全绿而推时被拦（1008 D3 之教）；〔1203 器之二汰〕一稿正文、书脑之诸闸俱删（其管档冻为参考）
    if quick:
        items += [('链之检', chk_lianzhijian), ('坑账', chk_kengzhang), ('限写复立', chk_xianxie), ('写章之法', chk_xiezhang), ('暂停令', chk_zanting)]
        items.append(('网页随稿', chk_wangye))   # 〔1210〕
        items.append(('正版与改稿录', chk_zhengban))   # 〔1210〕作者令53
        items.append(('脉络', chk_mailuo))   # 〔1210〕作者令：脉络随书脑重出、反复核查
        items.append(('待办之账', chk_daiban))   # 〔1210〕作者令：料须在仓、结论须融书脑


    if not quick:
        # ★1027 A2：跑轮负测出快测（A1 汰十三轮诸段後约二秒，仍⛔入封版 --後 之快——其闸唯读者之快）；全闸（GitHub autopush）照跑
        items.append(('链之检', chk_lianzhijian))
        items.append(('坑账', chk_kengzhang))
        items.append(('限写复立', chk_xianxie))   # 〔1203·坑78〕读者可见·红即拦
        items.append(('写章之法', chk_xiezhang))  # 〔1208〕唯一写章之法诸步俱在
        items.append(('网页随稿', chk_wangye))     # 〔1210〕作者令：小说网页只收定稿、随封版自动更新
        items.append(('正版与改稿录', chk_zhengban))   # 〔1210〕作者令53：正文即最新稿、每版俱存俱记
        items.append(('脉络', chk_mailuo))             # 〔1210〕作者令：脉络即逻辑闭环，随书脑重出、反复核查
        items.append(('待办之账', chk_daiban))         # 〔1210〕作者令：做出来的东西即时入仓、即时融书脑
        items.append(('手排之检', chk_shoupai))       # 〔W919·坑66〕器红
        items.append(('暂停令', chk_zanting))
        items.append(('卷後·自测', chk_juanhou))         # 〔1203〕十章单元写毕之後之口
        items.append(('档肿哨', chk_dangzhong))
        items.append(('负测·推闸', chk_push_gate))
        items.append(('负测·心跳', chk_xintiao_neg))
        items.append(('负测·存底', chk_cundi_neg))           # ★1021·402 之失：存底防覆
        items.append(('负测·会话之守', chk_huihuashou_neg))  # ★1021·402 之失：禁归档会话
        items.append(('负测·存底守', chk_cundishou_neg))     # ★1021·402 之失：後台定时存底
        items.append(('负测·席在跑吗', chk_xizaipao_neg))    # ★1022·书停：己持锁而闲即拦
        items.append(('负测·推闸中', chk_tuizhazhong_neg))  # ★1022·推闸之中⛔写管目
        items.append(('负测·重取', chk_chongqu_neg))       # ★1024 省 token·C：盘坏之哨
        items.append(('负测·推', chk_tui_neg))              # ★1022·坑㊺ 枝正
        items.append(('负测·autopush', chk_autopush_neg))   # ★1027·坑51 GitHub 推闸真并、备份/报
        items.append(('负测·账并', chk_zhangbing_neg))      # ★1119·坑63 两写者之账之并器（GitHub 备候之并）
        items.append(('负测·全测并', chk_quance_bing_neg))  # ★1027·坑54 GitHub 分片之闸、器红账逾限即拦
        items.append(('负测·接棒守', chk_jiebang_neg))       # ★1022·书停：交棒後候接
        items.append(('存底包·自测', chk_cundibao))       # ★1129·X195 #9：罕路兜底之真跑（⛔只测单档）
    # ★0911 立：三本账问的都是「上一件事办完没有」，本项只问「**下一件事起来没有**」
    return items


# ═══ 片去活态（1117·GitHub 化之审·H·法用#片去活态）═══
# ★GitHub 之片闸（gate.yml：--片数／--片／--并果）免「活态之格」——其判唯取沙盒之现场，GitHub 之机上其现场恒空恒新、绿而无所证：
#   接力：心跳之锁（远端 备份/心跳 之一瞬）、`版本/第N+1章/` 与 `_十一轮.json` 之 mtime（GitHub 上即 checkout 之刻·静恒数十秒）
#     （续跑之步 1129 随续跑汰而去·X195 #10）——其「判」之唯一之红（断流）须「静逾二十五分」或二档俱无，章-411—459 之树俱有二档 → GitHub 上判红不起
#     （二档俱无之局，_十一轮.json 不在即十一轮哨已红）；报/推 之迹（备份/报·1027—1117）121 跑俱 ✓ 而其语恒一（不停之律⑤之印行：⛔一跑见断流之行）。
#   ★★而「崩」红得起（1117 H 审之变异所逮·旧注「GitHub 上红不起」误）：接力.py 之真跑之路／印之块随树、随码而崩（变异 print('  ✓ 接上了。' % 下)），
#     旧唯此真跑逮之（器红·只报·限三章）——今其守归 负测·接力（接力.py --自测 ⑰—⑳：印=True 诸支、心跳() 之读、真树之读、入口 主()·读者可见·红即拦）。
#   ⛔余活态（全测并.活态＝钩子挂载）不免：钩子挂载之「pre-push 在盘」——判树，GitHub 上红得起。
#   沙盒：每章之流唯 封版 --後 之活态之报（封版.活态之格）跑接力——只报⚠、⛔拦、红入器红账；全测（串／并）唯 pre-push 之非暂存之推与手跑。
#   降级：活态免GitHub = False 即复旧（一处之开关·⛔改 workflow：治推即生效）；名单之名有不在表者（改名、删格）即⛔免而全跑（旧式）；
#     并判之表纹：诸片所跑为全表（旧式）亦认（全测并.并判）。
活态免GitHub = True
活态之格 = ()   # 1203 器之大汰：接力随旧流水线汰，今无活态之格


def 在GitHub():
    return os.environ.get('GITHUB_ACTIONS') == 'true'


def 活态之免(名们, 免=None):
    """→ (所免之名们, 缺)：GitHub 片闸所免之格。免 None 即「活态免GitHub 且 在GitHub()」；不免、或名单之名有不在表者（缺）→ 所免为 ()（全跑·旧式）。⛔印（--片数 之 stdout 唯片数）。"""
    免 = (活态免GitHub and 在GitHub()) if 免 is None else 免
    if not 免:
        return (), []
    缺 = [x for x in 活态之格 if x not in 名们]
    return (() if 缺 else tuple(活态之格)), 缺


def 闸之诸项(quick, 免=None):
    """GitHub 片闸之项表（--片数、--片、--并果 同取此一函·⛔各算）：诸项去 活态之免；沙盒（非 GitHub）即诸项。"""
    项 = 诸项(quick)
    去, _ = 活态之免([x for x, _ in 项], 免)
    return [(x, f) for x, f in 项 if x not in 去]


def 活态之语(名们, 免=None):
    """片闸之印之一行（片跑之头、并判之末）：所免、或降级之⚠；不免即空。"""
    去, 缺 = 活态之免(名们, 免)
    if 缺:
        return '⚠ 活态之格 %s 不在全测之表——GitHub 片闸⛔免、全跑（旧式·法用#片去活态之降级）' % '、'.join(缺)
    if 去:
        return '· 活态免（GitHub·法用#片去活态）：%s——沙盒之全测与封版之活态之报照跑；复旧：全测.活态免GitHub = False' % '、'.join(去)
    return ''


def 只跑(名们, 出, quick):
    """★1017 W51：`--只 名,… [--出 档]`——只跑所列之项（取自 诸项()，⛔另写），每项印一行同 main；
    以 JSON 交其果 {果: [[名, 过, 语, 秒]], 未认: [...]} 於 出（全测并.py 於工作副本中逐项调之）。
    ⛔不记器账、⛔不查留字（并行之驱於副本以 git status 查之、主仓库之项以 _留字快照 查之）。"""
    表 = dict(诸项(quick))
    果, 未认 = [], [n for n in 名们 if n not in 表]
    for 名 in 名们:
        if 名 not in 表:
            continue
        _t0 = time.time()
        try:
            ok, detail = 表[名]()
        except Exception as _e:
            ok, detail = False, '⛔器崩：%r' % (_e,)
        果.append([名, bool(ok), str(detail), round(time.time() - _t0, 2)])
        print('  %s %-14s %s' % ('✓' if ok else '✗', 名, detail))
    if 出:
        import json as _j
        _j.dump({'果': 果, '未认': 未认}, open(出, 'w', encoding='utf-8'), ensure_ascii=False)
    return 0 if (not 未认 and all(x[1] for x in 果)) else 1


def 片跑(k, n, 出, quick, 秒档=None):
    """★1027 坑54：`--片 k/N --出 档 [--秒表 档]`——GitHub 分片之闸之一片（autopush、演练之 shard 之阵）。
    诸项照 全测并.分片（LPT·定式：同一秒表，诸片各算皆同、每格恰在一片）取第 k 片，於候之树上串跑（同 main：留字以快照、带席之判同）；
    每跑一格即落 出（逾时被杀亦存已跑者，并判见其缺）。⛔推闸、⛔记器账——判在并判（全测并.并判）。→ 0 俱绿｜1 有红"""
    import json as _j
    import 全测并 as _并
    全名 = [x for x, _ in 诸项(quick)]
    项 = 闸之诸项(quick)                      # ★1117 片去活态：GitHub 上免活态之格（沙盒即全表）
    表, 名们 = dict(项), [x for x, _ in 项]
    我 = _并.分片(名们, _并.秒表(秒档), n)[k - 1]
    sha = subprocess.run(['git', 'rev-parse', 'HEAD'], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    d = {'片': k, '数': n, 'sha': sha, '表': _并.表纹(名们), '快': bool(quick), '名们': 我, '果': [], '留字': [], '席凭': [], '秒': 0, '毕': False,
         '免': [x for x in 全名 if x not in 表]}

    def 落():
        if 出:
            os.makedirs(os.path.dirname(os.path.abspath(出)), exist_ok=True)
            _j.dump(d, open(出, 'w', encoding='utf-8'), ensure_ascii=False)
    print('\n████ 全测·片 %d/%d · %d 项（共 %d）· %s ████' % (k, n, len(我), len(名们), sha[:12]))
    if 活态之语(全名):
        print('  ' + 活态之语(全名))
    落()
    t0, 快照 = time.time(), _留字快照()
    for 名 in 我:
        _t = time.time()
        try:
            ok, detail = 表[名]()
        except Exception as _e:
            ok, detail = False, '⛔器崩：%r' % (_e,)
        d['果'].append([名, bool(ok), str(detail), round(time.time() - _t, 2)])
        print('  %s %-14s %s' % ('✓' if ok else '✗', 名, detail))
        落()
    变, 增, 失 = _留字之差(快照)
    d.update(留字=变 + 增 + 失, 席凭=_有席在跑() if (变 or 增 or 失) else [], 秒=round(time.time() - t0, 2), 毕=True)
    落()
    红 = [x[0] for x in d['果'] if not x[1]]
    print('  · 片 %d/%d：%d 项、红 %d、留字 %d、%.0f 秒' % (k, n, len(我), len(红), len(d['留字']), d['秒']))
    return 0 if not 红 and not d['留字'] else 1


def _参(a, k, 缺=None):
    return a[a.index(k) + 1] if k in a and a.index(k) + 1 < len(a) else 缺


def 补浅克隆():
    """★1022 W64（403 推闸逮）：云端会话係浅克隆，负测之钉於旧笔者 git show 得空而诬红——先补全史一回（零 token；已全者不动）。"""
    try:
        if subprocess.run(['git', 'rev-parse', '--is-shallow-repository'], cwd=ROOT, capture_output=True, text=True).stdout.strip() == 'true':
            subprocess.run(['git', 'fetch', '-q', '--unshallow', 'origin'], cwd=ROOT, capture_output=True, timeout=600)
    except Exception:
        pass


def main():
    quick = '--快' in sys.argv
    _a = sys.argv
    # ★1027 坑54：GitHub 分片之闸三口——--片数（备候者择 N）、--片 k/N（一片）、--并果（诸片之果并判·推闸同策）
    if '--片数' in _a:
        import 全测并 as _并
        n, 诸 = _并.择片数([x for x, _ in 闸之诸项(quick)], _并.秒表(_参(_a, '--秒表')))   # ★1117 片去活态：与 --片、--并果 同表
        print(n)
        print('  · 诸片数之关键路（秒）：%s' % '、'.join('%d→%.0f' % kv for kv in sorted(诸.items())), file=sys.stderr)
        if 活态之语([x for x, _ in 诸项(quick)]):
            print('  ' + 活态之语([x for x, _ in 诸项(quick)]), file=sys.stderr)
        return 0
    if '--并果' in _a:
        import 全测并 as _并
        return _并.并判口(_a, quick)
    if '--片' in _a:
        补浅克隆()
        k, n = (int(x) for x in _参(_a, '--片', '').split('/'))
        if not 1 <= k <= n:
            print('⛔ --片 k/N：须 1≤k≤N（今 %d/%d）' % (k, n))
            return 2
        return 片跑(k, n, _参(_a, '--出'), quick, _参(_a, '--秒表'))
    补浅克隆()
    if '--只' in sys.argv:
        _a = sys.argv
        _名 = [x for x in _a[_a.index('--只') + 1].split(',') if x] if _a.index('--只') + 1 < len(_a) else []
        _出 = _a[_a.index('--出') + 1] if '--出' in _a and _a.index('--出') + 1 < len(_a) else None
        return 只跑(_名, _出, quick)
    items = 诸项(quick)
    print('\n████ 全测 · %d 项 ████' % len(items))
    _席凭 = _有席在跑()
    if _席凭:
        print('  ⚠ **本次係带席而跑**（%s）——**下列诸红须逐条分辨真假**：'
              '正在写的那一章尚无席记、下一章尚无开镜卡，皆係时序不是病。'
              '★待席收毕、仓里安静时再跑一回，那一回才算数。' % '、'.join(_席凭))
        print('     ★**带席而跑时，这几道多半是同一个根**（0910 实查）：'
              '席每改一轮文，**阅读器即过期**，而 检察官自测／医生／全书检 三项俱据之报红；'
              '而阅读器是封版之序才重生的。**三红一根，不是三处病。**')
    fails = []
    跑过件数 = [0]
    _快照 = _留字快照()
    _器录 = []
    for name, fn in items:
        跑过件数[0] += 1
        _t0 = time.time()
        ok, detail = fn()
        _器录.append((name, bool(ok), time.time() - _t0, str(detail)))
        print('  %s %-14s %s' % ('✓' if ok else '✗', name, detail))
        if not ok:
            fails.append(name)
    _记器账(_器录, quick)
    # ★负测留字之查（2026-09-05）：跑毕再照一回，凡 设定／版本／正文 之内容有变、有增、有失者，即负测留字。
    _变, _增, _失 = _留字之差(_快照)
    if _变 or _增 or _失:
        席凭 = _有席在跑()
        if 席凭:
            # ★带席而跑：这几档多半是那一席正在写的，**不是负测偷改的**。
            #   报黄、写明其凭，**不入 fails**——否则一道假红会把一章的封版推闸堵死。
            print('  ⚠ %-14s **本次係带席而跑**（%s）：内容有变 %d｜新增 %d｜消失 %d：%s' % (
                '负测留字', '、'.join(席凭), len(_变), len(_增), len(_失),
                '、'.join((_变 + _增 + _失)[:6])))
            print('     ★下列诸红须逐条分辨真假；**待席收毕、仓里安静时再跑一回全测**，那一回它才算数。')
        else:
            print('  ✗ %-14s 内容有变 %d｜新增 %d｜消失 %d：%s' % (
                '负测留字', len(_变), len(_增), len(_失), '、'.join((_变 + _增 + _失)[:6])))
            print('     ★某份负测改了真仓库之档而未复原（多半是中途崩了或被超时所杀）——先 git diff 看它改了什么，再定复原。')
            fails.append('负测留字')
    else:
        print('  ✓ %-14s 设定／版本／正文 %d 档，跑前跑後 sha256 逐档同' % ('负测留字', len(_快照)))
    if 跑过件数[0] < (最少件数 if not quick else 快测最少件数):
        print('\n  ⛔空跑闸：本次只跑了 %d 件（至少 %d）——多半是 main() 被截断或 items 没接上。'
              % (跑过件数[0], 最少件数 if not quick else 快测最少件数))
        print('     ★此病长得跟全绿一模一样：rc=0、一行不印。**退出码不是印**（令§一②）。')
        return 1
    if fails:
        print('\n  ⛔全测未过：%s' % '、'.join(fails))
        ok, 语 = 推闸(fails, [n for n, _ in items])
        print('  %s' % 语)
        if not ok:
            print('  【批115】不过不许推——pre-push 钩子据此拦停。')
        return 1
    推闸([], [n for n, _ in items])          # 1027 坑54：俱绿亦更器红账——所跑之格俱销（⛔留旧首见，复红时误判逾限）
    print('\n  ✓全测通过%s。' % ('（快测，未含全书检）' if quick else ''))
    return 0


if __name__ == '__main__':
    sys.exit(main())
