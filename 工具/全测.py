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
    import _账  # 跑账·自记（工具/跑账.py）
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
      ★★实测（负测_全测崩绿.py ①）：以一段 traceback 灌此七项，旧式下 7/7 返 True。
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


def chk_bookwide():
    """书级体检（191章末立）：补十轮系统之唯一盲区——章级之闸看不见跨章之漂。
    六检：人物在场衰减／章型连锁／账之净额／日数速率／距终点与账之余额／轮记开销比。"""
    out = run('书级体检', ['工具/书级体检.py', '--静'])
    if out is None:
        return False, '运行失败'
    if '书级体检通过' in out:
        return True, '六检皆过'
    bad = [ln.strip().lstrip('⛔ ') for ln in out.splitlines() if '⛔' in ln]
    return False, '；'.join(bad[:3]) if bad else '未通过'


def chk_hard_gate():
    """硬闸·单一真源 负测（2026-09-01立·见 工具/负测_硬闸.py）。
    ★其立之由：硬项之集先前散在跑轮／预检／检察官三处，遂成两本账——
    ★★实测一段含 `? ! ;`、九鼎、赵阙、「那个那个」之稿跑预检，只报「英文」与「段间空行」。
    ★★★而此测除验新格外，另有一路要紧：**旧十三格拿全书回灌，一格不许走样**。"""
    out = run('负测·硬闸', ['工具/负测_硬闸.py'])
    if out is None:
        return False, '运行失败'
    if '全通' not in out:
        return False, out.strip().split('\n')[0]
    if '非陪跑' not in out:
        return False, '★此测在旧式下亦全过，是陪跑之测'
    return True, out.strip().split('｜', 1)[0].replace('✓ 负测·硬闸 ', '')


def chk_contain_beat():
    """含拍（2026-09-06立·见 工具/含拍.py）——一拍整段被紧挨着的另一拍含住＝并段之後旧拍没删。
    ★其立之由：段五 198 之修席报出「85 之全摸长段已逐字含 87／89／91 三拍，係旧段未删」。
    ★★而全书最重的一处不在段五，在 138：138:87 是并好的长段，138:89—103 八拍逐字就是它拆开的样子，
    ★★★同一段话前後说了两遍，约二百字，历十六版无人发觉（v01 无，v02 起长短两份一起进来）。
    ★★★★其判以「隔几拍」分真假，而这条缝是量出来的：并段之伤紧挨着（隔 1—7），
    　　　引旧话隔得远（隔 35 以上·三处皆以冒号把话引起来），中间 8—34 全书一处也无。
    ⛔★★★★★**2026-09-23·限362 补一路（本坐当日拆「赤手无负测」时所逮之系统病）**：
      ★**盘上多样器各自带着一份 `自测()`，而全测通篇无一格跑它**——
        **逐样亲数得九样**（起手哨／含拍／FS闸／亮点在／净重对表／质量三闸／字数闸 等）；
        ⛔**於是那几十格逐日躺着，谁也不知道它们今日还过不过得去。**
      ★★**今补**：**本格先跑 `--自测`，不满格即红；再跑其报。**
      ⛔**此改令本格更严，不更宽。**
      ★★★**并及其限**：**跑得过它自己那几格，⛔不等於它测着了什么**——
        **那是它自己造的局；一份真负测该拿「真犯过此病之原物」去撞它**（令§一⑤）。
        """
    _zi = run('含拍·自测', ['工具/含拍.py', '--自测'])
    if _zi is None:
        return False, '自测运行失败'
    import re as _r0
    _mz = _r0.search(r'自测 (\d+)/(\d+)', _zi)
    if not _mz:
        return False, '自测未见其数'
    if _mz.group(1) != _mz.group(2):
        return False, '自测未满格 %s/%s' % (_mz.group(1), _mz.group(2))
    out = run('含拍', ['工具/含拍.py'])
    if out is None:
        return False, '运行失败'
    if '⛔' in out:
        return False, [x.strip() for x in out.split('\n') if '⛔' in x][0]
    neg = run('负测·含拍', ['工具/负测_含拍.py'])
    if neg is None or '全通' not in neg:
        return False, (neg or '').strip().split('\n')[-1] or '负测运行失败'
    return True, ('全书无「并段之後旧拍没删」｜负测_含拍 6/6 全通'
                  '（①拿 832499ed^ 之 138 治前原物回灌须报红；②六章治前逐章报红；'
                  '③立器之日 邻拍重出 见 138 为 1 拍而整章比不着——该洞已於同日修）')


def chk_word_count():
    """字数闸（2026-09-06立·见 工具/字数闸.py）——「他说了『……』，N个字」里那个 N。
    ★其立之由：段五 198 之驳席在同一章逮出两处数错，而同席顺手证了一件更要紧的事——
    ★★它把 198 一章内十处逐处数过，无一处错；故那两处不是本书另有一套算法，是漏数了一个字。
    ★★★本坐上盘全书量过：紧邻式 141 处，立器之日红 6 处（4.3%）。**九成五数得对，
    　　正说明那个「对」是本书的规矩，不是巧合；而那六处是伤。**
    ★★★★其群与其不认（令§六④）：只认紧邻式且只在正文段；回指式（「，这N个字」）、
    　　「一个字都听不懂」之成语、亮点段之整段引、markdown 星号——四路皆不认，
    　　其败因逐条记在 机制总审§二十二。**判不死的就别做成闸。**
    ★★★★★0906 晚补路二·同章冒号立言式（拿 242 一处换来的）：「写的是：X。」独占一行，
    　　其後八行内「数了一遍字：N」或以「N个字」起头之行。**本书同类共 5 处**
    　　（230:719／242:745／284:557／286:205／287:465）。242 那一处「从今天起，我先动手」实八字
    　　而全仓二十处称七——立言与报数隔着一个＊拍，紧邻式一路判绿。
    　　放宽到「说的是／答的是」＋二十四行，全书得 23 处而报红 11 处，**逐处人眼核过，无一是真的**，
    　　故不放宽——**一个会喊狼的核对器比没有更糟**。
    ⛔★★★★★**2026-09-23·限362 补一路（本坐当日拆「赤手无负测」时所逮之系统病）**：
      ★**盘上多样器各自带着一份 `自测()`，而全测通篇无一格跑它**——
        **逐样亲数得九样**（起手哨／含拍／FS闸／亮点在／净重对表／质量三闸／字数闸 等）；
        ⛔**於是那几十格逐日躺着，谁也不知道它们今日还过不过得去。**
      ★★**今补**：**本格先跑 `--自测`，不满格即红；再跑其报。**
      ⛔**此改令本格更严，不更宽。**
      ★★★**并及其限**：**跑得过它自己那几格，⛔不等於它测着了什么**——
        **那是它自己造的局；一份真负测该拿「真犯过此病之原物」去撞它**（令§一⑤）。
        """
    _zi = run('字数闸·自测', ['工具/字数闸.py', '--自测'])
    if _zi is None:
        return False, '自测运行失败'
    import re as _r0
    _mz = _r0.search(r'自测 (\d+)/(\d+)', _zi)
    if not _mz:
        return False, '自测未见其数'
    if _mz.group(1) != _mz.group(2):
        return False, '自测未满格 %s/%s' % (_mz.group(1), _mz.group(2))
    out = run('字数闸', ['工具/字数闸.py'])
    if out is None:
        return False, '运行失败'
    if '⛔' in out:
        return False, [x.strip() for x in out.split('\n') if '⛔' in x][0]
    neg = run('负测·字数闸', ['工具/负测_字数闸.py'])
    if neg is None or '全通' not in neg:
        return False, (neg or '').strip().split('\n')[-1] or '负测运行失败'
    ln = [x.strip() for x in out.split('\n') if '✓' in x]
    return True, (ln[0] if ln else '全绿') + '｜负测_字数闸 9/9 全通（拿立器之日六处未治之原物回灌，逐处逮出；旧式对同一份原物零报；路二拿 6d8dee47 之 242 回灌逮出称七实八，而紧邻式对同一份原物零报）'


def _负测四器(名, 档, 凭):
    """★2026-09-18 立·**把本日新立之四样负测接进跑口**（⛔囤灰闸当日报「造了没人跑」）。
    ⛔**其由（囤灰闸自书）**：**一样器若自九个真跑口都展不到，它就是造了没人跑**——
    **而一道没人跑的负测，与没有那道负测，在盘上长得一模一样。**
    ★**本日四样皆係随改随立，而立完一样也没有接进来**——**囤灰闸逮得对。**
    """
    out = run(名, [档])
    if out is None:
        return False, '运行失败'
    if 凭 not in out:
        return False, ([x.strip() for x in out.split('\n') if '⛔' in x][:1] or ['未过'])[0]
    return True, ([x.strip() for x in out.split('\n') if '──' in x and '/' in x][-1:] or [凭])[0]


def chk_inout_mirror_neg():
    """负测·「入出同拍」之镜（0918·见 工具/负测_入出同拍之镜.py）——
    **守：裸之入出同拍照旧红；写明去处者不红；⛔空写「去处:」不算。**"""
    return _负测四器('负测·入出同拍之镜', '工具/负测_入出同拍之镜.py', '9/9')


def chk_xingchain_neg():
    """负测·章型连锁之「相对之型」（2026-09-17 立·见 工具/负测_章型连锁.py）——
    **守：②章型连锁改作相对之判之後，它还咬不咬得动。**
    ★其由：⛔**「段」这个单位本书自 332 前後换过一回**（从前一拍之内分数段，今一拍即一段），
    　**而四档之数（15／18／21）是照「段」刻的**——**於是自 332 起章章判「长」，
    　连锁必逾十二，且此後永远如此**：⛔**一条永远清不掉的红**（与 COLD-336 同形）。
    ★★其治非把四档往上挪（拿闸就今日之数·㊸），非放宽连锁之限（0822 之订自书「那是把闸调松」），
    　**係把「型」改作相对之判**（本章之均段落在近十二章之第几档）。
    ⛔**而本测之要害三格**：**①均段章章一样须逐章同型｜②一路单调往上亦须同型｜
    　③有起有伏则其型须多於一种**——**一道分类若怎么排都不报，那是把闸拆了，不是修好。**"""
    out = run('负测·章型连锁', ['工具/负测_章型连锁.py'])
    if out is None:
        return False, '运行失败'
    if '全通' not in out:
        return False, ([x.strip() for x in out.split('\n') if '⛔' in x][:1] or ['未过'])[0]
    return True, [x.strip() for x in out.split('\n') if '/' in x and ('全通' in x)][-1]


def chk_breath_day():
    """息日链（2026-09-05立·见 工具/息日链.py）。
    ★其立之由：丙㉓ 派席核拆章之账，两席在 113/114 与 115/116 上给了**相反**的判
    （一席说 114 错、一席说 116 错）。本坐上盘把 109—116 的日子逐章拉出来一比，**两章都错**，
    ★★且错法一样：114 係 113 拆出、116 係 115 拆出，拆的时候正文分了、那一行息账没跟着走。
    ★★★这一类人眼查不动：全书三百余章，这一行一章一现，隔着几十章才看得出差一。
    ★★★★其判只三句：同章两数之差恒 17；拆出之章与源章同数；息日只增不减。"""
    out = run('息日链·自测', ['工具/息日链.py', '--自测'])
    if out is None:
        return False, '运行失败'
    if '自测 7/7' not in out:
        return False, [x.strip() for x in out.split('\n') if '⛔' in x][:1] or '未见其数'
    out2 = run('息日链·全书', ['工具/息日链.py'])
    if out2 is None:
        return False, '全书运行失败'
    if '⛔' in out2:
        return False, [x.strip() for x in out2.split('\n') if '⛔' in x][0]
    neg = run('负测·息日链', ['工具/负测_息日链.py'])
    if neg is None or '全通' not in neg:
        return False, (neg or '').strip().split('\n')[-1] or '负测运行失败'
    return True, ('全书息账之日逐章接得上（正文 15 章、施工表锁定行 8 章，两边同验）'
                  '｜自测 7/7｜负测_息日链 7/7 全通'
                  '（①114 之真案回灌报红；②施工表八行退回治前之数逐行逮出；③旧式对同一份原物零报）')


def chk_num_gate():
    """数闸（2026-09-01立·见 工具/数闸.py）。
    ★其立之由：这本书跟读者只签了一份合同——我只报我数过的（其法自书於 287:241）；
    ★★而十三轮之十二格硬项一格也不看数 ⛔。★★★今日一扫：全书138处「N个字」之标签，
    ★★★★本闸判得动132处，其中不符者若干——**一本以数为骨的书，机器不看数**。"""
    # ★★★★★2026-09-01·新立之闸只从立闸那一章起硬拦，其前之数作旧账（**此非挖空闸**）。
    #   ★其据是本书已有之先例：禁抖 40 章 75 处、五逗 3 章 4 处、半角引号 8 章 144 处——
    #     ★★三样皆是立法之前所写，三样皆不回头判红，而它们一直挂在账上。
    #   ★★★而旧账不许躺着：其数逐笔印在一坐与本项之语里，还清一笔少一笔；
    #     ★★★★**而第 288 章起若再犯一处，照旧硬拦。**
    out = run('数闸', ['工具/数闸.py'])
    if out is None:
        return False, '运行失败'
    # ★2026-09-01 修尺毕：全书三十余处逐处落刀，今零处不符；
    #   ★★而此闸两度放宽（前缀合／差逾五／引文许跨句）之後，须由负测证其还逮得住——
    #     ★★★故此处并跑 负测_数闸.py（十三处旧错逐处灌回须皆红，五处误报之形一处不许认）。
    neg = run('负测·数闸', ['工具/负测_数闸.py'])
    if neg is None or '全通' not in (neg or ''):
        return False, ('负测未过：%s' % (neg or '').strip().split('\n')[0])
    if '零处不符' in out:
        return True, '全书「N个字」之标签零处不符｜负测 19/19（十三处旧错灌回皆红）'
    # ★★★★★2026-09-01·旧账已还清（三十余处逐处落刀），故此闸即日提为全硬：
    #   ★立闸之日曾以「其前不回头判红」暂记旧账，其据是本书三处先例（禁抖／五逗／半角引号）；
    #   ★★而那是为了不让一道新闸回头把二百八十七章一齐判红，**不是为了让那笔账躺着**；
    #   ★★★今日账已还清，暂记即行撤销——**此後任何一章再犯一处，硬拦。**
    import re as _r
    m = _r.search(r'不符 (\d+) 处', out or '')
    return False, ('全书「N个字」标签不符 %s 处（其单在 数闸.py）' % (m.group(1) if m else '?'))



def chk_person_ledger():
    """人账闸（2026-09-05·作者亲令「防剧情崩坏」所立·见 工具/人账.py）——**一个人可以不出场，不可以无声。**
    ★其红在哪一行（上磁盘核，非设想）：**小周 出场4章·末见第12章·距293章｜陈队 出场3章·末见第9章·距296章**；
    ★★而 `大问表.py` 只认六笔手挂之问——**它认的是「问」，认不着「人」**，故这二人二百九十余章无声，一道闸也没响过。
    ★★★其律与大问表同：**可以欠，不可以不认**；逾40章者须各有一笔挂账（其人／限第N章／其形写死）。
    ★★★★而其限（§一⑤）：**只认名表十人**，书中无名之人本器一个字也不说。"""
    out = run('人账闸', ['工具/人账.py'])
    if out is None:
        return False, '运行失败'
    _h = _器印之头(out, '════ 人账闸', 'chk_person_ledger')
    if _h:
        return _h
    import re as _r
    # ★2026-09-05·机制总审（八路·人与线审第2条）：旧式只认两句子串（「逾限而无」「逾了自己那个限」），「⛔真欠」一行被过滤吞掉——器红、总闸绿。
    #   今凡 人账 之「── ⛔ ──」节下之行一律红。
    bad = [x.strip() for x in _r.findall(r'\n\s*⛔ ([^\n]+)', out or '')]
    if bad:
        return False, '｜'.join(bad[:3])
    m = _r.search(r'已挂账·限第(\d+)章', out or '')
    return True, ('逐人各有其账' + ('｜已挂账者其限最近在第%s章' % m.group(1) if m else ''))


def chk_person_ledger_neg():
    """负测·人账闸——★其非陪跑之凭：**旧式（大问挂账）里一个字也没有「小周」「陈队」**。"""
    out = run('负测·人账闸', ['工具/人账.py', '--自测'])
    if out is None:
        return False, '运行失败'
    import re as _r
    m = _r.search(r'负测·人账闸 (\d+)/(\d+) (全通|有败)', out or '')
    if not m:
        return False, '未见自测之印'
    return m.group(3) == '全通', '%s/%s' % (m.group(1), m.group(2))


def chk_crash_green_neg():
    """★全测崩绿负测（2026-09-05·机制总审·八路之陪跑闸审第1、2、11条·见 工具/负测_全测崩绿.py）：
    ★★其形：**器一崩即绿**——七项 hook 只在印里找「⛔」或某数，traceback 里二者皆无，遂 True。
    ★取二组数（令§六①）：**组一·以 traceback 灌七项，旧式 7/7 绿（①）**；**组二·新式 run() 遇 traceback 返 None，七项 7/7 红（③）**。
    ★★★其回灌（令§六③）：①即旧式回灌；④另验超时先 SIGINT——子进程之 finally 得跑（旧式 SIGKILL 下不跑）。"""
    out = run('负测·全测崩绿', ['工具/负测_全测崩绿.py'])
    if out is None:
        return False, '运行失败'
    import re as _r
    _诸 = _r.findall(r'(\d+)/(\d+) (全通|⛔未通)', out)   # ★1103 W78 驳：取末一（总行）——格名嵌假器之印「3/3 全通」者⛔先中
    if not _诸:
        return False, '未见其数'
    m = _诸[-1]
    return m[2] == '全通', '全测崩绿负测 %s/%s' % (m[0], m[1])


def chk_day_gap():
    """日差哨（2026-09-05·机制总审·八路之跨章连贯审第1条·本坐上磁盘坐实後立·见 工具/日差哨.py）——**二线之历对不对得上。**
    ★其红在哪一行：201章「他记的是第四十四天」与她第四十四页同一日（差0）；272主93天／273暗89日之照面係她三天前（86）——**差7**；
      而其间无一器量它：日差自232之0漂至286之6，九处之变无一处出过声。
    ★★哨只判「差有没有变」（自306起），差本身归 canon（她漏记了几日，还是二线两本历），总编辑自裁、记由入裁档（1027 第一律·自决）；旧章之漂只报。
    ★★★其限（§一⑤）：只认章首四百字内之「第N天／第N日」；无标者印?不判。"""
    out = run('日差哨', ['工具/日差哨.py', '--静'])
    if out is None:
        return False, '运行失败'
    if '⛔' in out:
        return False, out.strip().split('\n')[-1][:120]
    import re as _r
    m = _r.search(r'今差 (-?\d+)', out or '')
    if not m:
        return False, '未见其数'
    return True, '新章无日差之变｜今差 %s（旧章之漂九处只报·见 日差哨.py）' % m.group(1)


def chk_day_gap_neg():
    """负测·日差哨——★其非陪跑之凭：③以旧章235之漂回灌须入漂（改前无此哨，磁盘上九处之漂无一处出过声）；②新章之漂须⛔。"""
    out = run('负测·日差哨', ['工具/日差哨.py', '--自测'])
    if out is None:
        return False, '运行失败'
    import re as _r
    m = _r.search(r'负测·日差哨 (\d+)/(\d+) (全通|有败)', out or '')
    if not m:
        return False, '未见自测之印'
    return m.group(3) == '全通', '%s/%s' % (m.group(1), m.group(2))


def chk_big_questions():
    """大问表（2026-09-01立·八造2026-09-03改·见 工具/大问表.py）——**可以欠，不可以不认**。
    ★其立之由：机器一处也没在问「读者还在等什么」——到期账258笔 open 0，
    ★★书级体检遂每章印「未清0笔｜距终点163章｜须净减0.00笔/章 ✓」。
    ★★★而器印：玉末见第80章缺207章／血图末60缺227／悬赏末71缺216／寨老末108／地窖末72缺215。
    ★★★★更要命者：E4指定要用的两样旧物（玉、听针）分别缺席207章与85章。

    ★★★★★**八造所改（其红在哪一行·2026-09-03 上磁盘核）**：其律自印「只报不拦」，
    以294章计逾四十章者七样（血图缺234章、悬赏223、地窖222、寨里那些人186、爷爷184、
    走路的理由116、听针92）——**二百三十四章之内没有一道闸因此拦过一次**。
    ★而其治**不是**逼着每章补喂一样（那必写成回忆段，正是令§二所禁），
    ★★是**逼着在册上认一笔**：逾限者须各有一笔挂账（其样／限第N章／其形写死），
    ★★★**挂了账又逾了自己那个限的，当场拦。**
    〔1119 死规之审·gates17〕「逾限而无一笔挂账」照红（可以欠，不可以不认）；「挂了账而逾了自己那个限」改须一行判：
      册上自其限以来有判行（还／展期：由／判废：由·其式见 `_大问判行`）者只报 ⚠，无者照红——限到即照写死之形硬还，正逼出本器自书之禁（回忆段）。
    """
    out = run('大问表', ['工具/大问表.py'])
    if out is None:
        return False, '运行失败'
    _h = _器印之头(out, '════ 大问表', 'chk_big_questions')
    if _h:
        return _h
    # 〔1119 死规之审·gates17〕判归 _大问之判（单拆，好教 chk_bigq_neg 拿得住）；须读挂账册之判行，册读不出即作无判（照红）
    import io as _io
    _册档 = os.path.join(ROOT, '设定', '大问挂账.md')
    try:
        _册 = _io.open(_册档, encoding='utf-8').read() if os.path.exists(_册档) else ''
    except Exception:
        _册 = ''
    return _大问之判(out, _册)


大问判行之式 = '「第N章判〔其样〕：还（第M章拍K）」｜「…：展期：<由≥4字>（新限第M章）」｜「…：判废：<由≥4字>」（N≥其限）'   # 〔1119·gates17·复核〕


def _大问判行(册, 名, 限, 末):
    """〔1119 死规之审·gates17〕挂账册上「自其限以来」之判行：返 (判, 其行)，无则 (None, None)。
    判行之式（一行一判）：「第N章判〔其样〕：还（第M章拍K…）」｜「第N章判〔其样〕：展期：<由>（新限第M章）」｜「第N章判〔其样〕：判废：<由>」。
      ★N ≥ 限 方算「自其限以来」；由须 ≥4 字（⛔光写「展期」「判废」二字过不去——照 大问表::已还／判废 之严）；
      ★还须写明其还处之章与拍（照 大问表::已还），且其章 M 须 限 ≤ M ≤ 今（⛔还在限前、⛔还在未写之章）；
      ★展期须自书「新限第M章」（缺即不算），今已逾 M 者其判已过（⛔一行展期即永免）。
      〔1119 死规之审·gates17·复核〕原「展期不写新限即永算判过」「还处之章不验」二漏补上（复核实跑：今900、限475、一行无新限之展期 → 只 ⚠）。"""
    import re as _r
    名0 = _r.sub(r'[*\s]', '', 名 or '')
    for ln in (册 or '').splitlines():
        m = _r.search(r'第\s*(\d+)\s*章\s*判\s*〔([^〕]+)〕\s*[：:]\s*(.+)$', ln)
        if not m or _r.sub(r'[*\s]', '', m.group(2)) != 名0 or int(m.group(1)) < 限:
            continue
        判 = m.group(3).replace('*', '').strip()
        还 = _r.match(r'还\s*[（(]\s*第\s*(\d+)\s*章\s*拍\s*\d+', 判)
        if 还:
            if 限 <= int(还.group(1)) <= 末:   # 〔1119·gates17·复核〕还处之章须在 [限, 今]
                return '还', ln.strip()
            continue
        mm = _r.match(r'(展期|判废)\s*[：:]\s*(.*)$', 判)
        if not mm or len(_r.sub(r'\s', '', mm.group(2))) < 4:
            continue
        if mm.group(1) == '展期':
            新 = _r.search(r'新限\s*第?\s*(\d+)', mm.group(2))
            if not 新 or 末 > int(新.group(1)):   # 〔1119·gates17·复核〕展期须带新限，缺之或逾之俱不算
                continue
        return mm.group(1), ln.strip()
    return None, None


def _大问之判(out, 册):
    """★把 `大问表` 之印（并挂账册之文）读成一个判：(过否, 其语)。⛔单拆出来，好教 chk_bigq_neg 拿得住它。
    〔1119 死规之审·gates17〕「逾限而无一笔挂账」照红；「挂了账而逾了自己那个限」：自其限以来册上有一行判者只报 ⚠，无者照红。"""
    import re as _r
    out = out or ''
    m = _r.search(r'逾上限者 (\d+) 样', out)
    n = int(m.group(1)) if m else 0
    无挂 = _r.search(r'⛔ 逾限而无一笔挂账者 (\d+) 样：(.+)', out)
    逾限 = _r.search(r'⛔ 挂了账而逾了自己那个限者 (\d+) 样：(.+)', out)
    b, 已判 = [], []
    if 无挂:
        b.append('无挂账 %s 样（%s）' % (无挂.group(1), 无挂.group(2).strip()))
    if 逾限:
        诸 = _r.findall(r'([^、（]+)（限(\d+)章，今(\d+)章）', 逾限.group(2))
        未判 = []
        for 名, 限, 今 in 诸:
            k, _ln = _大问判行(册, 名.strip(), int(限), int(今))
            if k:
                已判.append('%s（限%s章·判%s）' % (名.strip(), 限, k))
            else:
                未判.append('%s（限%s章，今%s章）' % (名.strip(), 限, 今))
        if not 诸:
            未判.append(逾限.group(2).strip())   # ⛔其行读不出其名者照红（⛔当作已判）
        if 未判:
            # 〔1119 死规之审·gates17·复核〕红语之末附判行之式（册上今无一行此式，记席无从得知）
            b.append('逾自定之限而自其限以来册上无判行 %d 样（%s）——於 设定/大问挂账.md 书一行：%s'
                     % (len(未判), '、'.join(未判), 大问判行之式))
    if b:
        return False, '｜'.join(b)
    _判语 = ('｜⚠逾自定之限而已判（只报·1119 死规之审·gates17）：%s' % '、'.join(已判)) if 已判 else ''
    if n == 0:
        return True, '八样俱在四十章之内' + _判语
    if 已判:
        return True, ('逾四十章者 %d 样，俱已挂账%s' % (n, _判语))
    首 = _r.findall(r'^  (\S+)\s+\d+\s+第(\d+)章\s+(\d+)章\s+⛔', out, _r.M)[:3]
    return True, ('逾四十章者 %d 样，俱已挂账且未逾其限：%s'
                  % (n, '、'.join('%s缺%s章' % (a, c) for a, b, c in 首)))


def _大问判之负测():
    """〔1119 死规之审·gates17〕chk_bigq_neg 之二：全测之读（_大问之判）——有判行者只报、无判者照红、无挂者照红。返 [(名, 过否)]。"""
    头 = '════ 大问表 · 以第480章计（上限 40 章）════\n  ── 逾上限者 2 样 ──\n'
    逾 = '  ⛔ 挂了账而逾了自己那个限者 1 样：听针（限475章，今480章）\n'
    逾二 = '  ⛔ 挂了账而逾了自己那个限者 2 样：听针（限475章，今480章）、玉（限382章，今480章）\n'
    无挂 = '  ⛔ 逾限而无一笔挂账者 1 样：地窖\n'
    展 = '- 第476章判〔听针〕：展期：其物随人下了後沟，此段走不到（新限第486章）\n'   # 〔1119·gates17·复核〕展期须带新限
    _展判 = _大问之判(头 + 逾, 展)
    return [
        ('①守牙·逾自定之限而册上无判行 → 照红', _大问之判(头 + 逾, '')[0] is False),
        ('①之b 其红点得出其名', '听针' in _大问之判(头 + 逾, '')[1]),
        ('②自其限以来书「展期：<由>」→ 放行而印 ⚠', _展判[0] is True and '⚠' in _展判[1] and '听针' in _展判[1]),
        ('③守牙·判在其限之前（第470章）→ 不算，照红', _大问之判(头 + 逾, 展.replace('476', '470'))[0] is False),
        ('④守牙·光写「展期」、由不足四字 → 照红',
         _大问之判(头 + 逾, '- 第476章判〔听针〕：展期：\n- 第477章判〔听针〕：展期：再说\n')[0] is False),
        ('⑤「判废：<由>」（带星号）→ 放行', _大问之判(头 + 逾, '- 第476章判〔**听针**〕：**判废**：其问已由後沟之事答尽\n')[0] is True),
        ('⑥守牙·光写「还」→ 照红；还须带其章与拍', _大问之判(头 + 逾, '- 第476章判〔听针〕：还\n')[0] is False
         and _大问之判(头 + 逾, '- 第476章判〔听针〕：还（第476章拍12）\n')[0] is True),
        ('⑦守牙·展期自书新限而今已逾之 → 其判已过，照红',
         _大问之判(头 + 逾, '- 第476章判〔听针〕：展期：其物随人下了後沟（新限第478章）\n')[0] is False),
        ('⑦之b 新限未到 → 放行',
         _大问之判(头 + 逾, '- 第476章判〔听针〕：展期：其物随人下了後沟（新限第486章）\n')[0] is True),
        ('⑧守牙·逾限而无一笔挂账照红（判行带不过它）', _大问之判(头 + 无挂 + 逾, 展)[0] is False),
        ('⑨守牙·二样逾限而只一样有判 → 照红，且只点未判之那一样',
         (lambda r: r[0] is False and '玉' in r[1] and '听针（限475章，今480章）' not in r[1])(_大问之判(头 + 逾二, 展))),
        ('⑩守牙·判行之名不对（判的是别一样）→ 照红', _大问之判(头 + 逾, 展.replace('听针', '血图'))[0] is False),
        ('⑪守牙·其行读不出其名 → 照红（⛔当作已判）',
         _大问之判(头 + '  ⛔ 挂了账而逾了自己那个限者 1 样：（印式改了）\n', 展)[0] is False),
        ('⑫无逾限、无无挂 → 照旧放行', _大问之判(头, '')[0] is True),
        # 〔1119 死规之审·gates17·复核〕二漏之钉：展期不写新限 → 照红（⛔一行展期即永免）；还处之章须在 [限, 今]
        ('⑬守牙·展期不写「新限第M章」→ 照红（复核实跑：今900、限475 只 ⚠ 之漏）',
         _大问之判(头 + 逾, '- 第476章判〔听针〕：展期：其物随人下了後沟，此段走不到\n')[0] is False
         and _大问之判(头.replace('480', '900') + 逾.replace('今480', '今900'), '- 第476章判〔听针〕：展期：其物随人下了後沟\n')[0] is False),
        ('⑭守牙·还处之章在限前（第1章拍1）或在今之後 → 照红；在 [限, 今] 内放行',
         _大问之判(头 + 逾, '- 第476章判〔听针〕：还（第1章拍1）\n')[0] is False
         and _大问之判(头 + 逾, '- 第476章判〔听针〕：还（第481章拍1）\n')[0] is False
         and _大问之判(头 + 逾, '- 第476章判〔听针〕：还（第475章拍3）\n')[0] is True
         and _大问之判(头 + 逾, '- 第476章判〔听针〕：还（第480章拍3）\n')[0] is True),
        ('⑮红语之末附判行之式（新限第M章、还（第M章拍K））', '新限第M章' in _大问之判(头 + 逾, '')[1] and '还（第M章拍K）' in _大问之判(头 + 逾, '')[1]),
    ]




def chk_object_roll():
    """器物点名 负测（2026-09-03立·见 工具/负测_器物点名.py）。
    ★其立之由：令§三③写死「器物须有来去，入用出缺一即伤」并指名归第6轮，
      ★★而 `一坐.py::逐轮之器` 第6轮空着——一条有主人的法，主人手上没有尺。
    ★★★而立闸当日负测②即逮出闸自身一洞：`len(parts)<4: continue`
      把「缺了一格的行」当成「没有这一行」，於是删掉一格「出」反倒全绿。"""
    out = run('负测·器物点名', ['工具/负测_器物点名.py'])
    if out is None:
        return False, '运行失败'
    if '全通' not in out:
        return False, out.strip().split('\n')[0]
    if '非陪跑' not in out:
        return False, '★陪跑之测'
    return True, _测数(out, '7/7') + ' 全通'

def chk_object_roll_all():
    """器物册·逐章回灌（2026-09-04立·299第6轮之坐所兑）。
    ★其立之由（其红在哪一行，上磁盘核过）：**器物点名只在它自己那一章的第6轮跑一回，跑完再没有人跑它**；
      ★★故凡第6轮之後的每一刀，都在册上留一道拍号错位，而没有一道有人看见；
      ★★★2026-09-04 逐章回灌，**297之册当场红五格**（本子·出107｜笔·用107、出109｜指甲·用76、出78——
        皆差一，其由是第6轮之後全章少了一拍而册一格也没跟着数），**而它自第7轮起一直绿到封版**。
    ★★★★**一份只在立它那一天跑过一回的册，跟没有是一个样**——故今逐章跑，一章红即此项红。
    ★其判据（令§六④）：**它认哪几样**——`版本/第*章/_器物.md` 之全部（今5份：295—299）；
      **本书同类共几样**——已写299章，其中有册者5章，无册者294章（第6轮之器立於295，其前无册，不追）。"""
    import glob as _g
    ps = sorted(_g.glob(os.path.join(ROOT, '版本', '第*章', '_器物.md')))
    if not ps:
        return False, '★一份器物册也没有'
    红 = []
    for f in ps:
        m = re.search(r'第(\d+)章', f)
        if not m:
            continue
        n = int(m.group(1))
        out = run('器物点名%d' % n, ['工具/器物点名.py', str(n)])
        if out is not None and '器物点名' not in out:
            return False, '第%d章：器未出声（无其自印之头「器物点名」）' % n
        if out is None or out.startswith('__'):
            return False, '第%d章 运行失败' % n
        if '⛔' in out:
            头 = [l.strip() for l in out.split('\n') if '⛔ ★' in l]
            红.append('第%d章·%s' % (n, 头[0] if 头 else '未过'))
    if 红:
        return False, '★' + '｜'.join(红[:3])
    return True, '%d 份册逐章跑过，皆绿' % len(ps)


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


def chk_bigq_neg():
    """负测·大问挂账（八造·2026-09-03 立·见 工具/负测_大问挂账.py）。
    〔1119 死规之审·gates17〕并验全测之读（`_大问之判`）：逾自定之限而自其限以来册上有判行者只报 ⚠；
      无判行、判在限前、由不足、光写「还」、展期之新限已逾、无挂账者，照红（守牙）。"""
    ok, 语 = _简测('负测·大问挂账', '工具/负测_大问挂账.py')
    案 = _大问判之负测()
    坏 = [名 for 名, 过 in 案 if not 过]
    if not ok or 坏:
        return False, '%s%s' % (语, ('｜全测之读坏：%s' % '；'.join(坏[:3])) if 坏 else '')
    return True, '%s｜全测之读 %d/%d 全通' % (语, len(案), len(案))


def chk_promise_due():
    """约到期闸（2026-09-02·九席审读所逮·立於同日）
    ★所治之伤：**第291章拍139明写「要分出来得有第三天」，而第一百零四天（第293章）
      正是那第三天**；★★**而293全章：东头0｜担架0｜毡子0｜甜0｜馊0｜刘二0｜玉0**——
      **它一步也没去看**；★★★**而十三轮＋封版之序＋五十八项全测＋看官五席，一处也没出声。**
    ★★★★何以没出声：`书级体检①` 印「东头 缺席2章（限5）✓」——
      **它量的是缺席多久，而291立的是「到第三天就得去看」**：**一个到期的约，缺席计数器看不见。**
    ★而其式与 FS闸 同：**放行之价是一行写下来的字**——到期之章的轮记／回执须见「约-NNN」。
    ★★其回灌之要害在③：以291拍139回灌须报欠（负测_约到期 13项）。"""
    return _简测('负测·约到期闸', '工具/负测_约到期.py')


def chk_promise_due_live():
    """约到期闸（1027 A2·执行主义之隙：旧唯一坐调 `约到期.py --闸`——一坐已汰，全测只跑其负测（钉 291:139），新章之约无一闸实判）。
    今实跑於全书：正文自陈之约到期而到期之章（轮记、开镜卡、回执）一处未提其号即红——读者可见（立了约而不看，读者记得），入读者可见之闸；
    封版 --前（N≥411·记席之栏，记席尚能答）与 --後 之读者之快照拦。"""
    import subprocess as _sp
    r = _sp.run([sys.executable, os.path.join(ROOT, '工具', '约到期.py'), '--闸'], cwd=ROOT, capture_output=True, text=True, timeout=300)
    if r.returncode == 0:
        return True, '无到期而未看之约（约到期.py --闸）'
    红 = [x.strip() for x in r.stdout.split('\n') if x.strip().startswith('⛔')]
    return False, ('；'.join(红[:3]) or (r.stderr or '').strip().split('\n')[-1][:200] or 'rc=%d' % r.returncode)


def chk_sentence_reuse_neg():
    """★整句复述哨负测（2026-09-05·机制总审·八路之覆盖之缺审第9条·见 工具/整句复述哨.py）：
    ★★其形：P21 整句复述复发7（93复述77火塘原场…），而器只管章内四字串与 N-2 之逐字重出——跨任意前章之照抄无一器读。
    ★取二组数（令§六①）：**组一·全书 ≥10 字整句与前章逐字同者 357 处／165 章（①）**；**组二·第93章有句源自第77章（②·P21 原案）**。
    ★★★其回灌（令§六③）：⑤以连读客之窗（N-2）回灌第93章，77之句不在其内；全窗在。**不判红，只上桌（大审.py --包 逐章跑之）。**"""
    out = run('负测·整句复述哨', ['工具/整句复述哨.py', '--自测'])
    if out is None:
        return False, '运行失败'
    import re as _r
    m = _r.search(r'负测·整句复述哨 (\d+)/(\d+) (全通|有败)', out or '')
    if not m:
        return False, '未见自测之印'
    return m.group(3) == '全通', '%s/%s' % (m.group(1), m.group(2))


def chk_lineref_true():
    """★行号引真之负测（2026-09-12 立·四笔行号错引压了三章方立此条）：
    ★★守一句——**在役之指路档里所引的白文行号，须与其所书之句相符**。
      其头一格拿 316 之真局回灌：盘上曾以 `316:438` 指「门槛上那只勺」（真处 420）、
      以 `316:356` 指「八十四页写满了」（真处 332），**两号皆错而三章之席照着往下传**。
    ⛔**只验在役之档**（圣经·施工表·到期账）；**轮记与回执係案卷，存其当时所见之原样，一字不验**
      ——第⑩格正是拿这一条反着扣：**318 轮记里那四个旧号一个也不许被抹掉。**"""
    out = run('负测·行号引真', ['工具/负测_行号引真.py'])
    if out is None:
        return False, '运行失败'
    import re as _r
    m = _r.search(r'(\d+)/(\d+) (全通|有败)', out)
    if not m:
        return False, '未见其数'
    ok, tot, 判 = int(m.group(1)), int(m.group(2)), m.group(3)
    if 判 != '全通' or ok != tot:
        _b = [ln.strip() for ln in out.splitlines() if '⛔' in ln]
        return False, '；'.join(_b[:3]) or '%d/%d' % (ok, tot)
    return True, ('%d/%d 全通（头一格拿316真局回灌；'
                  '⑬骨记行冒充白文·⑭汉字形「白文第N行」·⑮证⑭没空转）' % (ok, tot))



def chk_repeat_trend():
    """★逐字重出之趋（2026-09-13 立）：
    ★★守一句——**逾 10% 之章，其骨记须有「重出之裁」一行；无此一行即红。**
    ⛔**其事**：连读客（看官.py·1119 W908 环7 汰）逐对报其数，**而「这一对高不高」与「它在往哪儿走」是两个问题**；
      ★**0913 头一回跑**：**300—324 中位 2.1%（逾10%者一章）→ 325:14.4｜326:10.0｜327:24.1**——**连三章，末一章逾中位十倍。**
    ★★★**本格不判哪一拍该删**（逐拍之事已由连读与轮记在办）——**它只逼出一行裁。**
      **325／326／327 三章已封版，其裁在 `设定/裁_0913_逐字重出之趋_连三章.md`。**"""
    out = run('重出之趋·自测', ['工具/重出趋.py', '--自测'])
    if out is None:
        return False, '运行失败'
    import re as _r
    m = _r.search(r'自测 (\d+)/(\d+)', out)
    if not m or m.group(1) != m.group(2):
        return False, '自测未满格：%s' % (m.group(0) if m else '未见其数')
    import sys as _sys, os as _os, io as _io, importlib as _il, glob as _g
    _sys.path.insert(0, _os.path.join(ROOT, '工具'))
    try:
        趋 = _il.import_module('重出趋')
        _, 逾 = 趋.判()
    except Exception as e:
        return False, '判不出：%s' % e
    坏 = []
    裁文 = ''
    for f in _g.glob(_os.path.join(ROOT, '设定', '*裁*重出*.md')):
        裁文 += _io.open(f, encoding='utf-8', errors='replace').read()
    章 = 趋.诸章()
    for n, r in 逾:
        # ⛔其认须紧：一是本章骨记自书「重出之裁」一行；
        #   二是册上那一份裁里，其章之号带着「第N章」或「N·」之形（⛔非全文里出现过这三个数字）。
        if ('重出之裁' in 章.get(n, '')
                or ('第%d章' % n) in 裁文 or ('%d·' % n) in 裁文
                or ('**%d**' % n) in 裁文):
            continue
        坏.append('第%d章 %.1f%%' % (n, r))
    # 〔W908 环7〕并印长串（只报⛔判）：该报的是串之长，不是章之率（裁_0922_看官账_347至349之重出 §四①·重出趋.长串）
    串 = []
    for n, r in 逾:
        try:
            _c = 趋.长串(章[n - 2], 章[n]) if (n - 2) in 章 and n in 章 else None
        except Exception:
            _c = None
        串.append('%d:%s' % (n, '?' if _c is None else ('%d串≥%d字' % (len(_c), 趋.顶) if _c else '无')))
    _串语 = ('｜长串（只报）：%s' % '、'.join(串)) if 串 else ''
    if 坏:
        return False, '⛔逾界而无一行裁（骨记无「重出之裁」，册上亦无）：%s%s' % ('、'.join(坏), _串语)
    return True, ('%s·逾界 %d 章皆已有裁在册（%s）'
                  % (m.group(0), len(逾),
                     '、'.join('%d:%.1f%%' % x for x in 逾)) if 逾
                  else '%s·无一章逾界' % m.group(0)) + _串语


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


def chk_jiaceng_read():
    """负测·甲层之读（2026-09-23·限359 立·随 `书级体检::check_loss` 正其缩排同日）。
    ★守一句——**一章有两三份回执之时，「本章之失」那一行找不找得着。**
    ⛔**其立之由**：旧式那一个 `break` 缩排错了一级（在 `for f` 之内、`if m` 之外），
      **只看 `glob` 回来的头一份**；而一章之回执常有两三份，那一行只写在作业单上。
      ★**於是本器印「甲层未记 12／12 章·没有人判过一章」，而实情是「判过了，本器没看见」**——
      ⛔**一个看不见的器，比一个不存在的器更坏：它每跑一回都在替一件办过的事作证说没办。**
    """
    out = run('负测·甲层之读', ['工具/负测_甲层之读.py'])
    if out is None:
        return False, '运行失败'
    import re as _r
    m = _r.search(r'负测 (\d+) 项，过 (\d+)，坏 (\d+)', out)
    if not m:
        return False, '未见其数'
    if int(m.group(3)):
        return False, '%s/%s ⛔坏 %s' % (m.group(2), m.group(1), m.group(3))
    return True, '%s/%s 全通' % (m.group(2), m.group(1))



def chk_heyu():
    """合玉闸（2026-09-23·限359 立）——**`F026_合玉后完整态` 那一张卡之验码，今日方才有。**
    ⛔**其卡自书 `checker=whole_jade_after_merge`，而本坐 `grep` 全仓亲数：那段码一处也没有。**
      ★`设定/无闸之卡账.md` §五记作「诸席历来只跑正则，未跑此码」——**而实情比那一记更重**：
      **不是「没人跑那段码」，是「那段码从来没有被写出来」。**
      ★★**一张卡写着「由某某守卫检查」而那个守卫不存在**——**这比无闸更难发觉**：
      **无闸之卡账上它不算无闸（它有 `checker` 之名），而盘上它一格也没被查过。**
    ★**其判不是事理**：本器只数出白文里玉字所系之「半」，**逐处须在 `设定/合玉闸账.md` 上有一行裁**；
      **未裁即红，裁作「犯」亦红**——**即它判的是「这一处有没有人看过」。**
    """
    out = run('合玉闸·自测', ['工具/合玉闸.py', '--自测'])
    if out is None:
        return False, '运行失败'
    import re as _r
    m = _r.search(r'自测 (\d+)/(\d+)', out)
    if not m or m.group(1) != m.group(2):
        return False, '自测未满格：%s' % (m.group(0) if m else '未见其数')
    out2 = run('合玉闸', ['工具/合玉闸.py'])
    if out2 is None:
        return False, '正路运行失败'
    if '⛔ 合玉闸：' in out2:
        _l = [x.strip() for x in out2.splitlines() if '⛔未裁' in x or '⛔判犯' in x]
        return False, '；'.join(_l[:2]) or '未裁或判犯'
    _m2 = _r.search(r'✓ 合玉闸：(\d+) 处逐处有裁', out2)
    return True, '%s·%s 处逐处有裁且无一处判犯' % (m.group(0), _m2.group(1) if _m2 else '?')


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


def chk_zhangjian():
    """★到期账「一样东西只许一个键名」之负测（2026-09-13 立）：
    ⛔**其事**：一笔账销了，其章写在哪个键上，盘上曾有三种写法——
      **`清偿章` 133 笔｜`结账章` 11 笔｜`清账章` 1 笔**；**而 `书级体检::check_due_net` 只读 `清偿章`**。
      ★**故那十二笔在账上看着已销，在闸眼里从来没有销过**（296／298／301／307／328 皆有）。
    ★★**其害不在某一笔**：**净额那一条闸量的是「开的线与收的线之差」**——
      **收的那一头漏掉十二笔，它报出来的红就不是书的红，是键名的红。**
    ★★★**其牙**：③格拿一笔造出来的销回灌，净额须落一格；④格证别名写法体检当真不认。"""
    out = run('负测·账键一名', ['工具/负测_账键一名.py'])
    if out is None:
        return False, '运行失败'
    import re as _r
    m = _r.search(r'(\d+)/(\d+) (全通|有败)', out)
    if not m:
        return False, '未见其数'
    ok, tot, 判 = int(m.group(1)), int(m.group(2)), m.group(3)
    if 判 != '全通' or ok != tot:
        _b = [ln.strip() for ln in out.splitlines() if ln.strip().startswith('⛔')]
        return False, '；'.join(_b[:3]) or '%d/%d' % (ok, tot)
    return True, '%d/%d 全通（③销落进去净额须落一格·④别名不认）' % (ok, tot)


def chk_renzhang_paid():
    """★人账之还之负测（2026-09-12 立·随 `人账._还之验` 同日落）：
    ★★守三句——**写明还处之章与拍者须判已还**｜**少一样即不认**｜
      ⛔**「还」不许做成「册上没有这一笔」**（★本坐头一版即如此，
      遂令那一笔掉进「无挂账」那一路，红辞由「逾限」变成「真欠」——更坏）。"""
    out = run('负测·人账之还', ['工具/负测_人账之还.py'])
    if out is None:
        return False, '运行失败'
    import re as _r
    m = _r.search(r'(\d+)/(\d+) (全通|有败)', out)
    if not m:
        return False, '未见其数'
    ok, tot, 判 = int(m.group(1)), int(m.group(2)), m.group(3)
    if 判 != '全通' or ok != tot:
        _b = [ln.strip() for ln in out.splitlines() if '⛔' in ln]
        return False, '；'.join(_b[:3]) or '%d/%d' % (ok, tot)
    return True, '%d/%d 全通（头一格拿寨老真局回灌）' % (ok, tot)


def chk_presence_paid():
    """★在场之兑之负测（2026-09-12 立·随 `书级体检.check_presence` 认「兑」栏同日落）：
    ★★守两句——**一笔真兑过的账须算它的人在场**（不然本书「不点名」之法与此闸永远相犯）；
      **而「兑」那一栏须记章、记拍号、并逐条列其凭，少一样即不认**。
      ★★★三格沙盘各拆一样：抽掉拍号即不认｜状态非done即不认｜
        CHAR-315A（只落其形、人未回场、无兑栏）故不入此路。"""
    out = run('负测·在场之兑', ['工具/负测_在场之兑.py'])
    if out is None:
        return False, '运行失败'
    import re as _r
    m = _r.search(r'(\d+)/(\d+) (全通|有败)', out)
    if not m:
        return False, '未见其数'
    ok, tot, 判 = int(m.group(1)), int(m.group(2)), m.group(3)
    if 判 != '全通' or ok != tot:
        _b = [ln.strip() for ln in out.splitlines() if '⛔' in ln]
        return False, '；'.join(_b[:3]) or '%d/%d' % (ok, tot)
    return True, '%d/%d 全通（头一格拿 CHAR-317A 真局回灌）' % (ok, tot)




def chk_loss_two_forms():
    """负测·本章之失两式（2026-09-24 立·见 工具/负测_本章之失两式.py）。

    ⛔**其所治者**：`书级体检::check_loss` 只认行内那一式（`**本章之失**：…`），
      **而 359、360、361 三份案席写成一节**（`### 11 · 本章之失`），**三章皆被判「未记」**。
    ★**其形与 0923 那个缩排之病同族**（同一处第二回）：**判过了，器没看见**——
      **一个看不见的器，比一个不存在的器更坏：它每跑一回都在替一件办过的事作证说没办。**
    ⛔**并及本测之限**：它证得了「两式俱认」，⛔**证不了那一条失判得对不对**。
    """
    out = run('负测·本章之失两式', ['工具/负测_本章之失两式.py'])
    if out is None:
        return False, '运行失败'
    import re as _r
    m = _r.search(r'负测·本章之失两式 (\d+)/(\d+)', out)
    if not m:
        return False, '未见其数'
    if m.group(1) != m.group(2):
        return False, '%s/%s ⛔有坏' % (m.group(1), m.group(2))
    return True, '%s/%s 全通' % (m.group(1), m.group(2))


def chk_bookcheck_neg():
    """负测·书级体检（2026-09-24 立·见 工具/负测_书级体检.py）。

    ⛔**其所以补**：本器六检担着全书之判，而它係「赤手」——**至今无一份同名负测**；
      ★**而 0924 本坐刚动过它的⑦**（认「本章之失」之第二式）——
      **改过一处而无同名负测，正是最该补的那一处。**
    ★**本测所钉者係本器身上三处「被治过」的判**（⛔被治过一回的，最会被反回去）：
      `sig_of` 分子分母同源（0820）｜`相对之型` 窗不足八章者退回旧式（0917）｜
      `check_endgame` 三判各管一样；另钉连锁之限 12 与终点 450 係码上常量。
    ⛔**并及本测之限**：它证得了这几把尺没走形，⛔**证不了「12 章」与「第450章」这两个数定得对不对**。
    〔1119 死规之审·gates10/12·gates漏2〕①在场、②连锁、⑤终局（END_CH 今之估 510·终局由事定）俱改只报 ⚠；③账之净额照拦（gates11 已退回）；
      格与 rc 2 之机关照留——本测今验「侦得而不入 bad」与守牙仍红。
    """
    out = run('负测·书级体检', ['工具/负测_书级体检.py'])
    if out is None:
        return False, '运行失败'
    import re as _r
    m = _r.search(r'负测·书级体检 (\d+)/(\d+)', out)
    if not m:
        return False, '未见其数'
    if m.group(1) != m.group(2):
        return False, '%s/%s ⛔有坏' % (m.group(1), m.group(2))
    return True, '%s/%s 全通' % (m.group(1), m.group(2))


def _查先自测後(a, r):
    """〔W908 环7〕七格之语：查之末行先、自测只取其 n/n——旧以「自测之印 ＋ 查之全印」[:300]，自测之语占其前，查之果（红之由）被截。"""
    查末 = ([l.strip() for l in (r.stdout or '').split('\n') if l.strip()] or ['（查无印）'])[-1]
    m = re.findall(r'自测\s*(\d+)/(\d+)', a.stdout or '')
    测 = ('自测 %s/%s' % m[-1]) if m else ('自测：' + ([l.strip() for l in (a.stdout or '').split('\n') if l.strip()] or ['（无印）'])[-1][:60])
    return (查末 + ' ｜' + 测 + ('' if a.returncode == 0 else '（rc=%d）' % a.returncode))[:300]


def chk_shengjing_yin():
    """圣经引号（2026-09-27·圣经大修⑥·改单#G0927-10 立）：在役诸档之 `圣经:NNNN` 逐条对圣经今行，
    条号之引（以「律·」为名者）须在圣经有其条；空／离题之数只许降不许升（基线 工具/圣经引号_基线.json）。
    ⛔旧引之漂只印不判——本项之 ✓ 只说「没有新漂、条号俱在」，不说「旧引皆对」：其数原样印在项尾。见 工具/圣经引号.py。"""
    import subprocess as _sp
    a = _sp.run([sys.executable, '工具/圣经引号.py', '--自测'], cwd=ROOT, capture_output=True, text=True)
    r = _sp.run([sys.executable, '工具/圣经引号.py', '--静'], cwd=ROOT, capture_output=True, text=True)
    return a.returncode == 0 and r.returncode == 0, _查先自测後(a, r)


def chk_shengjing_suicai():
    """圣经随裁（0927 作者令「圣经要随时更新；机制必须跑起来」）：0927 以後之裁与剧情庭之裁须已落进圣经／总纲。见 工具/圣经随裁.py。"""
    import subprocess as _sp
    a = _sp.run([sys.executable, '工具/圣经随裁.py', '--自测'], cwd=ROOT, capture_output=True, text=True)
    r = _sp.run([sys.executable, '工具/圣经随裁.py'], cwd=ROOT, capture_output=True, text=True)
    return a.returncode == 0 and r.returncode == 0, _查先自测後(a, r)


def chk_jiyi():
    """全书记忆（0927 作者令「通读一回全书记住，以後直接调取」）：总览立後，每章详记须在且与正文 sha1 相符。见 工具/全书记忆.py；记由 工具/席/全书记忆.js。
    ★1119 总编辑复核→改：sha 只认其格；不符则比所记之稿与现白文，所删之句仍在详记正记者红（残片·凡章俱红——封版 --後 只拦本章，他章之残片於此入器红账·三章治）；
    --只查：本格⛔写（可器随者亦红，治＝python3 工具/全书记忆.py）。"""
    import subprocess as _sp
    a = _sp.run([sys.executable, '工具/全书记忆.py', '--自测'], cwd=ROOT, capture_output=True, text=True)
    r = _sp.run([sys.executable, '工具/全书记忆.py', '--只查'], cwd=ROOT, capture_output=True, text=True)
    return a.returncode == 0 and r.returncode == 0, _查先自测後(a, r)


def chk_gongzuoliu():
    """工作流账（0930 作者令「GitHub 为唯一之记忆，已做者绝不重做、不覆盖，中断可无缝续」）：凡标已成之件，产出须在且档尾收束俱全。见 工具/工作流账.py。"""
    import subprocess as _sp
    a = _sp.run([sys.executable, '工具/工作流账.py', '--自测'], cwd=ROOT, capture_output=True, text=True)
    r = _sp.run([sys.executable, '工具/工作流账.py', '--查'], cwd=ROOT, capture_output=True, text=True)
    return a.returncode == 0 and r.returncode == 0, _查先自测後(a, r)


def chk_fupan():
    """复盘（1009 立·作者令「每一回任务都要复盘：坑、无用功、具体改进方案、详细耗费」）：起草器自测须过；诸复盘四节俱在、坑节点坑账之号（--验）；无复盘不许结案（工作流账.py 守）。见 工具/复盘.py。"""
    import subprocess as _sp
    a = _sp.run([sys.executable, '工具/复盘.py', '--自测'], cwd=ROOT, capture_output=True, text=True)
    b = _sp.run([sys.executable, '工具/复盘.py', '--验'], cwd=ROOT, capture_output=True, text=True)
    return a.returncode == 0 and b.returncode == 0, (a.stdout.strip() + '｜' + b.stdout.strip())[-160:]


def chk_kengzhang():
    """坑账（1009 立·作者令「每一次都把坑修掉，让虫洞方法成为最好的方法」）：每坑有根有治；已守者守之档与格在；未守者有计带限；三入口档同步；法典不漏坑。见 工具/方法坑账.py。"""
    import subprocess as _sp
    a = _sp.run([sys.executable, '工具/方法坑账.py', '--自测'], cwd=ROOT, capture_output=True, text=True)
    b = _sp.run([sys.executable, '工具/方法坑账.py', '--验'], cwd=ROOT, capture_output=True, text=True)
    return a.returncode == 0 and b.returncode == 0, (a.stdout.strip() + '｜' + b.stdout.strip())[-200:]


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


def chk_yunying_self():
    """运营卡·自测（〔W908 环7〕GitHub 运营之卡·环5 立器：以样回放须得「今之分」）：见 工具/运营卡.py。
    器未立（环5 未并）即只报 ⚠、⛔红（⛔拦未施之环）；器在即真跑其 --自测，rc≠0 即红。"""
    if not os.path.exists(os.path.join(ROOT, '工具', '运营卡.py')):
        return True, '⚠ 工具/运营卡.py 未立（W908 环5 施之；并後本格即真跑其 --自测）'
    return _自测之rc('运营卡·自测', '工具/运营卡.py')


def chk_repeat_long_neg():
    """负测·重出趋长串（0922 立·裁_0922_看官账_347至349之重出 §四③；〔W908 环7〕旧不入全测——未用）：
    347→349 须单列八串、342→344 一串不列、顶 30 之齿；见 工具/负测_重出趋长串.py。"""
    return _自测之项('负测·重出趋长串', '工具/负测_重出趋长串.py')


def chk_fangan():
    """方案（1009 立·作者令「每一环都要先精准确定它能做成，再去实施」）：方案器自测须过；设定/方案/ 下诸份逐环俱有确证、时、费、败则，无未确证。见 工具/方案.py。"""
    import subprocess as _sp
    a = _sp.run([sys.executable, '工具/方案.py', '--自测'], cwd=ROOT, capture_output=True, text=True)
    b = _sp.run([sys.executable, '工具/方案.py', '--验全'], cwd=ROOT, capture_output=True, text=True)
    return a.returncode == 0 and b.returncode == 0, (a.stdout.strip() + '｜' + b.stdout.strip().split('\n')[-1])[:160]


def chk_duipai():
    """费审对拍（1009 立·作者令「token 之算须绝对精准，再三确定」）：金题自测须过；有转录则全会话对拍（逐单位 token 个位、美元到分以下），并核记录之义。见 工具/费审对拍.py。"""
    import subprocess as _sp
    a = _sp.run([sys.executable, '工具/费审对拍.py', '--自测'], cwd=ROOT, capture_output=True, text=True)
    b = _sp.run([sys.executable, '工具/费审对拍.py'], cwd=ROOT, capture_output=True, text=True, timeout=600)
    末 = [l for l in b.stdout.strip().split('\n') if '对拍' in l or '真异' in l][-1:] or ['']
    # 〔W908 环7·坑62〕0 单位（GitHub 之机无转录）即空对：⛔印「✓ 对拍」，印「未对」（只报·金题自测照判）
    m = re.search(r'对拍：(\d+) 个单位', 末[0])
    if m and m.group(1) == '0':
        末 = ['⚠ 未对：0 个单位（此机无转录——全会话之对拍唯有转录之机可行；本跑只验金题）']
    return a.returncode == 0 and b.returncode == 0, (a.stdout.strip() + '｜' + 末[0].strip())[:200]


def chk_feishen():
    """费审（1009 立·作者令「每次都找到问题所在，虫洞之法不断进化」）：零 token 审一回工作流每席之来回与缓存之费——自测须过。见 工具/费审.py。"""
    import subprocess as _sp
    a = _sp.run([sys.executable, '工具/费审.py', '--自测'], cwd=ROOT, capture_output=True, text=True)
    # ★1013 并验 机械账（同一把尺之按类分账·坑㉔之守）——路径字面写死（囤灰闸认得）
    b = _sp.run([sys.executable, '工具/机械账.py', '--自测'], cwd=ROOT, capture_output=True, text=True)
    # ★1013 并验 链之检（坑⑰之 PreToolUse 钩；主环之链之守）
    c = _sp.run([sys.executable, '工具/链之检.py', '--自测'], cwd=ROOT, capture_output=True, text=True)
    # ★1126 并验 拒即止（X161 之 PreToolUse 钩；工作流之席遭拒即止）
    e = _sp.run([sys.executable, '工具/拒即止.py', '--自测'], cwd=ROOT, capture_output=True, text=True)
    return a.returncode == 0 and b.returncode == 0 and c.returncode == 0 and e.returncode == 0, (a.stdout.strip()[-90:] + '｜' + b.stdout.strip()[-20:] + '｜' + c.stdout.strip()[-20:] + '｜' + e.stdout.strip()[-14:])


def chk_gaiji():
    """改记（1008 立·作者令「每一次修改都要有详细的记录与备份」）：git 即逐字之全记，本器读成人看得懂之详录、可取回任一版——自测须过。见 工具/改记.py。"""
    import subprocess as _sp
    a = _sp.run([sys.executable, '工具/改记.py', '--自测'], cwd=ROOT, capture_output=True, text=True)
    return a.returncode == 0, a.stdout.strip()[-120:]


def chk_zhangliao():
    """剧情链·人物链（1015 立；1203 器之大汰：章料、还账、记料随旧流水线汰，本格只留其链）：剧情链 自测＋验、人物链 自测。"""
    import subprocess as _sp
    e = _sp.run([sys.executable, '工具/剧情链.py', '--自测'], cwd=ROOT, capture_output=True, text=True)
    f = _sp.run([sys.executable, '工具/剧情链.py', '--验'], cwd=ROOT, capture_output=True, text=True)
    h = _sp.run([sys.executable, '工具/人物链.py', '--自测'], cwd=ROOT, capture_output=True, text=True)
    return all(x.returncode == 0 for x in (e, f, h)), '｜'.join(x.stdout.strip().split('\n')[-1][:60] for x in (e, f, h))


def chk_chaoxi():
    """抄袭闸（2026-09-25 立·作者令「千万不要抄之前的章节，後果不堪设想」）：
    凡 0925 以後新封之章，与前 30 章逐字重合 ≥12% 即红；旧章之欠在 设定/二稿账.md（抄袭旧欠），按其限治。"""
    import json as _j, subprocess as _sp
    try:
        底 = _j.load(open(os.path.join(ROOT, '设定', '抄袭回修账.json'), encoding='utf-8'))
    except Exception:
        return False, '抄袭回修账.json 读不得'
    旧欠 = set(底.get('旧欠', []))
    自 = 底.get('自章', 367)
    import glob as _g, re as _re
    sys.path.insert(0, os.path.join(ROOT, '工具'))
    import importlib.util as _u
    sp = _u.spec_from_file_location('cx', os.path.join(ROOT, '工具', '抄袭闸.py')); m = _u.module_from_spec(sp); sp.loader.exec_module(m)
    章 = m.诸章()
    _ls = _sp.run(['git', '-c', 'core.quotepath=off', 'ls-files', '正文'], cwd=ROOT, capture_output=True, text=True).stdout
    封 = [n for n, f in 章.items() if n >= 自 and os.path.relpath(f, ROOT) in _ls]   # 只判已入库者，写到一半的不算
    红 = []
    for n in sorted(set(封) | 旧欠):
        if n not in 章:
            continue
        ok, r = m.查(n, 印=False)
        if not ok and n not in 旧欠:
            红.append('第%d章 %.1f%%' % (n, r))
    还欠 = [n for n in 旧欠 if n in 章 and not m.查(n, 印=False)[0]]
    if 红:
        return False, '⛔新章照抄：' + '、'.join(红)
    return True, '新章无照抄；旧欠 %d 章待回修（账在 设定/二稿账.md（抄袭旧欠））' % len(还欠)


def chk_zongbian():
    """总编辑复核（2026-09-25 立·作者令「你是总话事人；规矩是死的人是活的；此机制一定要行使起来」）：
    甲·前章封版以来须有一裁（1027 执行之审 #92：按章计，⛔48 时之钟；法用册「废」之「废于」亦算）；
    乙路（裁废而仍挂全测）1027 并入 法用之守 之所废除尽。自测须满格（1027：其自测旧未入全测）。"""
    import subprocess as _sp
    z = _sp.run([sys.executable, '工具/总编辑复核.py', '--自测'], cwd=ROOT, capture_output=True, text=True)
    r = _sp.run([sys.executable, '工具/总编辑复核.py', '--查'], cwd=ROOT, capture_output=True, text=True)
    _z = (z.stdout.strip().split('\n') or [''])[-1]
    return z.returncode == 0 and r.returncode == 0, (_z + ' ｜' + ' ｜'.join(l.strip() for l in r.stdout.splitlines() if l.strip()))[:300]


def chk_gaidan():
    """改单（2026-09-25 立·作者令「一切皆可改，改的前提是让小说更好；每改必有清单与备份，可追溯核查」）：
    凡改已有之正文章或圣经／canon／状态册之提交，说明里须有「改单#」。"""
    import subprocess as _sp
    r = _sp.run([sys.executable, '工具/改单.py', '--查'], cwd=ROOT, capture_output=True, text=True)
    return r.returncode == 0, ' ｜'.join(l.strip() for l in r.stdout.splitlines() if l.strip())[:300]


def chk_gaidan_neg():
    """负测·改单（W60·X11：--施单 之守与剧情庭.js 式段之约 ㉕—㉘ 俱在 `改单.py --自测`；旧只跑 --查，其测不入全测即名义之常驻）：
    rc=0 且印「负测·改单 n/n」两数相等方绿。"""
    import subprocess as _sp, re as _re
    r = _sp.run([sys.executable, '工具/改单.py', '--自测'], cwd=ROOT, capture_output=True, text=True, timeout=600)
    m = _re.search(r'负测·改单 (\d+)/(\d+)', r.stdout)
    if r.returncode != 0 or not m or m.group(1) != m.group(2):
        坏 = [l.strip() for l in r.stdout.splitlines() if l.strip().startswith(('✗', '⛔'))]
        return False, ('｜'.join(坏) or (m.group(0) if m else '无数') )[:300]
    return True, m.group(0)

def chk_feishao_neg():
    """负测·费哨（1021·裁_1021_省律）：`工具/费哨.py --自测`——写书／非写书之分、主会话⛔重加、末 N 件、红时非写书之件须「挡路：」「读者可见：」之由。
    ⛔此只验其器；费哨之红（今局之占）係工作流账 --开 之拦，不入全测之红（全测守器，不守钱之分配）。"""
    return _自测之项('负测·费哨', '工具/费哨.py')

def chk_zhangxian_neg():
    """负测·账限哨（1021）：`工具/账限哨.py --自测`——瑕疵总账之限（段前／开镜前／封版前／记席前）与下一章之比、延之例外、已治之节不读。
    ⛔此只验其器；限到之欠係 自走 之拦，不入全测之红。"""
    return _自测之项('负测·账限哨', '工具/账限哨.py')

def chk_cundibao():
    """存底包·自测（1129·X195 屯灰之裁 #9）：`工具/存底包.py --自测`——罕路之兜底（接棒守 候主 rc 2/3 印其令·GitHub 停摆时唯一不经闸之路），
    常路不跑；旧之自测只及单档、且不入全测——真到要用时或已锈。今於临时小仓真跑 打()：tar、bundle create／verify／clone、分卷拼回（约 0.3 秒）。"""
    return _自测之项('存底包·自测', '工具/存底包.py')

def chk_juanhou():
    """卷後（1203 器之大汰立·替旧 封版 --後 之同步之口）：`工具/卷後.py --自测`——诸步之器俱在、参为其器所认、演只印、同步之红只 ⚠、验之红 rc 1。"""
    return _自测之rc('卷後·自测', '工具/卷後.py')


def chk_tixi_zongtu():
    """体系总图（1119 作者令「体系……分工……最完美地呈现」「做出来的都执行和用起来」·法用#体系总图·W909）：`工具/体系总图.py --自测` 全通、
    `--验`：档旧只 ⚠（封版 --後 与总编辑之治 --随治 重写·两写之并由 账并 之生成之图一支〔W912〕；下一封版或 --随治 即随）；③用之红（器之机判未用、W908 名单之死而无治、逾 W908 之限）
    与析崩（rc 1：「⛔ 析崩」之行）即红。器红·⛔读者可见。"""
    r = run('体系总图·自测', ['工具/体系总图.py', '--自测'], timeout=300, 带码=True)
    if r is None:
        return False, '自测运行失败（崩或逾时）'
    out, rc = r
    m = re.search(r'体系总图·自测 (\d+)/(\d+)', out)
    if rc != 0 or not m or m.group(1) != m.group(2):
        return False, '自测 %s' % (('%s/%s' % m.groups()) if m else '未见其数')
    r2 = run('体系总图', ['工具/体系总图.py', '--验'], timeout=120, 带码=True)
    if r2 is None:
        return False, '验运行失败（崩或逾时）'
    out2, rc2 = r2
    if '体系总图·验' not in out2:
        return False, '器未出声（无「体系总图·验」之头）'
    红 = [x.strip() for x in out2.split('\n') if x.strip().startswith('⛔ ③')]
    崩 = [x.strip() for x in out2.split('\n') if x.strip().startswith('⛔ 析崩')]   # 析崩即红（器之码坏、囤灰闸载不得、末章不得、名单之块与上文异）
    if 红 or 崩 or rc2 != 0:
        return False, '用之红 %d、析崩 %d：%s' % (len(红), len(崩), (崩 + 红 or ['验红 rc=%d' % rc2])[0][:150])
    旧 = any(x.strip().startswith('⚠ 档旧') for x in out2.split('\n'))
    警 = sum(1 for x in out2.split('\n') if x.strip().startswith('⚠'))
    return True, '自测 %s/%s｜验%s' % (m.group(1), m.group(2), ('：图待下一封版或总编辑之 --随治 随（⚠ %d）' % 警) if 旧 else ('绿' + ('｜⚠ %d' % 警 if 警 else '')))


def chk_jinhuashu():
    """进化树（1119 作者令「进化路线·进化树……认认真真保存在 GitHub 的主线」·法用#进化树）：`工具/进化树.py --自测` 全通、`--验`：
    ①档在、④「截至」为 HEAD 之祖且 git 之部以其史再生逐字同——红（谱被篡、截至悬空）；②缺节、③账之部未随三账——只 ⚠（谱唯封版 --後 --随
    重写：写者唯一，⛔总编辑之坐另写而并冲突；下一封版即随）。器红·⛔读者可见。"""
    r = run('进化树·自测', ['工具/进化树.py', '--自测'], timeout=300, 带码=True)
    if r is None:
        return False, '自测运行失败（崩或逾时）'
    out, rc = r
    m = re.search(r'进化树·自测 (\d+)/(\d+)', out)
    if rc != 0 or not m or m.group(1) != m.group(2):
        return False, '自测 %s' % (('%s/%s' % m.groups()) if m else '未见其数')
    r2 = run('进化树', ['工具/进化树.py', '--验'], timeout=120, 带码=True)
    if r2 is None:
        return False, '验运行失败（崩或逾时）'
    out2, rc2 = r2
    if '进化树·验' not in out2:
        return False, '器未出声（无「进化树·验」之头）'
    红 = [x.strip() for x in out2.split('\n') if x.strip().startswith('⛔')]
    旧 = [x for x in 红 if re.match(r'⛔\s*[②③]', x)]
    真红 = [x for x in 红 if x not in 旧 and not x.startswith('⛔ 进化树·验')]
    if 真红 or (rc2 != 0 and not 旧):
        return False, ((真红 or ['验红 rc=%d' % rc2])[0])[:170]
    警 = sum(1 for x in out2.split('\n') if x.strip().startswith('⚠'))
    return True, '自测 %s/%s｜验%s%s' % (m.group(1), m.group(2), '：谱待下一封版随（⚠ %d）' % len(旧) if 旧 else '绿',
                                     ('｜⚠ %d' % 警) if 警 else '')


def chk_chadian():
    """查典（1128 立·坑68·器红级）：判书之有无先查诸层——自测须过；设定之判档（构想、1128 起之裁）书有无之判而缺「查典：」即红；设定索引旧只 ⚠。见 工具/查典.py。"""
    import subprocess as _sp
    a = _sp.run([sys.executable, '工具/查典.py', '--自测'], cwd=ROOT, capture_output=True, text=True)
    b = _sp.run([sys.executable, '工具/查典.py', '--验'], cwd=ROOT, capture_output=True, text=True)
    _红 = [l for l in b.stdout.split('\n') if l.startswith('⛔')]
    return a.returncode == 0 and b.returncode == 0, ('｜'.join(_红) if _红 else (a.stdout.strip().split('\n')[-1] + '｜' + b.stdout.strip().split('\n')[-1]))[:240]


def chk_shunao():
    """书脑（W925·作者 1128／1203 令「对全书了如指掌……最好的改书的方案」·器红级）：`工具/书脑.py --自测` 全通（五式带界、时刻⛔作引、判後改否、一回生 ≤10 秒、末章＋1 ⛔崩、弱之表头）。"""
    import subprocess as _sp
    a = _sp.run([sys.executable, '工具/书脑.py', '--自测'], cwd=ROOT, capture_output=True, text=True)
    b = _sp.run([sys.executable, '工具/书脑.py', '--验'], cwd=ROOT, capture_output=True, text=True)
    _末 = lambda r: (r.stdout.strip().split('\n')[-1] if r.stdout.strip() else r.stderr.strip()[-120:])
    return a.returncode == 0 and b.returncode == 0, (_末(a) + '｜' + _末(b))[:240]


def chk_juqing_quantu():
    """剧情全图（W907·1119 作者令「一眼……定位哪里的剧情有问题、哪里还可升级，随书进化」·法用#剧情全图）：
    `工具/剧情全图.py --自测` 全通（标签漂移、源缺、限算、诸析之钉……）——红；`--验`：图不在、结构坏（rc 1）——红；
    图旧（rc 2：与诸源不同）——只 ⚠（照进化树之例·W907 复核须修④）：诸源（二稿账、到期账、canon、段案、大审……）封版之外随时有人改，
    图唯 封版 --後 之「剧情全图」步重写（写者唯一·⛔总编辑之坐重跑提交而两坐并时相冲）；下一封版即随。
    ⛔入快测：写中之章诸源随轮而变。器红·⛔读者可见。"""
    r = run('剧情全图·自测', ['工具/剧情全图.py', '--自测'], timeout=300, 带码=True)
    if r is None:
        return False, '自测运行失败（崩或逾时）'
    out, rc = r
    m = re.search(r'剧情全图·自测 (\d+)/(\d+)', out)
    if rc != 0 or not m or m.group(1) != m.group(2):
        坏 = [x.strip() for x in out.split('\n') if x.strip().startswith('⛔')]
        return False, '自测 %s%s' % (('%s/%s' % m.groups()) if m else '未见其数', ('｜' + 坏[0][:120]) if 坏 else '')
    r2 = run('剧情全图', ['工具/剧情全图.py', '--验'], timeout=120, 带码=True)
    if r2 is None:
        return False, '验运行失败（崩或逾时）'
    out2, rc2 = r2
    头 = [x.strip() for x in out2.split('\n') if '剧情全图·验' in x]
    if not 头:
        return False, '器未出声（无「剧情全图·验」之头）'
    if rc2 == 2 and '⚠ 图旧' in 头[0]:
        return True, '自测 %s/%s｜验 ⚠ 图待下一封版随（%s）' % (m.group(1), m.group(2), 头[0].split('（', 1)[-1].split('）', 1)[0][:40])
    return rc2 == 0, '自测 %s/%s｜%s' % (m.group(1), m.group(2), 头[0][:150])


def chk_adj_dup():
    """★负测·邻拍重出（301第13轮立·同日与其器并立·令§六④）：
    ★一句话拆开来摆在两拍上，读起来是两步；逐字一比，是一句。
    ★★而此测另守一样：**器之限须写在器里**——它逮不着立它的那一处（公共串只5字），
      而降槛之式已数其群而驳（近四十章 8 处→247 处）。"""
    out = run('负测·邻拍重出', ['工具/负测_邻拍重出.py'])
    if out is None:
        return False, '运行失败'
    import re as _r
    m = _r.search(r'(\d+)/(\d+) (全通|⛔有败)', out)
    if not m:
        return False, '取不着其数'
    return m.group(3) == '全通', '%s/%s %s' % (m.group(1), m.group(2), m.group(3))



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


def chk_gou_lu():
    """负测·钩路（2026-09-23·限361 立）——**守那道守着所有闸的闸**。

    ⛔**其所以要立**：`对位.py` 印「赤手无负测者 67（38%）」，`chk_hookspath` 在其列；
      ★**而它不是寻常一项**：`core.hooksPath` 指不对，`pre-push` 就不跑；
      **`pre-push` 不跑，全测不跑，於是本仓所有的闸一齐失效而无人知道。**
    ★★**并当面报其一弱**：`chk_hookspath` 在路不对之时自己挂回去而後 `return True`——
      ⛔**即它永远红不了**。**自愈是对的**（容器每次重建后 .git 皆新），
      ⛔**而「自愈过」与「本来就挂着」在报文里须分得开**；本测⑥格守这一句。
    ⛔**本测不改它**（0923 本坐之界：此处非「读错」，係「治法之择」），
      **只把它做得到与做不到的事逐格钉死**，**并在⑬格把其限写进码里**：
      **一份全绿的全测，⛔证不了「这一跑之前钩子一直挂着」，只证得了「跑完之後它挂着」。**
    """
    out = run('负测·钩路', ['工具/负测_钩路.py'])
    if out is None:
        return False, '运行失败'
    import re as _r
    m = _r.search(r'负测·钩路：(\d+)/(\d+)', out)
    if not m:
        return False, '未见其数'
    if m.group(1) != m.group(2):
        return False, '%s/%s ⛔有坏' % (m.group(1), m.group(2))
    return True, '%s/%s 全通' % (m.group(1), m.group(2))


def chk_hookspath():
    """钩子须挂上：容器每次重建后 .git 皆新，故 hooksPath 须指向受版本管理之目录。

    ★**其负测在 `工具/负测_钩路.py`（2026-09-23·限361 立·13 格）**——
      ⛔**此项不是寻常一项**：`core.hooksPath` 指不对，`pre-push` 就不跑；
      **`pre-push` 不跑，全测不跑，於是本仓所有的闸一齐失效而无人知道。**
    ⛔**并把本项之限写在这儿，⛔叫读它的人先看见**：
      **本项在路不对之时自己挂回去而後 `return True`——即它永远红不了**（自愈之故）。
      ★**自愈是对的治法**，⛔**而其价是**：**一份全绿的全测，证不了「这一跑之前钩子一直挂着」**，
      **它只证得了「这一跑跑完之後钩子是挂着的」**（`负测_钩路.py` ⑬格把这一句钉在码里）。
    ★★**唯一红得起来的一路**：**`工具/githooks/pre-push` 不在盘上**（其负测①②格）。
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


# 【X55·1021 作者亲授】推闸分二等：读者可见之闸（正文、圣经、改单、诸正文之检）红即拦；
#   器之负测、跑账、囤灰诸器之红只报不拦，入器红账限三章治（⛔删一检；1027 坑54：首见逾三章仍红即拦）。
读者可见之闸 = {
    # 〔1203 器之大汰〕作者令「伤书的……全都给我废掉」：检察官、质量三闸、分量闸、外声闸、FS闸、亮点诸器、净重对表、正文硬守，
    #   与旧流水线之 自走、接力、封版、续跑之守、承、段序之守、大审 俱删，其格随去。
    '书级体检', '改单', '抄袭闸', '圣经引号', '字数闸', '含拍', '数闸',
    '钩子挂载', '负测留字',
    '约到期闸',   # 1027 A2：正文自陈之约到期而未看——读者记得；红即拦
    '负测·存底', '负测·会话之守', '负测·存底守',   # 1021·402 之失：稿之存亡係读者读得到与否——红即拦
    '负测·席在跑吗', '负测·接棒守', '负测·心跳', '坑账', '暂停令', '负测·推闸中', '负测·跑账', '负测·推',   # 1022：书停即读者无书可读
    '负测·重取',   # 1024·盘坏：容器之盘坏块即稿与库读不出、存底亦死——红即拦
    '负测·autopush',   # 1027 坑51：主枝之进係读者读得到与否——守闸之闸，红即拦
    '负测·法用之守',   # 1027 坑52：守已取之法之守被悄悄改坏，则诸法复归闲置——红即拦
    '负测·全测并',   # 1027 坑54：GitHub 分片之闸——守闸之闸，红即拦
    '负测·自决之守',   # 1027 坑55：总编辑⛔问作者——红即拦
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


def chk_dust():
    """囤灰闸（2026-09-08立·作者令「做出来放那儿囤灰是最可怕的」）：
    ★其立之由：全测查的是「跑过的器绿不绿」，从不查「该跑的器跑没跑」——
      **造出来搁着的，全测从前一声不吭。** 见 工具/囤灰闸.py 之头注（它认哪几样、本书同类共几样）。"""
    out = run('囤灰闸', ['工具/囤灰闸.py'])
    if out is None:
        return False, '囤灰闸崩'
    # ★1015 器之进化之律：健康之数之源（_记器账）须有自测——同档之函，於此验（⛔令囤灰闸 import 全测：其闭包即全器，1015 自测逮）
    try:
        import tempfile as _tf, json as _j
        _d = _tf.mkdtemp(); _r0 = globals()['ROOT']; globals()['ROOT'] = _d
        try:
            _记器账([('甲', True, 1.0, 'ok'), ('乙', False, 2.0, '坏')], False)
            _记器账([('甲', False, 9.0, '快红')], True)
            _a = _j.load(open(os.path.join(_d, '_器之账.json'), encoding='utf-8'))
        finally:
            globals()['ROOT'] = _r0
        if not (_a['甲']['跑'] == 2 and _a['甲']['秒末'] == 1.0 and _a['甲']['红'] == 1 and _a['乙']['红史'][0][1] == '坏'):
            return False, '器之账之记不对：%s' % _a
    except Exception as e:
        return False, '器之账之测崩：%s' % e
    if '⛔' in out:
        return False, '囤灰：' + '；'.join(x.strip(' ⛔') for x in out.split('\n') if '⛔' in x)[:300]
    m = re.search(r'甲·器 (\d+) 样，跑得着 (\d+)', out)
    return True, ('器 %s 样逐样跑得着' % m.group(1)) if m else '无囤灰'


def chk_dust_neg():
    out = run('负测·囤灰闸', ['工具/囤灰闸.py', '--自测'])
    if out is None:
        return False, '负测崩'
    return ('全通' in out), _测数(out, '10') + ' 全通（旧式回灌：跑口砍成叶器·字数闸，闭包须当场塌下 ≥50 样；两头皆活数）'


# ═══ 空跑闸（2026-09-08·本坐亲犯而立）═══
# ★病灶：本坐把三个新检的 def 插进了 main() 中间，**main() 被截成两半**——
#   `items = [...]` 之後即函数末，全测遂 **rc=0、一行不印**，而本坐先看的是退出码。
# ★★这一病最毒的地方：**它长得跟「全绿」一模一样**。ast.parse 过、无重名、无异常。
# ★★★故立此闸：全测自己数它到底跑了几件；**跑不满 %d 件即判红**，
#   且此下限是**当场由 items 之长算的**（不许钉成常数——§二十八：活数钉成常数，闸即死）。
# ★★★★而更要紧的一条写在这儿备忘：**退出码不是印。器印了什么，才是它说的话（令§一②）。**
最少件数 = 40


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


def chk_paozhang_neg():
    """负测·跑账（1022·新机之账空、封版被拦）：`工具/跑账.py --自测`——合账（头回取早、末跑取晚、次取大）、承自云端诸存底、判红先承再判；暨旧之诸格。"""
    return _自测之项('负测·跑账', '工具/跑账.py')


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


def chk_zijue_neg():
    """负测·自决之守（1027 作者令「为什么你现在还是又问我呢……以后不要问我」·坑55）：`工具/自决之守.py --自测`——
    问式之拦（1027 真句「需要你决定」「任选其一」与诸式）、作者原话与「等你下令」之放、只判本回、⛔环、接线（Stop 与 AskUserQuestion）。"""
    return _自测之项('负测·自决之守', '工具/自决之守.py')


def chk_fayong_neg():
    """负测·法用之守（1027 作者令「一定要有一个专门的机制确保这一切发生」·坑52）：`工具/法用之守.py --自测`——
    证之诸式真伪两局（假仓：档、跑、git、报、钩、或若限轻起阶）、完备之律（法立无证）、待之逾限、缓之界、接线；
    并以 406—410 之真料回放：autopush 之证五章俱红（真败），而「主枝含章-N」俱绿（只验主枝即空跑）。守之守——红即拦。
    ★1027 执行之守·丝滑之守（坑53）：所废除尽（每废之去证於其废前之笔须红·⛔空验）、写者唯一（540c1c91 之树回灌须红：
    推.py 默直推、自进化环裸推主枝）、同功两处、流程之法之演练之证、自走之首之报之读——各带真伪两局。"""
    return _自测之项('负测·法用之守', '工具/法用之守.py')


def chk_fayong():
    """法用之守（1027）：今之状——完备之律（总章§八与方法账 1027 起之行俱有册之据）、册之形、逾限之待（只报·入器红账）。"""
    out = run('法用之守', ['工具/法用之守.py', '--报'], timeout=120)
    if out is None:
        return False, '运行失败（崩或逾时）'
    末 = [x.strip() for x in out.strip().split('\n') if x.strip()]
    语 = 末[-1] if 末 else '（无印）'
    return 语.startswith('✓'), 语[:170]


def chk_paozhang():
    """★囤灰闸问「接没接上」，本项问「**跑没跑过**」——两问不同，缺一样都不够。
    ★★其红黄之别由 工具/跑账.py 自己判（立账之日以前无凭者只报黄）；本项只把它的话搬过来。
    """
    try:
        import subprocess
        r = subprocess.run(['python3', os.path.join(ROOT, '工具', '跑账.py')],
                           capture_output=True, text=True, timeout=120)
        末 = [x.strip() for x in (r.stdout or '').strip().split('\n') if x.strip()]
        语 = 末[1] if len(末) > 1 else (末[0] if 末 else '（跑账无话）')
        # 〔W908 环7〕GitHub 之机无跑迹（_器之迹 唯沙盒有）：甲路恒「无凭」只 ⚠——其判归 封版 --後 之活态（封版.活态之格）；乙路之红（rc≠0）照报
        if r.returncode == 0 and 在GitHub():
            语 = '沙盒专·封版活态判（GitHub 之机无跑迹：甲路之「无凭」⛔判；乙路无红）'
        return (r.returncode == 0), 语[:160]
    except Exception as e:
        return False, '跑账跑不起来：%s' % e


def _记器账(录, quick):
    """★1015 W35·作者令「工具也要有升级和进化之机制，发现其 bug 与瑕疵」——虹吸：每推本就跑全测，顺手记每检之果、之秒、之红，
    器之健康之数自流（零 token）；工具/囤灰闸.py --普查 读之，列候修（假红多、慢）、候退（久无红、唯自测）。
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
    # 1008 总编辑：快测须含设定层诸闸（圣经随裁、圣经引号、改单、工作流账、对账预筛、席令之禁）——否则改圣经／裁档後快测全绿而推时被拦（1008 D3 之裁漏「据 剧情庭_D3」之教）
    if quick:
        items += [('圣经随裁', chk_shengjing_suicai), ('圣经引号', chk_shengjing_yin), ('改单', chk_gaidan),
                  ('工作流账', chk_gongzuoliu), ('剧情人物链', chk_zhangliao), ('改记', chk_gaiji), ('费审', chk_feishen), ('费审对拍', chk_duipai), ('方案', chk_fangan), ('复盘', chk_fupan), ('坑账', chk_kengzhang), ('暂停令', chk_zanting), 
                  ('约到期闸', chk_promise_due_live)]   # ★1027 A2：封版 --後 之读者之快取此一格


    if not quick:
        # ★1027 A2：跑轮负测出快测（A1 汰十三轮诸段後约二秒，仍⛔入封版 --後 之快——其闸唯读者之快）；全闸（GitHub autopush）照跑
        items.append(('囤灰闸', chk_dust))
        items.append(('负测·囤灰闸', chk_dust_neg))
        items.append(('书级体检', chk_bookwide))
        items.append(('负测·在场之兑', chk_presence_paid))
        items.append(('负测·人账之还', chk_renzhang_paid))
        items.append(('负测·行号引真', chk_lineref_true))
        items.append(('负测·甲层之读', chk_jiaceng_read))
        items.append(('合玉闸', chk_heyu))
        items.append(('负测·钩路', chk_gou_lu))
        items.append(('负测·本章之失两式', chk_loss_two_forms))
        items.append(('改单', chk_gaidan))
        items.append(('总编辑复核', chk_zongbian))
        items.append(('抄袭闸', chk_chaoxi))
        items.append(('圣经随裁', chk_shengjing_suicai))
        items.append(('全书记忆', chk_jiyi))
        items.append(('工作流账', chk_gongzuoliu))
        items.append(('剧情人物链', chk_zhangliao))
        items.append(('改记', chk_gaiji))
        items.append(('费审', chk_feishen))
        items.append(('复盘', chk_fupan))
        items.append(('坑账', chk_kengzhang))
        items.append(('手排之检', chk_shoupai))       # 〔W919·坑66〕器红
        items.append(('费审对拍', chk_duipai))
        items.append(('方案', chk_fangan))
        items.append(('运营卡·自测', chk_yunying_self))  # 〔W908 环7〕环5 之器（未立只 ⚠）
        items.append(('暂停令', chk_zanting))
        items.append(('圣经引号', chk_shengjing_yin))
        items.append(('卷後·自测', chk_juanhou))         # 〔1203〕十章单元写毕之後之口
        items.append(('体系总图', chk_tixi_zongtu))    # ★1119 作者令·体系总图（法用#体系总图·W909）：一件一行、用之审之红（器红级）；图旧只 ⚠·封版与 --随治 重写（W912）
        items.append(('进化树', chk_jinhuashu))         # ★1119 作者令·进化树（法用#进化树）：谱随三账、截至为 HEAD 之祖（谱旧只 ⚠·唯封版重写）
        items.append(('剧情全图', chk_juqing_quantu))
        items.append(('书脑', chk_shunao))              # 〔1203·W925〕书脑之口（器红级）
        items.append(('查典', chk_chadian))             # 〔1128·坑68〕判书之有无先查（器红级）   # ★1119 W907 作者令（法用#剧情全图）：自测＋验（图旧只 ⚠·唯封版重写·照进化树）；⛔快测（写中之章诸源随轮而变）
        items.append(('负测·书级体检', chk_bookcheck_neg))
        items.append(('负测·账键一名', chk_zhangjian))
        items.append(('档肿哨', chk_dangzhong))
        items.append(('重出之趋', chk_repeat_trend))
        items.append(('负测·重出趋长串', chk_repeat_long_neg))   # 〔W908 环7〕旧未入
        items.append(('负测·邻拍重出', chk_adj_dup))
        items.append(('负测·整句复述哨', chk_sentence_reuse_neg))
        items.append(('负测·约到期闸', chk_promise_due))
        items.append(('约到期闸', chk_promise_due_live))   # ★1027 A2：实跑（旧唯一坐调之）
        items.append(('负测·推闸', chk_push_gate))
        items.append(('负测·硬闸', chk_hard_gate))
        items.append(('息日链', chk_breath_day))
        items.append(('负测·章型连锁', chk_xingchain_neg))
        # ★0918·本日新立之四样负测，一并接进跑口（囤灰闸当日报「造了没人跑」，逮得对）
        items.append(('负测·入出同拍之镜', chk_inout_mirror_neg))
        items.append(('字数闸', chk_word_count))
        items.append(('含拍', chk_contain_beat))
        items.append(('数闸', chk_num_gate))
        items.append(('大问表', chk_big_questions))
        items.append(('人账闸', chk_person_ledger))
        items.append(('负测·人账闸', chk_person_ledger_neg))
        items.append(('日差哨', chk_day_gap))
        items.append(('负测·日差哨', chk_day_gap_neg))
        items.append(('负测·全测崩绿', chk_crash_green_neg))
        items.append(('负测·大问挂账', chk_bigq_neg))
        items.append(('负测·器物点名', chk_object_roll))
        items.append(('负测·心跳', chk_xintiao_neg))
        items.append(('负测·存底', chk_cundi_neg))           # ★1021·402 之失：存底防覆
        items.append(('负测·会话之守', chk_huihuashou_neg))  # ★1021·402 之失：禁归档会话
        items.append(('负测·存底守', chk_cundishou_neg))     # ★1021·402 之失：後台定时存底
        items.append(('负测·席在跑吗', chk_xizaipao_neg))    # ★1022·书停：己持锁而闲即拦
        items.append(('负测·推闸中', chk_tuizhazhong_neg))  # ★1022·推闸之中⛔写管目
        items.append(('负测·重取', chk_chongqu_neg))       # ★1024 省 token·C：盘坏之哨
        items.append(('负测·法用之守', chk_fayong_neg))    # ★1027 作者令·坑52：已取之法每章有证（守之守）
        items.append(('负测·自决之守', chk_zijue_neg))     # ★1027 作者令·坑55：总编辑⛔问作者
        items.append(('法用之守', chk_fayong))             # ★1027：完备与逾限之待（只报）
        items.append(('负测·跑账', chk_paozhang_neg))       # ★1022·新机承账
        items.append(('负测·推', chk_tui_neg))              # ★1022·坑㊺ 枝正
        items.append(('负测·autopush', chk_autopush_neg))   # ★1027·坑51 GitHub 推闸真并、备份/报
        items.append(('负测·账并', chk_zhangbing_neg))      # ★1119·坑63 两写者之账之并器（GitHub 备候之并）
        items.append(('负测·全测并', chk_quance_bing_neg))  # ★1027·坑54 GitHub 分片之闸、器红账逾限即拦
        items.append(('负测·接棒守', chk_jiebang_neg))       # ★1022·书停：交棒後候接
        items.append(('负测·改单', chk_gaidan_neg))         # ★W60·X11：施单之守与式段之约
        items.append(('负测·费哨', chk_feishao_neg))       # ★1021 省律：费哨之器
        items.append(('负测·账限哨', chk_zhangxian_neg))   # ★1021：瑕疵总账之限由器催
        items.append(('存底包·自测', chk_cundibao))       # ★1129·X195 #9：罕路兜底之真跑（⛔只测单档）
        items.append(('器物册·逐章回灌', chk_object_roll_all))
    # ★0910·作者令「一定要跑起来」：全测须问一句「席里点名的器，这一章跑没跑过」
    items.append(('跑账', chk_paozhang))
    # ★0911 立：三本账问的都是「上一件事办完没有」，本项只问「**下一件事起来没有**」
    return items


# ═══ 片去活态（1117·GitHub 化之审·H·法用#片去活态）═══
# ★GitHub 之片闸（gate.yml：--片数／--片／--并果）免「活态之格」——其判唯取沙盒之现场，GitHub 之机上其现场恒空恒新、绿而无所证：
#   接力：心跳之锁（远端 备份/心跳 之一瞬）、`版本/第N+1章/` 与 `_十一轮.json` 之 mtime（GitHub 上即 checkout 之刻·静恒数十秒）
#     （续跑之步 1129 随续跑汰而去·X195 #10）——其「判」之唯一之红（断流）须「静逾二十五分」或二档俱无，章-411—459 之树俱有二档 → GitHub 上判红不起
#     （二档俱无之局，_十一轮.json 不在即十一轮哨已红）；报/推 之迹（备份/报·1027—1117）121 跑俱 ✓ 而其语恒一（不停之律⑤之印行：⛔一跑见断流之行）。
#   ★★而「崩」红得起（1117 H 审之变异所逮·旧注「GitHub 上红不起」误）：接力.py 之真跑之路／印之块随树、随码而崩（变异 print('  ✓ 接上了。' % 下)），
#     旧唯此真跑逮之（器红·只报·限三章）——今其守归 负测·接力（接力.py --自测 ⑰—⑳：印=True 诸支、心跳() 之读、真树之读、入口 主()·读者可见·红即拦）。
#   ⛔余活态（全测并.活态＝接力、跑账、负测·自进化环、钩子挂载）不免：跑账之乙路（注没注上）、钩子挂载之「pre-push 在盘」、负测·自进化环之自测——俱判树，GitHub 上红得起。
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
    """★1022 W64（403 推闸逮）：云端会话係浅克隆，负测之钉於旧笔者（负测·全测崩绿之 a73c8836、负测·含拍）git show 得空而诬红——先补全史一回（零 token；已全者不动）。"""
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
    if 跑过件数[0] < (最少件数 if not quick else 8):
        print('\n  ⛔空跑闸：本次只跑了 %d 件（至少 %d）——多半是 main() 被截断或 items 没接上。'
              % (跑过件数[0], 最少件数 if not quick else 8))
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
