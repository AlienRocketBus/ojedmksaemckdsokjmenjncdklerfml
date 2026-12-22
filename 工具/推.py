#!/usr/bin/env python3
"""推（1007 立；1027 坑51 改·默交 GitHub）——推送之唯一入口：一把锁、不排队、不空转、推到底。

为何立：1007 我写了「等前一次推送结束再推」之排队脚本，用 `pgrep -f "git push"` 判「有无推送在跑」，
而排队脚本自己的命令行里就含这几个字——它把自己认成「还有推送在跑」，两个脚本互等，空转一个多小时一次没推。
（教训见 `设定/教训_D6_方法之僵.md` 附「推送之锁」。）

1027 之改（坑51·404—410 一章之树三跑闸、autopush 恒输於 non-fast-forward）：旧默直推主枝，本地 pre-push 跑全测并（四百至一千二百秒），
  GitHub autopush 於同一树又跑二回——沙盒先推进主枝，GitHub 之推遂被拒。今**默交 GitHub**：推 HEAD 於 `治-<sha12>`（暂存之枝，pre-push 免闸），
  GitHub 之机分片而闸（gate.yml·一候之树一闸，1027 坑54）、过即并入主枝、果入 `备份/报`（工具/推报.py）；会话 `--候 <sha>` 零 token 候（每分至多一取、限九十分；
  红／拒／败即早返其红）；成即本地快进。`--直` 係旧法（直推主枝、本地全闸），只作兜底：报「拒」（改 .github/workflows，
  GITHUB_TOKEN 推不得）或 GitHub 停摆。

本器之法：
  ① **用文件锁（fcntl.flock，`.git/推.lock`）判「有无推送在跑」**——锁随进程生死，进程一死锁即放；
     ⛔再用 pgrep／ps 去猜进程名（会认错自己）。
  ② 锁被占 → **不排队、不等待**：只在 `.git/推.待` 记一笔「又有新提交要推」，立即返回。
  ③ 持锁者推完一次，若见 `.git/推.待`（直推：或本地仍超前远端）→ **再交／再推一次**（至多 5 回）。
  ④ 推送被全测拦（失败）→ **不重试、不循环**，印出红的那几项，返回非零——治红是人的事，⛔空转。
  ⑥ 主环等推：`python3 工具/推.py --等`（阻塞取一回锁，推毕即返；⛔pgrep／sleep 轮询——坑⑮）。
  ⑤ 每次推前先跳心跳（防「接力」误红）、枝正、速检、先存底（1008：存底环受两时之限与容器重启而死，存底枝旧则推闸之活态之检红）、
     装两写者之账之并器（1119 治6·`工具/账并.py --装`·幂等）；全程记 `.git/推.log`。
  ⑦ `--候 <sha>`：⛔pgrep、⛔sleep 环之手候——一进程阻塞：每回一取（主枝与 备份/报 同取，至多每分一回），主枝含 sha 即快进返 0；
     报（同 sha）为红／拒／败即印其红返 3；逾限返 2（GitHub 或停摆 → `--直`）。
  ⑧ （1117·法用#停钩空转）交成即本地泊於「治-<sha12>」（推报.泊：平台 Stop 钩以 origin/<当前枝> 量未推，泊後 0、⛔每回合空转）；
     `--候` 之快进、枝正 俱先归主枝；泊不成即照旧（其钩照报）。
  ⑨ （W908 环6·裁五·纸证之棘轮之拦处）交 治-* 前跑 `法用之守 --纸证`：数＞底、本推改其源（法用册、常令、总章）、⛔含封版之笔、
     且本推增其数（HEAD 之树之数 ＞ max(底, 分叉点之树之数)·`--纸证 --于 <版>`）→ rc 3 ⛔交——拦总编辑之纸；`--强` 越之而记（.git/推.log）。
     余俱只印（⛔拦写书）：未改其源、含「封版#N」之笔（写书之坐之推：章之纸由章封 ⚠）、逾底係前推所遗（本推未增）、底未立、算不得。
  ⑩ （W912 环2②·图之闸·方法一变图即随）纸证之闸之後：本坐＝接棒守.总编辑（照 心跳.坐 取号），本推（与 origin/<主枝> 分叉以来）改
     工具/*.py、工具/席/*.js、.github/workflows/*、设定/法用册.json，而 `体系总图.py --验` 印「⚠ 档旧」（或盘上之图已重画而未提交）
     → rc 3 ⛔交、印「先 python3 工具/体系总图.py --随治 而并交」；`--强` 越之而记。他坐（写书之坐）、含封版之笔（章-N）、未改其源者俱放（⛔增写书之坐一字）。
     〔W921 环3〕兼验：执行清单入库之栏旧（--验 印「⚠ 执行清单 旧／不在」）或未提交、本推新添之法／待缺「等」、新添之器／席／流 ⓪未归
     （负测随主、工具/_*.py 库免）→ 同 rc 3（同律：只拦总编辑之坐；⛔令每器一法）。
  ⑪ （X195·1129 #12·窗界之棘轮·照纸证之闸之式）图之闸之後：本坐＝接棒守.总编辑、本推改 工具/*.py 或 设定/窗界账.md，
     而 `窗界哨.py --于 <分叉点>／--于 HEAD --键` 之未答之窗（键＝档＋其界＋其长＋同形第几处·⛔行号）本推有所增 → rc 3 ⛔交，
     须当场於 设定/窗界账.md 答之（✅ 判对带由）或改其窗；`--强` 越之而记。他坐、章-N 之枝、未改其源、未增 → 放；
     含「封版#N」之笔（章封·W908 裁八 ⛔拦封）、分叉点不得、逾二十秒、算不得 → 只 ⚠（⛔拦）。

用法：
  python3 工具/推.py                  # 交 GitHub：推 治-<sha12>（後台跑亦可）→ 印候之令｜rc 3：纸证之闸、图之闸或窗界之棘轮 ⛔交
  python3 工具/推.py --强             # 同上，纸证逾底、图旧、增未答之窗亦交（越而记 .git/推.log）
  python3 工具/推.py --候 <sha> [分]  # 零 token 候（run_in_background）：0 主枝已含（已快进）｜3 报红／拒／败｜2 逾限（默九十分）
  python3 工具/推.py --直             # 兜底：直推主枝（本地 pre-push 全闸）——只於报「拒」或 GitHub 停摆
  python3 工具/推.py --状             # 有无推送在跑、本地超前几笔
  python3 工具/推.py --等             # 阻塞取一回锁（推者一放即返）
  python3 工具/推.py --自测
⛔ZM_SKIP_HOOK、⛔--no-verify：本器只调普通 `git push`；治枝之免闸係钩自判（工具/githooks/pre-push），主枝照闸。
"""
import os as _o, sys as _s
_s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__)))
try:
    import _账
except Exception:
    pass
import os, sys, fcntl, subprocess, time, tempfile, glob, json, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
枝 = 'claude/the-novel-review-4dtuit'
re_号 = re.compile(r'[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}')


def _git目录(root):
    """`.git` 之目录（锁、记、待之所）。★1117：git worktree（工作流之席之隔离工作区）之 `.git` 是档（`gitdir: <真目录>`）——
    取其真目录（旧径 open 即 NotADirectoryError 而崩，席遂交不得）；主工作区之 `.git` 是目录，照旧。"""
    g = os.path.join(root, '.git')
    if os.path.isfile(g):
        try:
            s = open(g, encoding='utf-8').read().strip()
        except OSError:
            return g
        if s.startswith('gitdir:'):
            p = s[len('gitdir:'):].strip()
            return p if os.path.isabs(p) else os.path.normpath(os.path.join(root, p))
    return g


def 在工作树(root=ROOT):
    """★1117：root 是 git worktree（`.git` 是档）否——主枝检出於主工作区，此处⛔挪主枝（git ≥2.43 拒；旧 git 则改他工作区之枝而不动其档）。"""
    return os.path.isfile(os.path.join(root, '.git'))


def _跑(args, root=ROOT, **kw):
    return subprocess.run(args, cwd=root, capture_output=True, text=True, **kw)


def 超前(root=ROOT):
    _跑(['git', 'fetch', '-q', 'origin', 枝], root)
    r = _跑(['git', 'rev-list', '--count', 'origin/%s..HEAD' % 枝], root)
    try:
        return int(r.stdout.strip())
    except ValueError:
        return -1


def 心跳章(root=ROOT):
    """心跳照现挂之章重跳（⛔写死章号：写到 380 以後仍跳 379 即错）。读不到则不跳之章以 0 记。"""
    try:
        import json
        return int(json.load(open(os.path.join(root, '_心跳.json'), encoding='utf-8'))['章'])
    except Exception:
        return 0     # ★1013：旧回 379（与头注「以 0 记」相违）——封版撤锁後每推一回即凭空跳一个「379 之席在跑」，自走判候、派章之链断四十五分


def 取锁(root=ROOT):
    """→ 文件对象（持锁）或 None（已有人持锁）。"""
    f = open(os.path.join(_git目录(root), '推.lock'), 'w')
    try:
        fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
        return f
    except BlockingIOError:
        f.close()
        return None


def 等(root=ROOT, 限=3600):
    """★1009 坑⑮：主环等推送，⛔以 pgrep／sleep 环轮询（汉字名认不着、每回重发整个上下文）——
    只阻塞取一回锁：推者一放即返，印 `.git/推.log` 末数行与未推之数。"""
    import signal
    f = open(os.path.join(_git目录(root), '推.lock'), 'w')
    signal.signal(signal.SIGALRM, lambda *_: (_ for _ in ()).throw(TimeoutError()))
    signal.alarm(限)
    try:
        fcntl.flock(f, fcntl.LOCK_EX)
    except TimeoutError:
        print('⛔ 等了 %d 秒推者仍持锁' % 限); return False
    finally:
        signal.alarm(0)
    fcntl.flock(f, fcntl.LOCK_UN); f.close()
    lp = os.path.join(_git目录(root), '推.log')
    if os.path.exists(lp):
        print(''.join(open(lp, encoding='utf-8').readlines()[-4:]).rstrip())
    return True


def _记(root, s):
    with open(os.path.join(_git目录(root), '推.log'), 'a', encoding='utf-8') as f:
        f.write(time.strftime('%m-%d %H:%M:%S ') + s + '\n')


速检之器 = [('改单', ['改单.py', '--查']), ('工作流账', ['工作流账.py', '--查']), ('复盘', ['复盘.py', '--验']),
          ('方法坑账', ['方法坑账.py', '--验']), ('剧情庭之关', ['剧情庭之关.py']),
          ('法用之废', ['法用之守.py', '--废']),   # ★1027 治-a5d6c101 实踩：新废之去证空验（废前之树亦不红）唯 GitHub 之闸逮（十余分）——四秒先跑
          ('法用之守', ['法用之守.py', '--报', '--无图']),
          # 〔1202 坑74〕改已封之正文（改单）而未跑随改之器即推——G1202-03 补 502:33 一句，推闸九红（阅读器、净重、全书记忆、圣经引号）唯 GitHub 之闸逮（十余分）；四器俱数秒，先跑
          ('净重对表', ['净重对表.py']), ('全书记忆', ['全书记忆.py']), ('圣经引号', ['圣经引号.py', '--静']),
          ('阅读器', ['同步全本阅读器.py', '--check'])]   # ★1103 治-51874fd04c4a 实踩：常令新行缺「法用#」（完备 ⛔·令无证）速检不跑 --报，唯 GitHub 之闸逮——七秒先跑


覆写之界 = 0.8          # 坑⑱：已入 git 之档一推删其八成以上之行而换新者
覆写之小 = 30           # 原档不足三十行者⛔判（小档之整改常事·⛔误拦）
覆写之域 = ('工具/', '设定/', '.claude/', '.github/')
覆写之免 = ('设定/全书记忆/', '阅读器/')     # 器生之档（同步、重生）⛔判   # 〔1129·X195 #36〕进化链之档删、去其名


def 覆写之检(root=ROOT, 基=None):
    """★1027 坑⑱（#41·旧计「pre-commit 添整份覆写之检」——今 pre-push 免暂存之推，并入速检）：
    自 origin/<主枝> 与 HEAD 之分叉点以来，已入 git 之档（工具、设定、.claude、.github、仓根之 .md）删行 ≥ 八成、增行 ≥ 删行之半，
    而其间诸提交之说明无「覆写：」→ 红（立新器不先查同名、整份覆了旧器）。取不到基（新机未取）⛔判。→ [红之行]"""
    基 = 基 or 'refs/remotes/origin/' + 枝
    mb = _跑(['git', 'merge-base', 基, 'HEAD'], root).stdout.strip()
    if not mb:
        return []
    说 = _跑(['git', 'log', '--format=%B', mb + '..HEAD'], root).stdout
    if '覆写：' in 说 or '覆写:' in 说:
        return []
    出 = []
    for l in _跑(['git', '-c', 'core.quotepath=off', 'diff', '--numstat', mb, 'HEAD'], root).stdout.split('\n'):
        p = l.split('\t')
        if len(p) != 3 or not p[0].isdigit() or not p[1].isdigit():
            continue
        增, 删, 路 = int(p[0]), int(p[1]), p[2]
        if not (路.startswith(覆写之域) or ('/' not in 路 and 路.endswith('.md'))) or 路.startswith(覆写之免):
            continue
        r = _跑(['git', 'cat-file', '-p', '%s:%s' % (mb, 路)], root)
        if r.returncode != 0:
            continue                                   # 新档（基无之）⛔判
        原 = r.stdout.count('\n')
        if 原 >= 覆写之小 and 删 >= 覆写之界 * 原 and 增 >= 删 / 2:
            出.append('%s（原 %d 行，删 %d、增 %d）' % (路, 原, 删, 增))
    if 出:
        return ['  ✗ 覆写之检（坑⑱）：%s——整份覆了旧档？先 git ls-files 查同名、复原後改名；确要覆写者，提交说明写「覆写：<由>」' % '；'.join(出)[:300]]
    return []


def 章坐之推(名们):
    """〔X174〕diff --name-only 之文 → 章坐之推否：带 版本/第N章/ 之档（_器之迹.md 活迹之档除——总编辑之推亦带之，⛔作章坐之证）。"""
    return any(re.match(r'版本/第\d+章/', x) and not x.endswith('/_器之迹.md') for x in (名们 or '').splitlines())


def 手排之检(root=ROOT, 基=None):
    """〔W919·坑66〕本推（与 origin/<主枝> 分叉以来）把手排之 JSON 账整写 → 红（见 工具/_手排.py）。取不到基 ⛔判。
    〔W919 落地之查·病十〕新拦崩只 ⚠：器崩（import 不得、git 异）即印 ⚠ 而返 []——⛔落 速检 之「判不出」之红（拦治枝之推）。"""
    try:
        import _手排
        基 = 基 or 'refs/remotes/origin/' + 枝
        mb = _跑(['git', 'merge-base', 基, 'HEAD'], root).stdout.strip()
        出 = _手排.手排之检(root, mb) if mb else []
        if 出 and 章坐之推(_跑(['git', '-c', 'core.quotepath=off', 'diff', '--name-only', mb, 'HEAD'], root).stdout):
            print('⚠ 手排之检（章坐之推·只 ⚠·⛔拦章）：\n' + '\n'.join(出))   # 〔W919 预审〕本推之 diff 带 版本/第N章/ 者⛔拦
            return []
        return 出
    except Exception as e:
        print('⚠ 手排之检 崩（%s：%s）——只 ⚠（新拦崩⛔拦推）' % (type(e).__name__, str(e)[:120]))
        return []


def 新号之撞(root=ROOT, 基=None, 集=None):
    """〔W919 环14·号撞〕本推（与 origin/<主枝> 分叉以来）之 设定/瑕疵总账.md：新立之号而其集（账限哨.号之集：origin/主 ∪ 在飞之 章-*／治-*·
    与 --新号 同取）已用於他行（同号异条＝二坐同取「末号＋1」）、或本推新添重号 → 红（改号：`python3 工具/账限哨.py --新号`）。
    本推之 diff 带 版本/第N章/（章坐之推及其 交治枝 之治推）→ 只 ⚠、⛔拦；取不到基、器崩 → 只 ⚠（新拦崩⛔拦推）。集 可注（自测）。"""
    try:
        import 账限哨
        基 = 基 or 'refs/remotes/origin/' + 枝
        mb = _跑(['git', 'merge-base', 基, 'HEAD'], root).stdout.strip()
        if not mb:
            return []
        基文 = _跑(['git', 'show', '%s:设定/瑕疵总账.md' % mb], root).stdout
        今r = _跑(['git', 'show', 'HEAD:设定/瑕疵总账.md'], root)
        今文 = 今r.stdout if 今r.returncode == 0 else ''
        if not 今文 or 今文 == 基文:
            return []
        基表, 今表 = 账限哨.号表(基文), 账限哨.号表(今文)
        新立 = sorted((k for k in 今表 if k not in 基表), key=lambda k: int(k[1:]))
        红 = []
        if 新立:
            if 集 is None:
                集, _ = 账限哨.号之集(root, 取=True, 枝=枝)
            for k in 新立:
                for ref, 表 in 集.items():
                    异 = [x for x in 表.get(k, []) if x and x not in 今表[k]]
                    if 异:
                        红.append('  ✗ 新号之撞：本推新立 %s「%s」而 %s 已用於他行「%s」——改号：`python3 工具/账限哨.py --新号`（号於入主之时取）'
                                 % (k, 今表[k][0], ref.replace('refs/remotes/', ''), 异[0]))
                        break
        for k in sorted(set(账限哨.号撞(今文)) - set(账限哨.号撞(基文)), key=lambda k: int(k[1:])):
            红.append('  ✗ 新号之撞：本推新添重号 %s（设定/瑕疵总账.md 一号二行）——改号：`python3 工具/账限哨.py --新号`' % k)
        if 红 and 章坐之推(_跑(['git', '-c', 'core.quotepath=off', 'diff', '--name-only', mb, 'HEAD'], root).stdout):
            print('⚠ 新号之撞（章坐之推·只 ⚠·⛔拦章）：\n' + '\n'.join(红))
            return []
        return 红
    except Exception as e:
        print('⚠ 新号之撞 崩（%s：%s）——只 ⚠（新拦崩⛔拦推）' % (type(e).__name__, str(e)[:120]))
        return []


def _会话之流目():
    sid = os.environ.get('CLAUDE_CODE_SESSION_ID') or ''
    if not re_号.fullmatch(sid):
        return None
    for d in glob.glob(os.path.join(os.path.expanduser('~/.claude/projects'), '*', sid, 'subagents', 'workflows')):
        return d
    return None


def 费账之检(root=ROOT, 流目=None, 今=None):
    """★1027（#40② #47·坑⑮复踩）：本会话已毕之 Run（journal 有 result；诸席俱收而其目二分无写，或三十分无写）不在 设定/费账.json → 红，
    印 `费审.py --记 <Run>`（容器一换，journal 即没，费账永缺）。无费账（非本仓）、无本会话之流目（GitHub 之机）⛔判。→ [红之行]"""
    p = os.path.join(root, '设定', '费账.json')
    流目 = 流目 if 流目 is not None else _会话之流目()
    if not 流目 or not os.path.exists(p):
        return []
    try:
        键们 = {x.get('键') for x in json.load(open(p, encoding='utf-8')).get('行') or []}
    except Exception:
        return ['  ✗ 费账之检：设定/费账.json 读不出']
    今 = 今 or time.time()
    缺 = []
    for jf in sorted(glob.glob(os.path.join(流目, 'wf_*', 'journal.jsonl'))):
        rid = os.path.basename(os.path.dirname(jf))
        起 = 果 = 败 = 0
        try:
            for l in open(jf, encoding='utf-8', errors='replace'):
                t = (json.loads(l) or {}).get('type') if l.strip().startswith('{') else None
                起 += t == 'started'; 果 += t == 'result'; 败 += t == 'failed'
            新 = max(os.path.getmtime(os.path.join(os.path.dirname(jf), x)) for x in os.listdir(os.path.dirname(jf)))
        except (OSError, ValueError):
            continue
        已毕 = 果 > 0 and ((起 <= 果 + 败 and 今 - 新 >= 120) or 今 - 新 > 1800)
        if 已毕 and rid not in 键们:
            缺.append(rid)
    if 缺:
        return ['  ✗ 费账之检（坑⑮）：本会话已毕之 Run 未入费账 %d：%s——逐个跑 %s' % (
            len(缺), '、'.join(缺), '；'.join('python3 工具/费审.py --记 %s' % r for r in 缺[:4]))]
    return []


def 速检(root=ROOT):
    """→ [红之行]。全测之中最常拦推而只须数秒者——先跑；全测仍是终审（⛔以此代之）。
    ★1027：并验 覆写之检（坑⑱）、费账之检（坑⑮：本会话已毕之 Run 俱入费账）。"""
    红 = []
    for 名, a in 速检之器:
        f = os.path.join(root, '工具', a[0])
        if not os.path.exists(f):
            continue
        try:
            r = subprocess.run([sys.executable, f] + a[1:], cwd=root, capture_output=True, text=True, timeout=120)
        except subprocess.TimeoutExpired:
            continue
        if r.returncode != 0:
            末 = [l for l in ((r.stdout or '') + (r.stderr or '')).split('\n') if l.strip()][-1:] or ['']
            红.append('  ✗ %s：%s' % (名, 末[0].strip()[:200]))
    for 检 in (覆写之检, 费账之检, 手排之检, 新号之撞):
        try:
            红 += 检(root)
        except Exception as e:
            红.append('  ✗ %s 判不出：%s' % (检.__name__, str(e)[:120]))
    return 红


def 枝正(root=ROOT, 交=False):
    """★1022（405 之推三回 non-fast-forward）：会话起於游离之 HEAD，本地之枝停在旧提交——`git push origin 枝` 推的是那旧枝而非 HEAD。
    → 红之行或 None：游离而枝为 HEAD 之祖即把枝挪到 HEAD 并检出（零 token）；枝不在 HEAD 之祖上即红（⛔盲挪）。
    ★1117：git worktree 之中⛔挪主枝——交（推 HEAD 於 治-<sha12>，枝名无涉）照行；直推（推本地主枝）即红。"""
    if 在工作树(root):
        return None if 交 else '  ✗ 枝正：git worktree 之中⛔直推主枝（主枝检出於主工作区）——用默之交（python3 工具/推.py）'
    当 = _跑(['git', 'symbolic-ref', '-q', '--short', 'HEAD'], root).stdout.strip()
    if 当 == 枝:
        return None
    import 推报
    if 推报.泊式.match(当):        # ★1117（法用#停钩空转）：推後之泊（章-N／治-<sha12>）→ 归主枝（主枝为 HEAD 之祖即挪之、删泊枝；同一把尺）
        归否, 归语 = 推报.归(root)
        if 归否:
            print('· 枝正：' + 归语.lstrip('· '))
            return None
        return '  ✗ 枝正：' + 归语.lstrip('·⛔ ')
    if _跑(['git', 'merge-base', '--is-ancestor', 'refs/heads/' + 枝, 'HEAD'], root).returncode not in (0, 128):
        return '  ✗ 枝正：HEAD 不在 %s 上（今 %s），且枝不是 HEAD 之祖——先并而後推' % (枝, 当 or '游离')
    _跑(['git', 'checkout', '-q', '-B', 枝, 'HEAD'], root)
    print('· 枝正：HEAD 原%s，已把 %s 挪到 HEAD 并检出' % ('游离' if not 当 else '在 ' + 当, 枝))
    return None


def 装并器(root=ROOT):
    """〔1119 执行之制 治6·坑63〕每推之前装两写者之账之并器（`工具/账并.py --装`：git config --local merge.账并.driver 只此一键，幂等、写毕重读）——
    本地之并（总编辑之手并）与 GitHub 之备候同用一器；装不成只印 ⚠（⛔拦推：未装即退回内建之三方并，同旧）。"""
    try:
        r = _跑([sys.executable, os.path.join(ROOT, '工具', '账并.py'), '--装', root], root, timeout=30)
        if r.returncode != 0:
            print('⚠ 账并 --装 不成（退回内建之并）：%s' % ((r.stdout or '') + (r.stderr or '')).strip()[-200:])
    except Exception as e:
        print('⚠ 账并 --装 不成（退回内建之并）：%s' % e)


纸证之源 = ('设定/法用册.json', '设定/00_作者常令_不停之律.md', '00_总章.md')   # 纸证之数之所读：法、待（册）、令（常令）、条（总章）
封版之笔 = re.compile(r'封版#\d+')                                             # 写书之坐之封版之提交（「…封版（造式二代·封版#N）…」）


def _纸数于(root, 版):
    """`法用之守 --纸证 --于 <版>`：某版之树之纸证之数 → int｜None（算不得、崩、逾时）。"""
    try:
        r = _跑([sys.executable, os.path.join(root, '工具', '法用之守.py'), '--纸证', '--于', 版], root, timeout=60)
    except subprocess.TimeoutExpired:
        return None
    m = re.search(r'纸证之数 (\d+)', ([l for l in (r.stdout or '').split('\n') if l.strip()] or [''])[-1])
    return int(m.group(1)) if r.returncode == 0 and m else None


def 纸证之闸(root=ROOT, 强=False, 基=None):
    """〔W908 环6·裁五〕交 治-* 前跑 `法用之守 --纸证`（照 装并器 之式）→ (rc, 语)。只拦本推所增之纸（拦总编辑之纸·⛔拦写书）：
    其末行「⛔ 纸证之数」（数＞底），且本推（与 origin/<主枝> 分叉以来）改其源（纸证之源）、⛔含封版之笔、
    HEAD 之树之数 ＞ max(底, 分叉点之树之数)（同尺：俱 --纸证 --于 <版>）→ (3, 语) ⛔交；强（--强）→ (0, 语) 越之、记 .git/推.log。
    只印 (0, ⚠语)：分叉点不得；未改其源；含「封版#N」之笔（写书之坐之推——章所添之纸由章封 ⚠、⛔拦其後之治）；
      本推未增（逾底係前推所遗：前坐 --强 越之、或主枝新令入而底未重立——合主後重立其底）；HEAD 未逾底（逾者係盘上未提交之纸）；二数算不得。
    ✓、底未立（⚠）、算不得、崩、逾时、器缺 → (0, '') ⛔拦。"""
    f = os.path.join(root, '工具', '法用之守.py')
    if not os.path.exists(f):
        return 0, ''
    try:
        r = _跑([sys.executable, f, '--纸证'], root, timeout=60)
    except subprocess.TimeoutExpired:
        return 0, '⚠ 纸证之闸：法用之守 --纸证 逾一分（⛔拦）'
    末 = ([l.strip() for l in (r.stdout or '').split('\n') if l.strip()] or [''])[-1]
    if not (r.returncode == 1 and 末.startswith('⛔ 纸证之数')):
        return 0, ''
    语 = 末[2:]
    mb = _跑(['git', 'merge-base', 基 or 'refs/remotes/origin/' + 枝, 'HEAD'], root).stdout.strip()
    if not mb:
        return 0, '⚠ 纸证之闸：%s——分叉点不得，不辨本推添否（⛔拦）' % 语[:200]
    改 = [x for x in _跑(['git', '-c', 'core.quotepath=off', 'diff', '--name-only', mb, 'HEAD', '--'] + list(纸证之源), root).stdout.split('\n') if x.strip()]
    if not 改:
        return 0, '⚠ 纸证之闸：%s——本推未改其源（%s），⛔拦（拦总编辑之纸、⛔拦写书）' % (语[:200], '、'.join(纸证之源))
    封 = [x for x in _跑(['git', 'log', '--format=%s', mb + '..HEAD'], root).stdout.split('\n') if 封版之笔.search(x)]
    if 封:
        return 0, '⚠ 纸证之闸：%s——本推含封版之笔（%s：写书之坐之推），⛔拦（章封只 ⚠）' % (语[:200], 封版之笔.search(封[0]).group(0))
    今, 前 = _纸数于(root, 'HEAD'), _纸数于(root, mb)
    if 今 is None or 前 is None:
        return 0, '⚠ 纸证之闸：%s——HEAD／分叉点之数算不得（%s／%s），不辨本推增否（⛔拦）' % (语[:200], 今, 前)
    底 = re.search(r'（底 (\d+)）', 末)
    if 今 <= int(底.group(1) if 底 else 0):
        return 0, '⚠ 纸证之闸：%s——HEAD 之树之数 %d 未逾底（逾者係盘上未提交之纸），⛔拦' % (语[:200], 今)
    if 今 <= 前:
        return 0, ('⚠ 纸证之闸：%s——本推未增其数（分叉点 %s %d → HEAD %d）：逾底係前推所遗（前坐 --强 越之、或主枝新令入而底未重立），⛔拦；'
                   '底宜重立（手改册「纸证」之底为今数、记「MMDD 合主重立：N」一行·执行之制 治2(e)）' % (语[:200], mb[:9], 前, 今))
    if 强:
        _记(root, '纸证越底（--强）：%s｜本推 %d → %d｜改 %s' % (语[:300], 前, 今, '、'.join(改)))
        return 0, '⚠ 纸证之闸·--强 越之（已记 .git/推.log）：%s' % 语[:200]
    return 3, ('⛔ 纸证之闸（W908 裁五·拦总编辑之纸）：%s\n  本推增纸证 %d → %d（改 %s）——新添之法／待／令须带行为之证'
               '（详 python3 工具/法用之守.py --纸证）；确要越之：python3 工具/推.py --强（越而记）' % (语[:300], 前, 今, '、'.join(改)))


图之源 = ('工具/*.py', '工具/席/*.js', '.github/workflows/*', '设定/法用册.json')   # 〔W912 环2②〕方法之件：本推改之而图旧 → 图之闸（总编辑之坐）
图之档 = '设定/体系总图.md'


def 本坐():
    """本会话之号：取 心跳.坐（CLAUDE_CODE_REMOTE_SESSION_ID → CLAUDE_SESSION_ID → CLAUDE_CODE_SESSION_ID，去 session_／cse_·⛔另写·坑53）；
    载不得或「未名」→ ''（图之闸只放）。"""
    try:
        import 心跳
        x = 心跳.坐()
        return '' if x == '未名' else x
    except Exception:
        return ''


def 总编辑之号():
    """接棒守.总编辑（去 session_／cse_）；载不得 → ''（⛔拦：图之闸只放）。"""
    try:
        import 接棒守
        return re.sub(r'^(session_|cse_)', '', str(getattr(接棒守, '总编辑', '') or '').strip())[:32]
    except Exception:
        return ''


清单之档 = '设定/执行' + '清单.md'
_诸等 = ('甲', '乙', '丙', '丙·待归')


def 新之缺(root, mb):
    """〔W921 环3〕图之闸之兼（只总编辑之坐）：本推（mb..HEAD）新添之法／待而「等」缺、新添之器／席／流而 ⓪未归（体系总图.部之 为 None；
    负测_X 随其主、工具/_*.py 库免）→ [由]。崩即 []（⛔拦·⛔每器一法）。"""
    出 = []
    try:
        def 册于(版):
            r = _跑(['git', 'show', '%s:设定/法用册.json' % 版], root)
            return json.loads(r.stdout) if r.returncode == 0 and r.stdout.strip() else {}
        新, 旧 = 册于('HEAD'), 册于(mb)
        ids = lambda d: [x.get('id') for x in (d.get('法') or []) + (d.get('待') or []) if isinstance(x, dict)]
        等 = 新.get('等') if isinstance(新.get('等'), dict) else {}
        缺 = [i for i in ids(新) if i not in set(ids(旧)) and 等.get(i) not in _诸等]
        if 缺:
            出.append('本推新添之法／待缺「等」%d：%s——於 设定/法用册.json「等」只行添（甲｜乙｜丙｜丙·待归·⛔猜甲）' % (len(缺), '、'.join(缺[:6])))
    except Exception:
        pass
    try:
        加 = [x for x in _跑(['git', '-c', 'core.quotepath=off', 'diff', '--name-only', '--diff-filter=A', mb, 'HEAD', '--',
                             '工具/*.py', '工具/席/*.js', '.github/workflows/*'], root).stdout.split('\n') if x.strip()]
        加 = [x for x in 加 if not any(t.startswith('_') for t in x.split('/'))]    # 工具/_*.py 库、_负测料 等免
        if 加:
            sys.path.insert(0, os.path.join(root, '工具'))
            import 体系总图 as _图
            表 = _图._部表()
            未 = [x for x in 加 if _图.部之(os.path.basename(x), 表) is None]
            if 未:
                出.append('本推新添之件 ⓪未归 %d：%s——於 工具/体系总图.py 之部表归之（⛔猜·负测随主）' % (len(未), '、'.join(未[:6])))
    except Exception:
        pass
    return 出


_屯灰式 = re.compile(r'^- 件 \d+＝[^｜\n]*｜用 \d+、半用 (\d+)、未用 (\d+)、死 (\d+)', re.M)


def 屯灰之数(文):
    """体系总图.md 之「一眼」→ 半用＋未用＋死（取不得 → None）。"""
    m = _屯灰式.search(文 or '')
    return sum(int(x) for x in m.groups()) if m else None


def 屯灰之增(root, mb, 读=None):
    """〔X195·1129·屯灰之棘轮〕本推之图（HEAD）之半用＋未用＋死 ＞ 主枝分叉点之图 → 由；否（或取不得）→ ''。
    只许降：总编辑之治⛔添一件无人跑、无人读之物（器、账、档）——添即须同回接其口，或汰一件抵之。读：注之（自测）。"""
    读 = 读 or (lambda 版: _跑(['git', 'show', '%s:%s' % (版, 图之档)], root).stdout)
    旧, 新 = 屯灰之数(读(mb)), 屯灰之数(读('HEAD'))
    if 旧 is None or 新 is None or 新 <= 旧:
        return ''
    return '屯灰之棘轮：图之半用＋未用＋死 %d → %d（只许降·X195）——新添之件同回接其口（入真跑之器或必读之档），或汰一件抵之' % (旧, 新)


def 图之闸(root=ROOT, 强=False, 基=None, 坐=None, 总=None, 验=None):
    """〔W912 环2②〕交 治-* 前（纸证之闸之後·照其式）→ (rc, 语)：方法一变图即随，只拦总编辑之坐（坐＝接棒守.总编辑）。
    本推（与 origin/<主枝> 分叉以来）改 图之源，而 `体系总图.py --验` 印「⚠ 档旧」（或盘上之图已重画而未提交）→ (3, 语) ⛔交；
    强（--强）→ (0, ⚠语) 越之、记 .git/推.log。放 (0, '')：他坐（写书之坐之推·⛔增一字）、章-N 之枝或含封版之笔、未改其源、图不旧、器缺；
    (0, ⚠语)：分叉点不得、--验 逾时或跑不得、--验 崩或无出（rc 非 0／1、无「体系总图·验」之头或其末之「件 N」之行·⛔拦）。验：注之（自测）→ (rc, 出)。"""
    坐 = 本坐() if 坐 is None else 坐
    总 = 总编辑之号() if 总 is None else 总
    if not 总 or 坐 != 总:
        return 0, ''
    f = os.path.join(root, '工具', '体系总图.py')
    if 验 is None and not os.path.exists(f):
        return 0, ''
    if re.fullmatch(r'章-\d+', _跑(['git', 'rev-parse', '--abbrev-ref', 'HEAD'], root).stdout.strip()):
        return 0, ''
    mb = _跑(['git', 'merge-base', 基 or 'refs/remotes/origin/' + 枝, 'HEAD'], root).stdout.strip()
    if not mb:
        return 0, '⚠ 图之闸：分叉点不得，不辨本推改方法之件否（⛔拦）'
    if any(封版之笔.search(x) for x in _跑(['git', 'log', '--format=%s', mb + '..HEAD'], root).stdout.split('\n')):
        return 0, ''                                     # 写书之坐之推（章-N·封版之笔）：图随封版 --後
    增 = 屯灰之增(root, mb)
    if 增:
        if 强:
            _记(root, '图之闸越（--强）：%s' % 增)
            return 0, '⚠ 图之闸·--强 越之（已记 .git/推.log）：%s' % 增
        return 3, '⛔ 图之闸（X195）：%s\n  先 python3 工具/体系总图.py --随治 再看「未用」「半用」之单；确要越之：python3 工具/推.py --强（越而记）' % 增
    改 = [x for x in _跑(['git', '-c', 'core.quotepath=off', 'diff', '--name-only', mb, 'HEAD', '--'] + list(图之源), root).stdout.split('\n') if x.strip()]
    if not 改:
        return 0, ''
    try:
        if 验:
            vrc, 出 = 验()
        else:
            r = _跑([sys.executable, f, '--验'], root, timeout=90)
            vrc, 出 = r.returncode, r.stdout or ''
    except subprocess.TimeoutExpired:
        return 0, '⚠ 图之闸：体系总图 --验 逾九十秒（⛔拦）'
    except Exception as e:
        return 0, '⚠ 图之闸：体系总图 --验 跑不得（%s·⛔拦）' % str(e)[:80]
    旧 = [l.strip() for l in 出.split('\n') if l.strip().startswith(('⚠ 档旧', '⚠ 执行清单 旧', '⚠ 执行清单 不在'))]   # 〔W921 环3〕兼验清单入库之栏
    未提 = _跑(['git', 'diff', '--quiet', 'HEAD', '--', 图之档, 清单之档], root).returncode == 1
    旧 += 新之缺(root, mb)
    if (vrc not in (0, 1) or '体系总图·验' not in 出 or not re.search(r'^\s*[✓⛔] 件 \d+', 出, re.M)) and not 未提:
        return 0, '⚠ 图之闸：体系总图 --验 崩或无出（rc %s·⛔拦）——先 python3 工具/体系总图.py --验 察之' % vrc   # ⛔静放：总编辑之治改坏本器即见
    if not 旧 and not 未提:
        return 0, ''
    由 = 旧[0][:160] if 旧 else '盘上之图已重画而未提交（%s）' % 图之档
    改s = '、'.join(改[:6]) + ('等 %d' % len(改) if len(改) > 6 else '')
    if 强:
        _记(root, '图之闸越（--强）：%s｜改 %s' % (由, 改s))
        return 0, '⚠ 图之闸·--强 越之（已记 .git/推.log）：%s' % 由
    return 3, ('⛔ 图之闸（W912·方法一变图即随·只拦总编辑之坐）：本推改方法之件（%s）而图旧——%s\n'
               '  先 python3 工具/体系总图.py --随治 而并交（git add %s 提交，再 python3 工具/推.py）；确要越之：python3 工具/推.py --强（越而记）'
               % (改s, 由, 图之档))


窗界之源 = ('工具/*.py', '设定/窗界账.md')   # 〔X195 #12〕窗只入於器之改、答只落於窗界账：二者俱未改即⛔算（速）


def _未答于(root, 版, 限):
    """`窗界哨 --于 <版> --键`（root 之器·二版同尺）→ 未答之键之集｜None（版不识、崩、末行不合、键数与所印之数不合）；
    逾 限 秒 → subprocess.TimeoutExpired（调者 ⚠）。"""
    r = _跑([sys.executable, os.path.join(root, '工具', '窗界哨.py'), '--于', 版, '--键'], root, timeout=限)
    行们 = [l for l in (r.stdout or '').split('\n') if l.strip()]
    m = re.match(r'窗界哨·于 \S+：缺界之窗 \d+｜答过 \d+｜未答 (\d+)$', 行们[-1] if 行们 else '')
    if r.returncode != 0 or not m:
        return None
    键们 = {l.split('\t', 1)[1] for l in 行们 if l.startswith('未答\t')}
    return 键们 if len(键们) == int(m.group(1)) else None


def 窗界之棘轮(root=ROOT, 强=False, 基=None, 坐=None, 总=None, 限=20):
    """〔X195·1129 #12·接〕交 治-* 前（图之闸之後·照纸证之闸之式）→ (rc, 语)：本推（与 origin/<主枝> 分叉以来）所增之未答之窗
    （窗界哨 --于 <分叉点> 与 --于 HEAD 之键之差·键＝档＋其界＋其长＋同形第几处、⛔行号；⛔数之差：换形一处、去一添一亦逮）
    → (3, 语) ⛔交——须当场於 设定/窗界账.md 答之或改其窗；强（--强）→ (0, ⚠语) 越之、记 .git/推.log。
    只拦总编辑之坐（坐＝接棒守.总编辑）。放 (0, '')：他坐（写书之坐·⛔增一字）、章-N 之枝、未改其源（窗界之源）、未增、器缺；
    只印 (0, ⚠语)：含「封版#N」之笔（章封·W908 裁八 ⛔拦封）、分叉点不得、二跑合逾 限 秒、算不得。"""
    坐 = 本坐() if 坐 is None else 坐
    总 = 总编辑之号() if 总 is None else 总
    if not 总 or 坐 != 总:
        return 0, ''
    if not os.path.exists(os.path.join(root, '工具', '窗界哨.py')):
        return 0, ''
    if re.fullmatch(r'章-\d+', _跑(['git', 'rev-parse', '--abbrev-ref', 'HEAD'], root).stdout.strip()):
        return 0, ''
    mb = _跑(['git', 'merge-base', 基 or 'refs/remotes/origin/' + 枝, 'HEAD'], root).stdout.strip()
    if not mb:
        return 0, '⚠ 窗界之棘轮：分叉点不得，不辨本推添未答之窗否（⛔拦）'
    if not [x for x in _跑(['git', '-c', 'core.quotepath=off', 'diff', '--name-only', mb, 'HEAD', '--'] + list(窗界之源), root).stdout.split('\n') if x.strip()]:
        return 0, ''
    始 = time.time()
    try:
        前 = _未答于(root, mb, 限)
        余 = 限 - (time.time() - 始)
        if 余 <= 0:
            raise subprocess.TimeoutExpired('窗界哨', 限)
        今 = _未答于(root, 'HEAD', 余)
    except subprocess.TimeoutExpired:
        return 0, '⚠ 窗界之棘轮：窗界哨 --于 二跑逾 %s 秒（⛔拦）' % 限
    if 前 is None or 今 is None:
        return 0, '⚠ 窗界之棘轮：分叉点／HEAD 之未答算不得（%s／%s），不辨本推增否（⛔拦）' % (
            '?' if 前 is None else len(前), '?' if 今 is None else len(今))
    增 = sorted(今 - 前)
    if not 增:
        return 0, ''
    列 = '；'.join(增[:6]) + ('等 %d' % len(增) if len(增) > 6 else '')
    if any(封版之笔.search(x) for x in _跑(['git', 'log', '--format=%s', mb + '..HEAD'], root).stdout.split('\n')):
        return 0, '⚠ 窗界之棘轮：本推增未答之窗 %d（%s）——含封版之笔（写书之坐之推），⛔拦（章封只 ⚠·W908 裁八）' % (len(增), 列)
    if 强:
        _记(root, '窗界之棘轮越（--强）：增未答 %d（%d → %d）：%s' % (len(增), len(前), len(今), 列[:300]))
        return 0, '⚠ 窗界之棘轮·--强 越之（已记 .git/推.log）：增未答之窗 %d' % len(增)
    return 3, ('⛔ 窗界之棘轮（X195·只拦总编辑之坐）：本推增未答之窗 %d（未答 %d → %d）：%s\n'
               '  当场答之：设定/窗界账.md 添「| ✅ | `档` | 行 | `界` | 长 | 缺 | `<其名>` | 判对：<由> |」之行（⛔待窗、⏳ 不算答），'
               '或改其窗令二界俱全；详 python3 工具/窗界哨.py；确要越之：python3 工具/推.py --强（越而记）' % (len(增), len(前), len(今), 列))


def 直推(root=ROOT, 推法=None, 最多=5):
    """兜底（--直·旧法）：直推主枝、本地 pre-push 全闸。→ 0 推平｜1 被拦｜2 已有人在推（已登记待推）。"""
    待 = os.path.join(_git目录(root), '推.待')
    锁 = 取锁(root)
    if 锁 is None:
        open(待, 'w').close()
        print('· 已有一次推送在跑——已登记「跑完再推一次」，本次不排队、不等待。')
        _记(root, '登记待推')
        return 2
    try:
        for 回 in range(1, 最多 + 1):
            if os.path.exists(待):
                os.remove(待)
            if 心跳章(root):   # 无挂着之章（已撤锁）⛔跳——跳了即凭空造一个在跑之席
                _跑([sys.executable, os.path.join(ROOT, '工具', '心跳.py'), '--跳', str(心跳章(root))], root)
            if 推法 is None:
                _歪 = 枝正(root)
                if _歪:
                    print('⛔ ' + _歪.strip()); _记(root, _歪.strip()); return 1
            if 推法 is None:   # ★1016 先行之速检（392 後二回推被拦於全测第六分钟——改单之缺、工作流账逾时）：数秒之闸先跑，红即止
                速红 = 速检(root)
                if 速红:
                    print('⛔ 速检红（未起全测）——先治：\n%s' % '\n'.join(速红))
                    _记(root, '速检红：' + '｜'.join(速红)[:500])
                    return 1
            if 推法 is None:   # ★1008：先存底——存底枝新、章数齐，推闸之活态之检（负测·自进化环①之二、②）方不因存底环死而红
                _跑([sys.executable, os.path.join(ROOT, '工具', '存底.py'), '--存'], root, timeout=280)
                装并器(root)
            try:
                r = (推法 or (lambda: _跑(['git', 'push', '-u', 'origin', 枝], root, timeout=5400)))()
            except subprocess.TimeoutExpired:
                print('⛔ 推送逾九十分钟未完（网络或全测卡死）——已停，不重试')
                _记(root, '逾时')
                return 1
            输出 = (r.stdout or '') + (r.stderr or '')
            if r.returncode != 0:
                红 = [l for l in 输出.split('\n') if '✗' in l or 'error' in l or '⛔' in l][:12]
                print('⛔ 推送被拦（第 %d 回）——不重试，先治红：\n%s' % (回, '\n'.join(红)))
                _记(root, '被拦：' + '｜'.join(x.strip() for x in 红)[:500])
                return 1
            _记(root, '推成（第 %d 回）' % 回)
            前 = 超前(root)
            if 前 < 0:
                print('⚠ 推成，但取不到远端之状（fetch 失败）——不敢称推平，请跑 --状 再看')
                return 0
            if not os.path.exists(待) and 前 == 0:
                print('✓ 已推平（%d 回）' % 回)
                return 0
        print('⚠ 推了 %d 回仍未推平（提交来得太快）——下回再跑本器' % 最多)
        return 0
    finally:
        锁.close()
        # ★放锁与「他人登记待推」之间有一线之隙：放锁後再看一眼，有待推即自己再取锁推（⛔丢单）
        if os.path.exists(待) and 推法 is None:
            return 直推(root, 推法, 最多)


def 治名(sha):
    """暂存之枝名：治-<sha 前十二>（与 autopush.yml 之触、pre-push 之免、推报之 报/推/<枝> 同名）。"""
    return '治-' + sha[:12]


def _取(root=ROOT):
    """一取：主枝与 备份/报 同取（候中每回只此一调）。
    云端尚无 备份/报（首报未推、或报推不上）则同取全败、主枝亦不进——⛔候满九十分：败即单取主枝。网络卡（逾时）⛔崩候。"""
    import 推报
    主 = '+refs/heads/%s:refs/remotes/origin/%s' % (枝, 枝)
    for 参 in ([主, '+refs/heads/%s:refs/remotes/origin/%s' % (推报.报枝, 推报.报枝)], [主]):
        try:
            if _跑(['git', 'fetch', '-q', 'origin'] + 参, root, timeout=120).returncode == 0:
                return True
        except subprocess.TimeoutExpired:
            pass
    return False


def 在主(sha, root=ROOT, 取=True):
    if 取:
        _跑(['git', 'fetch', '-q', 'origin', '+refs/heads/%s:refs/remotes/origin/%s' % (枝, 枝)], root, timeout=120)
    return bool(sha) and _跑(['git', 'merge-base', '--is-ancestor', sha, 'refs/remotes/origin/' + 枝], root).returncode == 0


def 已交之枝(sha, root=ROOT):
    """→ 云端已指 sha 之暂存枝（章-*／治-*）之名们：同一树⛔再交（私库 Actions 计分；一树一闸——坑51）。"""
    r = _跑(['git', '-c', 'core.quotepath=off', 'ls-remote', 'origin', 'refs/heads/章-*', 'refs/heads/治-*'], root, timeout=60)
    return [x.split('refs/heads/', 1)[1] for x in r.stdout.split('\n') if x.startswith(sha + '\t') and 'refs/heads/' in x]


def 候之令(sha, 枝们=()):
    """已交之 sha 当以何令候：章-N 者 接棒守 --候主 N；余 推.py --候 sha12。"""
    章 = [x[2:] for x in 枝们 if x.startswith('章-') and x[2:].isdigit()]
    if 章:
        return 'python3 工具/接棒守.py --候主 %s' % 章[0]
    return 'python3 工具/推.py --候 %s' % sha[:12]


def 泊之(名, root=ROOT):
    """★1117（GitHub 化之审·I·法用#停钩空转）：交成即本地泊於同名之枝——平台 Stop 钩以 origin/<当前枝> 量「未推」，主枝超前而每回合空转二回；
    泊後其量 0，候（--候 → 推报.快进）归主枝。败即照旧（⚠·其钩照报）。→ 印之行"""
    import 推报
    ok, 语 = 推报.泊(名, root)
    _记(root, ('泊 %s' % 名) if ok else ('泊不成：' + 语)[:300])
    return '  ' + 语 if ok else '  ⚠ ' + 语.lstrip('·⚠ ')


def 交(root=ROOT, 交法=None, 最多=5, 强=False):
    """默（1027 坑51）：推 HEAD 於 治-<sha12>（暂存之枝：pre-push 免闸），GitHub autopush 分片而闸、过即并入主枝（1027 坑54）。
    → 0 已交（或 HEAD 已在主枝）｜1 被拦（枝歪、速检红、推不上）｜2 已有人在推（已登记待推）｜3 纸证之闸、图之闸或窗界之棘轮 ⛔交
    （W908 环6、W912 环2、X195 #12·强 越之）。⛔本地全测。"""
    待 = os.path.join(_git目录(root), '推.待')
    锁 = 取锁(root)
    if 锁 is None:
        open(待, 'w').close()
        print('· 已有一次推送在跑——已登记「跑完再推一次」，本次不排队、不等待。')
        _记(root, '登记待推')
        return 2
    try:
        for 回 in range(1, 最多 + 1):
            if os.path.exists(待):
                os.remove(待)
            if 交法 is None:
                if 心跳章(root):
                    _跑([sys.executable, os.path.join(ROOT, '工具', '心跳.py'), '--跳', str(心跳章(root))], root)
                _歪 = 枝正(root, 交=True)
                if _歪:
                    print('⛔ ' + _歪.strip()); _记(root, _歪.strip()); return 1
                速红 = 速检(root)      # 数秒之闸先跑：红即⛔交（省 GitHub 一回十余分之闸）
                if 速红:
                    print('⛔ 速检红（未交 GitHub）——先治：\n%s' % '\n'.join(速红))
                    _记(root, '速检红：' + '｜'.join(速红)[:500])
                    return 1
                纸rc, 纸语 = 纸证之闸(root, 强)      # 〔W908 环6·裁五〕数＞底而本推改其源即 ⛔交（--强 越而记）
                if 纸语:
                    print(纸语)
                if 纸rc:
                    _记(root, '纸证之闸 ⛔交：' + 纸语.split('\n')[0][:300])
                    return 纸rc
                图rc, 图语 = 图之闸(root, 强)        # 〔W912 环2②〕总编辑之治改器／席／流／法用册而图旧即 ⛔交（--强 越而记；写书之坐⛔拦）
                if 图语:
                    print(图语)
                if 图rc:
                    _记(root, '图之闸 ⛔交：' + 图语.split('\n')[0][:300])
                    return 图rc
                窗rc, 窗语 = 窗界之棘轮(root, 强)    # 〔X195·1129 #12〕总编辑之治增未答之窗即 ⛔交（--强 越而记；写书之坐放、章封只 ⚠）
                if 窗语:
                    print(窗语)
                if 窗rc:
                    _记(root, '窗界之棘轮 ⛔交：' + 窗语.split('\n')[0][:300])
                    return 窗rc
                _跑([sys.executable, os.path.join(ROOT, '工具', '存底.py'), '--存'], root, timeout=280)
                装并器(root)
            sha = _跑(['git', 'rev-parse', 'HEAD'], root).stdout.strip()
            if not sha:
                print('⛔ 取不到 HEAD'); return 1
            if 交法 is None and 在主(sha, root):
                print('✓ HEAD（%s）已在主枝——⛔交' % sha[:12]); _记(root, '已在主枝'); return 0
            已 = 已交之枝(sha, root) if 交法 is None else []
            if 已:
                print('✓ HEAD（%s）已交 GitHub（%s）——⛔再交同树（一树一闸）；候：%s（run_in_background）'
                      % (sha[:12], '、'.join(已), 候之令(sha, 已)))
                _记(root, '已交：' + '、'.join(已))
                print(泊之(next((x for x in 已 if x.startswith('章-')), 已[0]), root)); return 0
            名 = 治名(sha)
            try:
                r = (交法 or (lambda 名: _跑(['git', 'push', 'origin', 'HEAD:refs/heads/' + 名], root, timeout=600)))(名)
            except subprocess.TimeoutExpired:
                print('⛔ 交 %s 逾十分钟未完（网络）——已停，不重试' % 名); _记(root, '交逾时'); return 1
            if r.returncode != 0:
                红 = [l for l in ((r.stdout or '') + (r.stderr or '')).split('\n') if '✗' in l or 'error' in l or '⛔' in l][:12]
                print('⛔ 交 %s 不成（第 %d 回）——不重试：\n%s' % (名, 回, '\n'.join(红)))
                _记(root, '交不成：' + '｜'.join(x.strip() for x in 红)[:500])
                return 1
            _记(root, '交 %s（第 %d 回）' % (名, 回))
            print('✓ 已交 GitHub：%s（autopush 分片而闸、过即并入主枝；果入 备份/报 之 报/推/%s.json）' % (名, 名))
            print('  → 零 token 候：python3 工具/推.py --候 %s（run_in_background；红／拒／败即早返）' % sha[:12])
            print(泊之(名, root))
            if not os.path.exists(待):
                return 0
        print('⚠ 交了 %d 回仍有待推（提交来得太快）——下回再跑本器' % 最多)
        return 0
    finally:
        锁.close()
        if os.path.exists(待) and 交法 is None:
            return 交(root, 交法, 最多, 强)


def 候(sha, 限分=90, 隔=60, 查=None, 读=None, 进=None, 取=None, 今=time.time, 睡=time.sleep, root=ROOT):
    """零 token 候 GitHub autopush 把 sha 并入主枝。→ 0 主枝已含（已快进）｜3 报红／拒／败（印其红）｜2 逾限。
    ⛔每分逾一取（隔 <60 即作 60）；⛔pgrep／sleep 环之手候（坑⑮）。"""
    import 推报
    全 = _跑(['git', 'rev-parse', '--verify', '-q', sha + '^{commit}'], root).stdout.strip() or sha
    名 = 治名(全)
    隔 = max(60, 隔)
    取 = 取 or (lambda: _取(root))
    查 = 查 or (lambda: 在主(全, root, 取=False))
    读 = 读 or (lambda: 推报.读(名, root, 取=False))
    进 = 进 or (lambda: 推报.快进(root))
    始 = 今()
    while True:
        取()
        if 查():
            ok, 语 = 进()
            print('✓ 主枝已含 %s（%s）' % (全[:12], 名))
            print(语)
            return 0
        d = 读()
        if d and str(d.get('sha') or '').startswith(全[:12]) and 推报.坏(d):        # 1027 坑54：败·重派係在飞——候
            print('\n'.join(推报.报之语(d)))
            if d.get('果') == '拒':
                print('  → 兜底：python3 工具/推.py --直（GITHUB_TOKEN 推不得改 .github/workflows 之提交；本地全闸）')
            elif d.get('果') == '红':
                print('  → 逐红治、提交，再 python3 工具/推.py（⛔绕、⛔弱化）')
            else:
                print('  → 看 run_url；GitHub 停摆即 python3 工具/推.py --直')
            return 3
        if 今() - 始 >= 限分 * 60:
            print('⛔ 候 %d 分主枝未含 %s、亦无其坏报——GitHub 或停摆：python3 工具/推.py --直 兜底' % (限分, 全[:12]))
            print('⛔⛔ 报作者（1108 作者令）：GitHub Actions 跑不动了——多半是本月额度（分钟）用光；即告作者「GitHub 跑不动了，多半是本月额度用光，请换号或等下月」。总编辑之坐当场告作者（对话＋推送通知）；写书之坐 create_trigger 入总编辑之会话（接棒守.总编辑）、令以「【报】GitHub 跑不动」起')
            return 2
        睡(隔)


def 在推(root=ROOT):
    """有无推送在跑——即本器之锁被占否（⛔pgrep 猜进程名·1027 A2：自进化环 L1 之守取此，旧 pgrep 'git push -u origin' 已认不着本器所起之推）。"""
    try:
        锁 = 取锁(root)
    except OSError:
        return False                               # 锁档开不得（.git 非目录之副本）：本器亦推不得，⛔作在推
    if 锁 is None:
        return True
    锁.close()
    return False


def 状(root=ROOT):
    在跑 = 在推(root)
    print('推送在跑：%s｜本地超前 %d 笔｜待推之记：%s' % (
        '是' if 在跑 else '否', 超前(root), '有' if os.path.exists(os.path.join(_git目录(root), '推.待')) else '无'))


def 自测():
    ok = 共 = 0
    t = tempfile.mkdtemp()
    os.makedirs(os.path.join(t, '.git'))
    class R:
        def __init__(s, c, o=''): s.returncode, s.stdout, s.stderr = c, o, ''
    # ① 持锁时，第二个取锁者拿不到（⛔靠进程名猜）
    a = 取锁(t); b = 取锁(t)
    共 += 1; ok += (a is not None and b is None and 在推(t) is True)       # ★1027 A2：在推 即锁之态（自进化环 L1 取之）
    # ② 锁被占 → 直推() 立即返回 2 并登记待推，⛔等待
    t0 = time.time(); rc = 直推(t, 推法=lambda: R(0))
    共 += 1; ok += (rc == 2 and os.path.exists(os.path.join(t, '.git', '推.待')) and time.time() - t0 < 2)
    a.close()
    # ③ 锁一放即可取（进程死、锁即放）
    c = 取锁(t); _c在 = c is not None; c.close(); 共 += 1; ok += (_c在 and 在推(t) is False)
    # ④ 被拦不重试：推法只被调一次
    次 = []
    rc = 直推(t, 推法=lambda: (次.append(1), R(1, '  ✗ 某闸\nerror: failed'))[1])
    共 += 1; ok += (rc == 1 and len(次) == 1)
    # ⑤ 推时又有新提交（待推之记）→ 再推一回
    次2 = []
    def 推法2():
        次2.append(1)
        if len(次2) == 1:
            open(os.path.join(t, '.git', '推.待'), 'w').close()
        return R(0)
    global 超前
    旧 = 超前; 超前 = lambda root=ROOT: 0
    try:
        rc = 直推(t, 推法=推法2)
    finally:
        超前 = 旧
    共 += 1; ok += (rc == 0 and len(次2) == 2)
    # ⑥ 远端之状取不到（-1）⛔称推平
    超前 = lambda root=ROOT: -1
    try:
        rc = 直推(t, 推法=lambda: R(0))
    finally:
        超前 = 旧
    共 += 1; ok += (rc == 0)
    # ⑦ 推送逾时 → 返 1、不重试
    def 卡():
        raise subprocess.TimeoutExpired('git push', 1)
    共 += 1; ok += (直推(t, 推法=卡) == 1)
    # ⑧ 心跳章读现挂之章，⛔写死
    import json
    json.dump({'章': 401}, open(os.path.join(t, '_心跳.json'), 'w'))
    共 += 1; ok += (心跳章(t) == 401)
    os.remove(os.path.join(t, '_心跳.json'))
    共 += 1; ok += (心跳章(t) == 0)        # ★1013：撤锁之後读不到 → 0（⛔回 379 凭空造席）
    _u = tempfile.mkdtemp(); os.makedirs(os.path.join(_u, '工具'))
    open(os.path.join(_u, '工具', '改单.py'), 'w').write("print('甲 改了 正文 而无改单'); raise SystemExit(1)")
    open(os.path.join(_u, '工具', '复盘.py'), 'w').write("print('ok')")
    _r = 速检(_u)
    共 += 1; ok += (len(_r) == 1 and '改单' in _r[0] and '而无改单' in _r[0])
    共 += 1; ok += ('法用之守', ['法用之守.py', '--报', '--无图']) in 速检之器   # ★1103：完备（令无证）推前即逮；〔W912〕--无图：图之行约七秒·⛔拖累写书之推
    共 += 1; ok += all(k in [x[0] for x in 速检之器] for k in ('净重对表', '全书记忆', '圣经引号', '阅读器'))   # 〔1202 坑74〕改正文之随改四器推前即逮
    共 += 1; ok += ('法用之废', ['法用之守.py', '--废']) in 速检之器   # ★1027：去证空验推前即逮（⛔候 GitHub 之闸）   # ★1016 速检：红者印其末行，绿者⛔报，缺器⛔跑
    _g = tempfile.mkdtemp()                                                  # ★1022 枝正：游离之 HEAD、枝在其祖 → 挪枝检出
    for _c in (['git', 'init', '-q', '-b', 枝], ['git', 'commit', '-q', '--allow-empty', '-m', 'a'], ['git', 'checkout', '-q', '--detach'],
               ['git', 'commit', '-q', '--allow-empty', '-m', 'b']):
        subprocess.run(_c, cwd=_g, capture_output=True, env=dict(os.environ, GIT_AUTHOR_NAME='t', GIT_AUTHOR_EMAIL='t@t', GIT_COMMITTER_NAME='t', GIT_COMMITTER_EMAIL='t@t'))
    import io as _io, contextlib as _cl
    with _cl.redirect_stdout(_io.StringIO()):
        _e = 枝正(_g)
    共 += 1; ok += (_e is None and _跑(['git', 'symbolic-ref', '--short', 'HEAD'], _g).stdout.strip() == 枝
                    and _跑(['git', 'log', '-1', '--format=%s', 枝], _g).stdout.strip() == 'b')
    # ★1027 坑51：默交 GitHub（治-<sha12>，pre-push 免闸）、零 token 之候、--直 兜底
    _h = tempfile.mkdtemp()
    for _c in (['git', 'init', '-q', '-b', 枝], ['git', 'commit', '-q', '--allow-empty', '-m', 'a']):
        subprocess.run(_c, cwd=_h, capture_output=True, env=dict(os.environ, GIT_AUTHOR_NAME='t', GIT_AUTHOR_EMAIL='t@t', GIT_COMMITTER_NAME='t', GIT_COMMITTER_EMAIL='t@t'))
    _sha = _跑(['git', 'rev-parse', 'HEAD'], _h).stdout.strip()
    _名们 = []
    with _cl.redirect_stdout(_io.StringIO()) as _o:
        _rc = 交(_h, 交法=lambda 名: (_名们.append(名), R(0))[1])
    共 += 1; ok += (_rc == 0 and _名们 == ['治-' + _sha[:12]] and 治名(_sha) == _名们[0]
                    and ('python3 工具/推.py --候 %s' % _sha[:12]) in _o.getvalue())       # ⑨交：推 治-<sha12>、印零 token 候之令
    import 推报 as _报
    _免 = _报.暂存之前缀
    共 += 1; ok += ('refs/heads/治-*' in _免 and 'refs/heads/%s' % 枝 not in _免)          # ⑨之二 治枝在钩之免、主枝⛔在（钩之真跑见 推报 --自测）
    _锁 = 取锁(_h)
    with _cl.redirect_stdout(_io.StringIO()):
        _rc = 交(_h, 交法=lambda 名: R(0))
    _锁.close()
    共 += 1; ok += (_rc == 2 and os.path.exists(os.path.join(_h, '.git', '推.待')))           # ⑩交亦守一锁：被占即登记待推、返 2
    os.remove(os.path.join(_h, '.git', '推.待'))
    _次 = []
    with _cl.redirect_stdout(_io.StringIO()):
        _rc = 交(_h, 交法=lambda 名: (_次.append(1), R(1, 'error: 推不上'))[1])
    共 += 1; ok += (_rc == 1 and len(_次) == 1)                                              # ⑪交不成 → 返 1、不重试
    _次 = []
    def _交法2(名):
        _次.append(名)
        if len(_次) == 1:
            open(os.path.join(_h, '.git', '推.待'), 'w').close()
        return R(0)
    with _cl.redirect_stdout(_io.StringIO()):
        _rc = 交(_h, 交法=_交法2)
    共 += 1; ok += (_rc == 0 and len(_次) == 2)                                              # ⑫交时又有新提交 → 再交一回
    # ⑬候：每回一取、第三取主枝含 → 快进、返 0；隔 <60 作 60
    _钟, _取次, _进 = [0.0], [], []
    _序 = iter([False, False, True])
    with _cl.redirect_stdout(_io.StringIO()):
        _rc = 候(_sha, 隔=5, 查=lambda: next(_序), 读=lambda: None, 进=lambda: (_进.append(1), (True, '快进'))[1],
                取=lambda: _取次.append(1), 今=lambda: _钟[0], 睡=lambda x: _钟.__setitem__(0, _钟[0] + x), root=_h)
    共 += 1; ok += (_rc == 0 and _钟[0] == 120 and len(_取次) == 3 and _进 == [1])
    # ⑭候：报红（同 sha）→ 返 3、印其红行；他 sha 之报⛔认；⑮报拒 → 印 --直；⑯逾限 → 返 2、印 --直
    _红 = {'ref': 治名(_sha), 'sha': _sha, '果': '红', '红': ['✗ 质量三闸  红一处', '⛔全测未过：质量三闸'], 'run_url': 'u'}
    _钟[0] = 0.0
    with _cl.redirect_stdout(_io.StringIO()) as _o:
        _rc = 候(_sha, 查=lambda: False, 读=lambda: _红, 进=lambda: (True, ''), 取=lambda: None, 今=lambda: _钟[0],
                睡=lambda x: _钟.__setitem__(0, _钟[0] + x), root=_h)
    共 += 1; ok += (_rc == 3 and _钟[0] == 0 and '✗ 质量三闸  红一处' in _o.getvalue())
    _钟[0] = 0.0
    with _cl.redirect_stdout(_io.StringIO()) as _o:
        _rc = 候(_sha, 限分=3, 查=lambda: False, 读=lambda: dict(_红, sha='0' * 40), 进=lambda: (True, ''), 取=lambda: None,
                今=lambda: _钟[0], 睡=lambda x: _钟.__setitem__(0, _钟[0] + x), root=_h)
    共 += 1; ok += (_rc == 2 and _钟[0] == 180 and '推.py --直' in _o.getvalue())
    with _cl.redirect_stdout(_io.StringIO()) as _o:
        _rc = 候(_sha, 查=lambda: False, 读=lambda: dict(_红, 果='拒', 因='workflow', 红=['⛔拒：改 .github/workflows']), 进=lambda: (True, ''),
                取=lambda: None, 今=lambda: 0, 睡=lambda x: None, root=_h)
    共 += 1; ok += (_rc == 3 and '推.py --直' in _o.getvalue() and 'workflow' in _o.getvalue())
    共 += 1; ok += (候之令(_sha, ['治-x', '章-411']) == 'python3 工具/接棒守.py --候主 411'
                    and 候之令(_sha, ['治-' + _sha[:12]]) == 'python3 工具/推.py --候 ' + _sha[:12]
                    and "if 交法 is None and 在主(sha, root)" in open(os.path.abspath(__file__), encoding='utf-8').read()
                    and "已 = 已交之枝(sha, root) if 交法 is None else []" in open(os.path.abspath(__file__), encoding='utf-8').read())  # ⑯之二 同树已交（章标或治枝）⛔再交、印其候之令
    # ⑰默路交（⛔直推）、--直 方直推、--候 方候；直推仍走闸（⛔--no-verify）
    _主 = open(os.path.abspath(__file__), encoding='utf-8').read().rsplit("if __name__ == '__main__':", 1)[1]
    共 += 1; ok += (_主.rstrip().endswith("rc = 交(强=a == ['--强'])\n    sys.exit(rc if rc == 3 else 0 if rc in (0, 2) else 1)")
                    and "if a == ['--直']:\n        rc = 直推()" in _主 and "if a[:1] == ['--候']" in _主)
    # ⑱候之真取（临时裸库）：云端无 备份/报（首报未推）而主枝已含 → 默之 取／查 照见主枝、返 0（⛔同取全败而候满九十分）
    _r, _c = tempfile.mkdtemp(), tempfile.mkdtemp()
    _e = dict({k: v for k, v in os.environ.items() if not k.startswith('GIT_')}, GIT_CONFIG_GLOBAL=os.devnull,
              GIT_AUTHOR_NAME='t', GIT_AUTHOR_EMAIL='t@t', GIT_COMMITTER_NAME='t', GIT_COMMITTER_EMAIL='t@t')
    for _a, _d in ((['git', 'init', '-q', '--bare', _r], _r), (['git', 'init', '-q', '-b', 枝, _c], _c),
                   (['git', 'commit', '-q', '--allow-empty', '-m', 'a'], _c), (['git', 'remote', 'add', 'origin', _r], _c),
                   (['git', 'push', '-q', 'origin', 'HEAD:refs/heads/' + 枝], _c)):
        subprocess.run(_a, cwd=_d, capture_output=True, env=_e)
    _t = _跑(['git', 'rev-parse', 'HEAD'], _c).stdout.strip()
    _钟[0] = 0.0
    with _cl.redirect_stdout(_io.StringIO()):
        _rc = 候(_t, 限分=3, 读=lambda: None, 进=lambda: (True, ''), 今=lambda: _钟[0],
                睡=lambda x: _钟.__setitem__(0, _钟[0] + x), root=_c)
    共 += 1; ok += (bool(_t) and _rc == 0 and _钟[0] == 0 and _取(_c) is True)
    # ⑱之二（1117·GitHub 化之审·I·法用#停钩空转）交之真推（临时裸库）：交成即泊於「治-<sha12>」（平台 Stop 钩之量 0）；
    #   主枝含之 → 候之默进（推报.快进）归主枝、删泊枝；枝正於泊枝即归（主枝挪到 HEAD）；泊不成（云端无其枝）照旧
    import 推报 as _报2
    subprocess.run(['git', 'commit', '-q', '--allow-empty', '-m', '治'], cwd=_c, capture_output=True, env=_e)
    _us = _跑(['git', 'rev-parse', 'HEAD'], _c).stdout.strip()
    _前钩 = _报2.钩之未推(_c)
    with _cl.redirect_stdout(_io.StringIO()) as _o:
        _rc = 交(_c, 交法=lambda 名: subprocess.run(['git', 'push', '-q', 'origin', 'HEAD:refs/heads/' + 名], cwd=_c, capture_output=True, text=True, env=_e))
    _泊当 = _跑(['git', 'symbolic-ref', '-q', '--short', 'HEAD'], _c).stdout.strip()
    _泊钩 = _报2.钩之未推(_c)
    subprocess.run(['git', 'push', '-q', 'origin', _us + ':refs/heads/' + 枝], cwd=_c, capture_output=True, env=_e)   # autopush 之并
    _钟[0] = 0.0
    with _cl.redirect_stdout(_io.StringIO()) as _o2:
        _rc2 = 候(_us, 限分=3, 读=lambda: None, 今=lambda: _钟[0], 睡=lambda x: _钟.__setitem__(0, _钟[0] + x), root=_c)
    共 += 1; ok += (_rc == 0 and _前钩 == 1 and _泊当 == 治名(_us) and _泊钩 == 0 and '✓ 泊：' in _o.getvalue()
                    and _rc2 == 0 and '归' in _o2.getvalue() and _跑(['git', 'symbolic-ref', '-q', '--short', 'HEAD'], _c).stdout.strip() == 枝
                    and _跑(['git', 'rev-parse', 'HEAD'], _c).stdout.strip() == _跑(['git', 'rev-parse', 'origin/' + 枝], _c).stdout.strip() == _us
                    and not _跑(['git', 'branch', '--list', 治名(_us)], _c).stdout.strip() and _报2.钩之未推(_c) == 0)
    subprocess.run(['git', 'commit', '-q', '--allow-empty', '-m', '再治'], cwd=_c, capture_output=True, env=_e)
    subprocess.run(['git', 'push', '-q', 'origin', 'HEAD:refs/heads/章-7'], cwd=_c, capture_output=True, env=_e)
    _报2.泊('章-7', _c)
    subprocess.run(['git', 'commit', '-q', '--allow-empty', '-m', '泊後之新'], cwd=_c, capture_output=True, env=_e)
    with _cl.redirect_stdout(_io.StringIO()):
        _e2 = 枝正(_c)
    _w = _跑(['git', 'rev-parse', 'HEAD'], _c).stdout.strip()
    共 += 1; ok += (_e2 is None and _跑(['git', 'symbolic-ref', '-q', '--short', 'HEAD'], _c).stdout.strip() == 枝
                    and _跑(['git', 'rev-parse', 'refs/heads/' + 枝], _c).stdout.strip() == _w
                    and not _跑(['git', 'branch', '--list', '章-7'], _c).stdout.strip())                    # 枝正於泊枝：归（主枝挪到 HEAD、删泊枝）
    with _cl.redirect_stdout(_io.StringIO()):
        _l = 泊之('治-' + 'f' * 12, _c)
    共 += 1; ok += ('⚠' in _l and _跑(['git', 'symbolic-ref', '-q', '--short', 'HEAD'], _c).stdout.strip() == 枝)   # 泊不成（云端无其枝）→ ⚠、照旧
    import shutil as _sh
    _sh.rmtree(_r, ignore_errors=True); _sh.rmtree(_c, ignore_errors=True)
    # ⑲（1027 坑⑱·#41）覆写之检：已入 git 之档一推删八成而换新、说明无「覆写：」→ 红；小改、新档、说明带「覆写：」、器生之档 → 放
    _w = tempfile.mkdtemp()
    _g2 = lambda *a: subprocess.run(['git'] + list(a), cwd=_w, capture_output=True, text=True, env=_e)
    os.makedirs(os.path.join(_w, '工具')); os.makedirs(os.path.join(_w, '设定', '全书记忆'))
    _旧 = ''.join('旧行 %d\n' % i for i in range(60))
    open(os.path.join(_w, '工具', '坑账.py'), 'w', encoding='utf-8').write(_旧)
    open(os.path.join(_w, '工具', '乙.py'), 'w', encoding='utf-8').write(_旧)
    open(os.path.join(_w, '设定', '全书记忆', '剧情链.md'), 'w', encoding='utf-8').write(_旧)
    _g2('init', '-q', '-b', 枝); _g2('add', '-A'); _g2('commit', '-q', '-m', '基')
    _g2('update-ref', 'refs/remotes/origin/' + 枝, 'HEAD')
    open(os.path.join(_w, '工具', '乙.py'), 'w', encoding='utf-8').write(_旧.replace('旧行 3\n', '改行\n'))
    open(os.path.join(_w, '工具', '丙.py'), 'w', encoding='utf-8').write(''.join('新 %d\n' % i for i in range(80)))
    open(os.path.join(_w, '设定', '全书记忆', '剧情链.md'), 'w', encoding='utf-8').write(''.join('重生 %d\n' % i for i in range(60)))
    _g2('add', '-A'); _g2('commit', '-q', '-m', '小改、新档、器生之档')
    _放 = 覆写之检(_w)
    open(os.path.join(_w, '工具', '坑账.py'), 'w', encoding='utf-8').write(''.join('方法坑账 %d\n' % i for i in range(70)))
    _g2('add', '-A'); _g2('commit', '-q', '-m', '立方法坑账')
    _红 = 覆写之检(_w)
    _g2('commit', '-q', '--allow-empty', '-m', '覆写：坑账.py 旧器已改名 写作坑账.py，此处係有意重立')
    _有由 = 覆写之检(_w)
    _sh.rmtree(_w, ignore_errors=True)
    共 += 1; ok += (_放 == [] and len(_红) == 1 and '工具/坑账.py' in _红[0] and '覆写：' in _红[0] and _有由 == [] and 覆写之检(_u) == [])
    # ⑳（1027 #40② #47·坑⑮）费账之检：本会话已毕之 Run 未入费账 → 红、印 费审 --记；在跑之 Run、已记者、无流目 → 放
    _f = tempfile.mkdtemp()
    os.makedirs(os.path.join(_f, '设定'))
    json.dump({'行': [{'键': 'wf_aaaaaaaa-001'}]}, open(os.path.join(_f, '设定', '费账.json'), 'w', encoding='utf-8'))
    _流 = os.path.join(_f, 'wf')
    def _j(rid, 行, 旧=True):
        d = os.path.join(_流, rid); os.makedirs(d)
        open(os.path.join(d, 'journal.jsonl'), 'w').write(''.join(json.dumps({'type': t}) + '\n' for t in 行))
        if 旧:
            os.utime(os.path.join(d, 'journal.jsonl'), (time.time() - 600, time.time() - 600))
    _j('wf_aaaaaaaa-001', ['launched', 'started', 'result'])                 # 已记
    _j('wf_bbbbbbbb-002', ['launched', 'started', 'started', 'result', 'failed'])   # 已毕而未记 → 红
    _j('wf_cccccccc-003', ['launched', 'started', 'started', 'result'], 旧=False)    # 在跑 → 放
    _j('wf_dddddddd-004', ['launched', 'started'])                           # 无果 → 放
    _费 = 费账之检(_f, 流目=_流)
    共 += 1; ok += (len(_费) == 1 and 'wf_bbbbbbbb-002' in _费[0] and 'wf_cccccccc-003' not in _费[0] and 'wf_aaaaaaaa-001' not in _费[0]
                    and 'python3 工具/费审.py --记 wf_bbbbbbbb-002' in _费[0] and 费账之检(_f, 流目='') == [] and 费账之检(_u) == [])
    _sh.rmtree(_f, ignore_errors=True)
    # ㉑（1027 复核·坑⑤ #4「其格入读者可见之闸」）推之诸守·链之检（等推⛔pgrep／ps|grep、⛔绕 pre-push、写者唯一之 Bash 直推主枝）：
    #   其自测旧只在「费审」之格（器红级·红不拦推）——⑤之守（推.py、链之检.py）之格係 负测·推，故於此并验之
    try:
        import io as _io, contextlib as _cl, 链之检 as _链
        with _cl.redirect_stdout(_io.StringIO()):
            _链好 = _链.自测()
        _链拦 = bool(_链.判('while pgrep -f "git push" >/dev/null; do sleep 30; done', '某枝')) and bool(_链.判('git push origin HEAD:' + 枝, '某枝'))
        _链放 = not _链.判('python3 工具/推.py --等', '某枝') and not _链.判('git push origin HEAD:refs/heads/治-abc', 枝)
    except Exception as e:
        print('  ✗ 链之检 读不出：%s' % e)
        _链好 = _链拦 = _链放 = False
    共 += 1; ok += (_链好 and _链拦 and _链放)
    # ★1117：git worktree（`.git` 是档）——锁落其真目录（⛔崩）；交之枝正⛔挪主枝，直推即红
    _w = tempfile.mkdtemp(); _wg = tempfile.mkdtemp()
    open(os.path.join(_w, '.git'), 'w').write('gitdir: %s\n' % _wg)
    _wl = 取锁(_w); _wl在 = _wl is not None and os.path.exists(os.path.join(_wg, '推.lock')); _wl.close()
    共 += 1; ok += (_git目录(_w) == _wg and _wl在 and _git目录(t) == os.path.join(t, '.git')
                    and 枝正(_w, 交=True) is None and (枝正(_w) or '').startswith('  ✗ 枝正：git worktree'))
    # ㉒（W908 环6·裁五）纸证之闸：临时之仓、桩之 法用之守（--纸证、--纸证 --于 <版> 之印与 rc 照真器之约；其数＝100＋待之数）——
    #   只拦本推所增之纸：逾底、改其源、无封版之笔、HEAD 之数＞分叉点之数 → 3（印 --强 之路）；--强 → 0、记 .git/推.log；
    #   只印 ⚠、rc 0：未改其源；本推未增（〔复核〕回放二：前推 --强 越底入主，写书之坐之治添带真证之法）；
    #   含「封版#N」之笔（〔复核〕回放一：章封添纸〔--验 只 ⚠〕，其後报红而正文之治）；HEAD 未逾底（盘上未提交之纸）；二数算不得；分叉点不得。
    #   ✓／底未立／崩 → (0, '')。交() 之默路真调之（速检之後、存底之前）→ 3、⛔交、记之
    _z = tempfile.mkdtemp()
    _gz = lambda *a: subprocess.run(['git'] + list(a), cwd=_z, capture_output=True, text=True, env=_e)
    os.makedirs(os.path.join(_z, '工具')); os.makedirs(os.path.join(_z, '设定'))
    open(os.path.join(_z, '工具', '法用之守.py'), 'w', encoding='utf-8').write('''import sys, os, json, subprocess
a = sys.argv[1:]
if '--纸证' not in a:
    print('✓ 他'); raise SystemExit(0)
if os.path.exists(os.path.join('.git', '桩崩')):
    raise ValueError('崩')
if '--于' in a:
    if os.path.exists(os.path.join('.git', '桩于崩')):
        print('⚠ 纸证之数 ?（算不得）'); raise SystemExit(2)
    s = subprocess.run(['git', 'show', a[a.index('--于') + 1] + ':设定/法用册.json'], capture_output=True, text=True).stdout
else:
    s = open(os.path.join('设定', '法用册.json'), encoding='utf-8').read()
册 = json.loads(s)
数, 底 = 100 + len(册.get('待') or []), (册.get('纸证') or {}).get('底')
if 底 is None:
    print('⚠ 纸证之数 %d（待 %d）（底 未立）｜纸证之棘轮未立（只印）' % (数, 数 - 100)); raise SystemExit(0)
if 数 > 底:
    print('⛔ 纸证之数 %d（待 %d）（底 %d）｜纸证之数 %d ＞ 底 %d——新添之法／待／令／条须带行为之证' % (数, 数 - 100, 底, 数, 底))
    raise SystemExit(0 if '--于' in a else 1)
print('✓ 纸证之数 %d（待 %d）（底 %d）｜纸证之数 %d ＝ 底 %d' % (数, 数 - 100, 底, 数, 底))
''')
    def _册(提=None, **册):
        open(os.path.join(_z, '设定', '法用册.json'), 'w', encoding='utf-8').write(json.dumps(册, ensure_ascii=False) + '\n')
        if 提:
            _gz('add', '-A'); _gz('commit', '-q', '-m', 提)
    def _正文(字, 提):
        open(os.path.join(_z, 'a.md'), 'w', encoding='utf-8').write(字 + '\n'); _gz('add', '-A'); _gz('commit', '-q', '-m', 提)
    _入主 = lambda: _gz('update-ref', 'refs/remotes/origin/' + 枝, 'HEAD')
    _gz('init', '-q', '-b', 枝)
    _册(None, 纸证={'底': 101}, 待=['x']); _正文('甲', '基'); _入主()
    _平 = 纸证之闸(_z)                                                          # 101 ＝ 底
    _册('总编辑之纸（--强 越底而入主·前推）', 纸证={'底': 101}, 待=['x', 'y']); _入主()
    _正文('乙', '写书之治（正文）'); _未改 = 纸证之闸(_z)                          # 102 ＞ 101 而本推未改其源
    _册('写书之治：添带真证之法（数不升）', 纸证={'底': 101}, 待=['x', 'y'], 法=['真'])
    _未增 = 纸证之闸(_z)                                                        # 回放二：改其源而数 102 → 102
    _册('第475章《某》封版（造式二代·封版#475）', 纸证={'底': 101}, 待=['x', 'y', 'z'], 法=['真'])
    _正文('丙', '写书之治（报红後·正文）'); _含封 = 纸证之闸(_z)                   # 回放一：章封添纸 102 → 103、其後正文之治
    _入主()                                                                     # 章与其治已入主
    _册('总编辑添待（纸）', 纸证={'底': 101}, 待=['x', 'y', 'z', 'w'], 法=['真'])
    _拦, _无基 = 纸证之闸(_z), 纸证之闸(_z, 基='refs/remotes/origin/无此枝')       # 本推 103 → 104
    open(os.path.join(_z, '.git', '桩于崩'), 'w').close(); _于崩 = 纸证之闸(_z); os.remove(os.path.join(_z, '.git', '桩于崩'))
    with _cl.redirect_stdout(_io.StringIO()) as _o:
        _交rc = 交(_z)
    _强 = 纸证之闸(_z, 强=True)
    _志 = open(os.path.join(_z, '.git', '推.log'), encoding='utf-8').read() if os.path.exists(os.path.join(_z, '.git', '推.log')) else ''
    _册(None, 纸证={'底': 104}, 待=['x', 'y', 'z', 'w', 'v'], 法=['真']); _盘纸 = 纸证之闸(_z)   # 盘上未提交之纸 105 ＞ 104，HEAD 之树 104 ⛔逾
    _册(None, 待=['x']); _未立 = 纸证之闸(_z)
    open(os.path.join(_z, '.git', '桩崩'), 'w').close(); _崩 = 纸证之闸(_z)
    _sh.rmtree(_z, ignore_errors=True)
    try:                                                                         # 真器之约：--纸证 之末行与 rc、--于 之数（今仓之 HEAD）
        import 法用之守 as _法
        _约 = _法.纸证之印(102, [], {'纸证': {'底': 101}}).startswith('⛔ 纸证之数') and _法.纸证之判(101, {'纸证': {'底': 101}})[0] == '✓' \
            and "print(纸证之印(数, 分, 册)); sys.exit(1 if 纸证之判(数, 册)[0] == '⛔' else 0)" in open(_法.__file__, encoding='utf-8').read() \
            and isinstance(_纸数于(ROOT, 'HEAD'), int) and _纸数于(ROOT, '无此版·甲') is None
    except Exception as e:
        print('  ✗ 法用之守 读不出：%s' % e)
        _约 = False
    _交体 = open(os.path.abspath(__file__), encoding='utf-8').read().split('\ndef 交(')[1].split('\ndef ')[0]
    _细 = {'平': _平 == (0, ''), '未改': _未改[0] == 0 and '本推未改其源' in _未改[1],
          '未增': _未增[0] == 0 and '本推未增其数' in _未增[1] and '102 → HEAD 102' in _未增[1],
          '含封': _含封[0] == 0 and '本推含封版之笔（封版#475' in _含封[1],
          '拦': _拦[0] == 3 and '设定/法用册.json' in _拦[1] and '本推增纸证 103 → 104' in _拦[1] and 'python3 工具/推.py --强' in _拦[1],
          '无基': _无基[0] == 0 and '分叉点不得' in _无基[1], '于崩': _于崩[0] == 0 and '算不得' in _于崩[1],
          '盘纸': _盘纸[0] == 0 and 'HEAD 之树之数 104 未逾底' in _盘纸[1],
          '交': _交rc == 3 and '⛔ 纸证之闸' in _o.getvalue() and '已交' not in _o.getvalue() and '纸证之闸 ⛔交' in _志,
          '强': _强[0] == 0 and '越之' in _强[1] and '纸证越底（--强）' in _志 and '103 → 104' in _志,
          '未立崩': _未立 == (0, '') and _崩 == (0, ''), '约': _约,
          '序': _交体.index('速红 = 速检(root)') < _交体.index('纸证之闸(root, 强)') < _交体.index("'存底.py'")}
    if not all(_细.values()):
        print('  ✗ ㉒ 纸证之闸：%s' % '、'.join(k for k, v in _细.items() if not v))
    共 += 1; ok += all(_细.values())
    # ㉓（W912 环2②）图之闸：临时之仓、桩之 --验（注 验）——总编辑之坐改器而图旧 → 3（印 --随治 之路）；写书之坐而旧 → 放（⛔增一字）；
    #   鲜 → 放；--强 → 0、记 .git/推.log；含封版之笔、未改其源 → 放；盘上之图已重画而未提交 → 3；分叉点不得 → ⚠ 放；
    #   本坐照 心跳.坐 之序取号、去 session_／cse_；总编辑取 接棒守.总编辑；交() 之序：纸证之闸 → 图之闸 → 存底
    _y = tempfile.mkdtemp()
    _gy = lambda *a: subprocess.run(['git'] + list(a), cwd=_y, capture_output=True, text=True, env=_e)
    os.makedirs(os.path.join(_y, '工具')); os.makedirs(os.path.join(_y, '设定'))
    def _落(p, 字, 提=None):
        open(os.path.join(_y, p), 'w', encoding='utf-8').write(字 + '\n')
        if 提:
            _gy('add', '-A'); _gy('commit', '-q', '-m', 提)
    _gy('init', '-q', '-b', 枝)
    _落('工具/甲.py', 'x = 1'); _落(图之档, '# 图 甲'); _落('a.md', '正', '基')
    _gy('update-ref', 'refs/remotes/origin/' + 枝, 'HEAD')
    _旧验 = lambda: (0, '════ 体系总图·验 ════\n  ⚠ 档旧：首异在第 9 行（档「甲」｜今「乙」）——……\n  ✓ 件 9')
    _鲜验 = lambda: (0, '════ 体系总图·验 ════\n  ✓ 不旧：设定/体系总图.md 与今盘再生逐字同\n  ✓ 件 9')
    _正 = 图之闸(_y, 坐='总甲', 总='总甲', 验=_旧验)                       # 未改其源（基即分叉点）
    _落('a.md', '正二', '写书之治（正文）'); _正二 = 图之闸(_y, 坐='总甲', 总='总甲', 验=_旧验)
    _落('工具/甲.py', 'x = 2', '总编辑之治：改器')
    _拦图 = 图之闸(_y, 坐='总甲', 总='总甲', 验=_旧验)
    _写书 = 图之闸(_y, 坐='写乙', 总='总甲', 验=_旧验)
    _鲜 = 图之闸(_y, 坐='总甲', 总='总甲', 验=_鲜验)
    _强图 = 图之闸(_y, 强=True, 坐='总甲', 总='总甲', 验=_旧验)
    _志图 = open(os.path.join(_y, '.git', '推.log'), encoding='utf-8').read() if os.path.exists(os.path.join(_y, '.git', '推.log')) else ''
    _崩图 = [图之闸(_y, 坐='总甲', 总='总甲', 验=v) for v in (lambda: (1, 'Traceback (most recent call last):\n  File x\nZeroDivisionError'),
                                                         lambda: (0, ''), lambda: (1, '════ 体系总图·验 ════\nTraceback (most recent call last):'))]
    _落(图之档, '# 图 乙'); _未提 = 图之闸(_y, 坐='总甲', 总='总甲', 验=_鲜验)   # 盘上之图已随治而未提交
    _gy('checkout', '-q', '--', 图之档)
    _无基 = 图之闸(_y, 坐='总甲', 总='总甲', 验=_旧验, 基='refs/remotes/origin/无此枝')
    _落('a.md', '正三', '第478章《某》封版（造式二代·封版#478）'); _封图 = 图之闸(_y, 坐='总甲', 总='总甲', 验=_旧验)
    # 〔X195〕屯灰之棘轮：图之半用＋未用＋死只许降（总编辑之坐）；写书之坐、封版之笔照放
    _图样 = lambda a, b, c: '# 图\n- 件 9＝器 5｜用 %d、半用 %d、未用 %d、死 %d｜⛔ 0\n' % (9 - a - b - c, a, b, c)
    _棘 = {'mb': _图样(2, 1, 0), 'HEAD': _图样(2, 2, 0)}
    _增 = 屯灰之增(_y, 'mb', 读=lambda v: _棘[v])
    _棘['HEAD'] = _图样(1, 1, 0); _降 = 屯灰之增(_y, 'mb', 读=lambda v: _棘[v])
    _棘['HEAD'] = '# 图 无一眼'; _缺 = 屯灰之增(_y, 'mb', 读=lambda v: _棘[v])
    _落(图之档, _图样(2, 1, 0).strip(), '图甲'); _gy('update-ref', 'refs/remotes/origin/' + 枝, 'HEAD')
    _落(图之档, _图样(2, 2, 0).strip(), '总编辑之治：添一档无人引')
    _棘拦 = 图之闸(_y, 坐='总甲', 总='总甲', 验=_鲜验)
    _棘写 = 图之闸(_y, 坐='写乙', 总='总甲', 验=_鲜验)
    _棘强 = 图之闸(_y, 强=True, 坐='总甲', 总='总甲', 验=_鲜验)
    _sh.rmtree(_y, ignore_errors=True)
    _棘细 = {'增': '3 → 4' in _增, '降': _降 == '', '缺': _缺 == '', '拦': _棘拦[0] == 3 and 'X195' in _棘拦[1] and '3 → 4' in _棘拦[1],
            '写书放': _棘写 == (0, ''), '强': _棘强[0] == 0 and '越之' in _棘强[1]}
    if not all(_棘细.values()):
        print('  ✗ ㉓之二 屯灰之棘轮：%s' % '、'.join(k for k, v in _棘细.items() if not v))
    共 += 1; ok += all(_棘细.values())
    _旧环 = {k: os.environ.get(k) for k in ('CLAUDE_CODE_REMOTE_SESSION_ID', 'CLAUDE_SESSION_ID', 'CLAUDE_CODE_SESSION_ID')}
    try:
        for k in _旧环:
            os.environ.pop(k, None)
        os.environ['CLAUDE_CODE_SESSION_ID'] = 'fc87a25e-0000'
        os.environ['CLAUDE_CODE_REMOTE_SESSION_ID'] = 'cse_ABC123xyz'
        _坐号 = 本坐()
    finally:
        for k, v in _旧环.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v
    try:
        import 接棒守 as _接
        _总约 = 总编辑之号() == re.sub(r'^(session_|cse_)', '', _接.总编辑) and len(总编辑之号()) >= 8
    except Exception:
        _总约 = False
    _图细 = {'未改': _正 == (0, '') and _正二 == (0, ''),
            '拦': _拦图[0] == 3 and '⛔ 图之闸' in _拦图[1] and 'python3 工具/体系总图.py --随治' in _拦图[1] and '工具/甲.py' in _拦图[1]
                  and 'python3 工具/推.py --强' in _拦图[1],
            '写书放': _写书 == (0, ''), '鲜放': _鲜 == (0, ''),
            '强': _强图[0] == 0 and '越之' in _强图[1] and '图之闸越（--强）' in _志图 and '工具/甲.py' in _志图,
            '未提': _未提[0] == 3 and '未提交' in _未提[1], '无基': _无基[0] == 0 and '分叉点不得' in _无基[1],
            '封放': _封图 == (0, ''), '坐': _坐号 == 'ABC123xyz', '总': _总约,
            '崩⚠': all(x[0] == 0 and '崩或无出' in x[1] for x in _崩图),
            '序': _交体.index('纸证之闸(root, 强)') < _交体.index('图之闸(root, 强)') < _交体.index("'存底.py'")}
    if not all(_图细.values()):
        print('  ✗ ㉓ 图之闸：%s｜%s' % ('、'.join(k for k, v in _图细.items() if not v), str(_拦图)[:120]))
    共 += 1; ok += all(_图细.values())
    # ㉔（W921 环3）图之闸兼验：新法缺等 → 3；工具/_浅.py（库）过；新器 ⓪未归 → 3；写书之坐放；清单旧（--验 之行）→ 3
    _y = tempfile.mkdtemp()
    _gy = lambda *a: subprocess.run(['git'] + list(a), cwd=_y, capture_output=True, text=True, env=_e)
    os.makedirs(os.path.join(_y, '工具')); os.makedirs(os.path.join(_y, '设定'))
    _gy('init', '-q', '-b', 枝)
    _shutil = __import__('shutil')
    _shutil.copy(os.path.join(ROOT, '工具', '体系总图.py'), os.path.join(_y, '工具', '体系总图.py'))
    json.dump({'法': [{'id': '旧法'}], '待': [], '等': {'旧法': '丙'}}, open(os.path.join(_y, '设定', '法用册.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    _落('a.md', '正', '基')
    _gy('update-ref', 'refs/remotes/origin/' + 枝, 'HEAD')
    _落('工具/_浅.py', 'x = 1', '总编辑之治：库')
    _库 = 图之闸(_y, 坐='总甲', 总='总甲', 验=_鲜验)
    json.dump({'法': [{'id': '旧法'}, {'id': '新法'}], '待': [], '等': {'旧法': '丙'}}, open(os.path.join(_y, '设定', '法用册.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    _gy('add', '-A'); _gy('commit', '-q', '-m', '总编辑之治：立新法')
    _缺等 = 图之闸(_y, 坐='总甲', 总='总甲', 验=_鲜验)
    _缺等写 = 图之闸(_y, 坐='写乙', 总='总甲', 验=_鲜验)
    json.dump({'法': [{'id': '旧法'}, {'id': '新法'}], '待': [], '等': {'旧法': '丙', '新法': '乙'}}, open(os.path.join(_y, '设定', '法用册.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    _gy('add', '-A'); _gy('commit', '-q', '-m', '总编辑之治：书其等')
    _有等 = 图之闸(_y, 坐='总甲', 总='总甲', 验=_鲜验)
    _清旧 = 图之闸(_y, 坐='总甲', 总='总甲', 验=lambda: (0, '════ 体系总图·验 ════\n  ✓ 不旧：图\n  ⚠ 执行清单 旧：首异表之第 3 行\n  ✓ 件 9'))
    _落('工具/孤之新器.py', 'x = 1', '总编辑之治：添器')
    _未归 = 图之闸(_y, 坐='总甲', 总='总甲', 验=_鲜验)
    _shutil.rmtree(_y, ignore_errors=True)
    _清细 = {'库过': _库 == (0, ''), '缺等拦': _缺等[0] == 3 and '新添之法／待缺「等」1：新法' in _缺等[1], '写书放': _缺等写 == (0, ''),
            '有等过': _有等 == (0, ''), '清旧拦': _清旧[0] == 3 and '执行清单 旧' in _清旧[1],
            '未归拦': _未归[0] == 3 and '⓪未归 1：工具/孤之新器.py' in _未归[1]}
    if not all(_清细.values()):
        print('  ✗ ㉔ 图之闸兼验（W921 环3）：%s｜%s' % ('、'.join(k for k, v in _清细.items() if not v), str((_缺等, _未归))[:200]))
    共 += 1; ok += all(_清细.values())
    # ㉘（X195·1129 #12）窗界之棘轮：临时之仓、真之 窗界哨.py（拷入·其 --于 二跑）——总编辑之坐增未答之窗 → 3（印其名、答之路、--强）；
    #   写书之坐、未改其源、答之（窗界账 ✅ 其名）→ 放；换形（去一旧窗、添一新窗·数不升）→ 3（⛔数之差：杀「len 之比」之变）；
    #   --强 → 0、记 .git/推.log；含封版之笔 → ⚠ 放；分叉点不得、逾时（限极小）、算不得（器之末行不合）→ ⚠ 放；章-N 之枝 → 放；
    #   真仓之约：--于 HEAD 之键数 ＝ 盘上 窗界哨.扫／对档 之未答（树未改之档时）；交() 之序：图之闸 → 窗界之棘轮 → 存底。
    #   ⛔本段之码不书窗之字面（窗界哨扫本档即认作真窗）：窗与其名俱当场拼出。
    _w = tempfile.mkdtemp()
    _gw = lambda *a: subprocess.run(['git'] + list(a), cwd=_w, capture_output=True, text=True, env=_e)
    os.makedirs(os.path.join(_w, '工具')); os.makedirs(os.path.join(_w, '设定'))
    __import__('shutil').copy(os.path.join(ROOT, '工具', '窗界哨.py'), os.path.join(_w, '工具', '窗界哨.py'))
    def _落w(p, 字, 提=None):
        open(os.path.join(_w, p), 'w', encoding='utf-8').write(字 + '\n')
        if 提:
            _gw('add', '-A'); _gw('commit', '-q', '-m', 提)
    _式 = lambda 界, 长: 'r' + "'" + '[' + '^' + 界 + ']{0,%d}' % 长 + "'"           # 窗之字面（拼）
    _名 = lambda 档, 界, 长: '%s ‖ [' % 档 + '^' + 界 + ']{0,%d} ‖ #1' % 长          # 窗界哨.键 之式（拼）
    _答 = lambda *名们: '# 窗界账\n' + ''.join('| ✅ | `x` | 1 | `y` | 2 | 。 | `%s` | 判对：样 |\n' % k for k in 名们)
    _gw('init', '-q', '-b', 枝)
    _落w('工具/甲.py', 'x = ' + _式('。\\n', 9)); _落w('工具/旧.py', 'y = ' + _式('。', 12)); _落w('设定/窗界账.md', _答())
    _落w('a.md', '正', '基'); _gw('update-ref', 'refs/remotes/origin/' + 枝, 'HEAD')
    _W = lambda **k: 窗界之棘轮(_w, 坐=k.pop('坐', '总甲'), 总='总甲', **k)
    _落w('a.md', '正二', '写书之治（正文）'); _窗未改 = _W()
    _落w('工具/乙.py', 'z = ' + _式('\\n', 30), '总编辑之治：添一窗缺句号')
    _窗拦, _窗写 = _W(), _W(坐='写乙')
    _原坐, _原总 = 本坐, 总编辑之号                                               # 交() 之默路真调之（坐＝总）→ 3、⛔交、记之
    try:
        globals()['本坐'] = globals()['总编辑之号'] = lambda: '总甲'
        with _cl.redirect_stdout(_io.StringIO()) as _ow:
            _窗交rc = 交(_w)
    finally:
        globals()['本坐'], globals()['总编辑之号'] = _原坐, _原总
    _窗强 = _W(强=True)
    _志窗 = open(os.path.join(_w, '.git', '推.log'), encoding='utf-8').read() if os.path.exists(os.path.join(_w, '.git', '推.log')) else ''
    _窗无基, _窗逾 = _W(基='refs/remotes/origin/无此枝'), _W(限=0.0001)
    __import__('shutil').copy(os.path.join(_w, '工具', '窗界哨.py'), os.path.join(_w, '.git', '窗.bak'))
    _落w('工具/窗界哨.py', "print('窗界哨·于 HEAD：坏')"); _窗崩 = _W()
    __import__('shutil').copy(os.path.join(_w, '.git', '窗.bak'), os.path.join(_w, '工具', '窗界哨.py'))
    _落w('设定/窗界账.md', _答(_名('乙.py', '\\n', 30)), '总编辑之治：答之'); _窗答 = _W()
    _落w('工具/旧.py', 'y = 1'); _落w('工具/丁.py', 'w = ' + _式('；', 6), '总编辑之治：去一旧窗、添一新窗'); _窗换 = _W()
    _落w('工具/戊.py', 'v = ' + _式('，', 5), '第503章《某》封版（造式二代·封版#503）'); _窗封 = _W()
    _gw('checkout', '-q', '-b', '章-503'); _窗章 = _W()
    __import__('shutil').rmtree(_w, ignore_errors=True)
    try:                                                                         # 真仓之约：--于 HEAD 之未答 ＝ 盘上之未答（盘上 工具/*.py、窗界账 未改於 HEAD 时）
        import 窗界哨 as _窗器
        _真键 = _未答于(ROOT, 'HEAD', 20)
        _盘净 = _跑(['git', 'diff', '--quiet', 'HEAD', '--'] + list(窗界之源), ROOT).returncode == 0
        _真约 = isinstance(_真键, set) and (not _盘净 or _真键 == _窗器.未答(_窗器.扫(), open(os.path.join(ROOT, '设定', '窗界账.md'), encoding='utf-8').read()))
    except Exception as _e28:
        print('  ✗ ㉘ 真仓之约崩：%s' % _e28); _真约 = False
    _窗交体 = open(os.path.abspath(__file__), encoding='utf-8').read().split('\ndef 交(')[1].split('\ndef ')[0]
    _乙名 = _名('乙.py', '\\n', 30)
    _窗细 = {'未改': _窗未改 == (0, ''),
            '拦': _窗拦[0] == 3 and '⛔ 窗界之棘轮' in _窗拦[1] and _乙名 in _窗拦[1] and '未答 1 → 2' in _窗拦[1]
                  and '设定/窗界账.md' in _窗拦[1] and 'python3 工具/推.py --强' in _窗拦[1],
            '写书放': _窗写 == (0, ''), '强': _窗强[0] == 0 and '越之' in _窗强[1] and '窗界之棘轮越（--强）' in _志窗 and _乙名 in _志窗,
            '无基': _窗无基[0] == 0 and '分叉点不得' in _窗无基[1], '逾时': _窗逾[0] == 0 and '逾' in _窗逾[1],
            '崩⚠': _窗崩[0] == 0 and '算不得' in _窗崩[1], '答放': _窗答 == (0, ''),
            '换形拦': _窗换[0] == 3 and '丁.py' in _窗换[1] and '未答 1 → 1' in _窗换[1],
            '封⚠': _窗封[0] == 0 and '含封版之笔' in _窗封[1] and '戊.py' in _窗封[1], '章放': _窗章 == (0, ''), '真约': _真约,
            '交': _窗交rc == 3 and '⛔ 窗界之棘轮' in _ow.getvalue() and '已交' not in _ow.getvalue() and '窗界之棘轮 ⛔交' in _志窗,
            '序': -1 < _窗交体.find('图rc, 图语 = 图之闸(root, 强)') < _窗交体.find('窗rc, 窗语 = 窗界之棘轮(root, 强)') < _窗交体.find("'存底.py'")
                  and 'return 窗rc' in _窗交体}
    if not all(_窗细.values()):
        print('  ✗ ㉘ 窗界之棘轮：%s｜%s' % ('、'.join(k for k, v in _窗细.items() if not v), str(_窗拦)[:160]))
    共 += 1; ok += all(_窗细.values())
    # 〔W919 落地之查·病十〕手排之检 崩 → 只 ⚠、返 []（⛔落 速检 之「判不出」之红而拦治枝之推）
    import _手排 as _手, contextlib, io
    _原手 = _手.手排之检
    try:
        _手.手排之检 = lambda root, 基: 1 / 0
        with contextlib.redirect_stdout(io.StringIO()) as _hb:
            _崩出 = 手排之检(ROOT, 'HEAD')
    finally:
        _手.手排之检 = _原手
    # 〔X174〕章坐之推之判：只带 _器之迹.md（总编辑之推）→ 非章坐；带他档 → 章坐
    _章判 = (not 章坐之推('版本/第491章/_器之迹.md\n设定/费账.json\n') and 章坐之推('版本/第491章/_器之迹.md\n版本/第491章/稿一.md\n')
            and not 章坐之推(''))
    if not _章判:
        print('  ✗ X174 章坐之推：只带 _器之迹.md 者⛔作章坐')
    共 += 1; ok += _章判
    _手过 = _崩出 == [] and '⚠ 手排之检 崩' in _hb.getvalue()
    if not _手过:
        print('  ✗ ㉕ 手排之检 崩 → 只 ⚠（落地之查·病十）：%r' % (_崩出,))
    共 += 1; ok += _手过
    # ㉗〔W919 环14·号撞〕新号之撞：临时之仓——本推新立之号而在飞之枝（集）已用於他行 → 红；集无之 → 静；本推新添重号 → 红；
    #   本推之 diff 带 版本/第N章/ → 只 ⚠ ⛔拦；器崩 → 只 ⚠；速检载之
    _n = tempfile.mkdtemp()
    _gn = lambda *a: subprocess.run(['git'] + list(a), cwd=_n, capture_output=True, text=True, env=_e)
    os.makedirs(os.path.join(_n, '设定'))
    _账n = '## 未治\n| 号 | 缺 | 源 | 主 | 限 |\n|---|---|---|---|---|\n| X1 | 甲之病 | s | t | 490 前 |\n| X2 | 乙之病 | s | t | 490 前 |\n'
    open(os.path.join(_n, '设定', '瑕疵总账.md'), 'w', encoding='utf-8').write(_账n)
    _gn('init', '-q'); _gn('add', '-A'); _gn('commit', '-qm', 'a'); _gn('update-ref', 'refs/remotes/origin/' + 枝, 'HEAD')
    open(os.path.join(_n, '设定', '瑕疵总账.md'), 'w', encoding='utf-8').write(_账n + '| X3 | 丙之病 | s | t | 490 前 |\n')
    _gn('commit', '-qam', 'b')
    with contextlib.redirect_stdout(io.StringIO()):
        _n撞 = 新号之撞(_n, 集={'refs/remotes/origin/治-aaaa': {'X3': ['他坐之条'], 'X1': ['甲之病']}})
        _n静 = 新号之撞(_n, 集={'refs/remotes/origin/治-aaaa': {'X1': ['甲之病']}, 'refs/remotes/origin/治-bbbb': {'X3': ['丙之病']}})
    open(os.path.join(_n, '设定', '瑕疵总账.md'), 'w', encoding='utf-8').write(_账n + '| X3 | 丙之病 | s | t | 490 前 |\n| X2 | 丁之病 | s | t | 490 前 |\n')
    _gn('commit', '-qam', 'c')
    with contextlib.redirect_stdout(io.StringIO()):
        _n重 = 新号之撞(_n, 集={})
    os.makedirs(os.path.join(_n, '版本', '第9章')); open(os.path.join(_n, '版本', '第9章', 'a'), 'w').write('1')
    _gn('add', '-A'); _gn('commit', '-qm', 'd')
    with contextlib.redirect_stdout(io.StringIO()) as _n印:
        _n章 = 新号之撞(_n, 集={})
    class _坏集(dict):
        def items(s): raise RuntimeError('坏')
    with contextlib.redirect_stdout(io.StringIO()) as _n崩印:
        _n崩 = 新号之撞(_n, 集=_坏集({'x': {}}))
    _sh.rmtree(_n, ignore_errors=True)
    _n过 = (len(_n撞) == 1 and 'X3' in _n撞[0] and '治-aaaa' in _n撞[0] and '--新号' in _n撞[0] and _n静 == []
            and len(_n重) == 1 and '新添重号 X2' in _n重[0] and _n章 == [] and '只 ⚠' in _n印.getvalue() and 'X2' in _n印.getvalue()
            and _n崩 == [] and '崩' in _n崩印.getvalue() and 新号之撞 in [x for x in (覆写之检, 费账之检, 手排之检, 新号之撞)]
            and '新号之撞)' in open(os.path.abspath(__file__), encoding='utf-8').read().split('def 速检(')[1].split('\ndef ')[0])
    if not _n过:
        print('  ✗ ㉗ 新号之撞：%r %r %r %r %r' % (_n撞, _n静, _n重, _n章, _n崩))
    共 += 1; ok += _n过
    # ㉖〔W919·X146〕origin 之址自正（工具/_仓.py·诸局显传 环·GITHUB_ACTIONS=true 之片同果）；__main__ 於 --自测 之後首步调之、记 推.log
    try:
        import _仓
        _仓局 = _仓.自测之局()
        _主26 = open(os.path.abspath(__file__), encoding='utf-8').read().rsplit("if __name__ == '__main__':", 1)[1]
        _仓局.append(('X146 推.__main__ 首步（--自测 之後、--状 之前）调 _仓.正址之验 而记 推.log',
                     _主26.index('sys.exit(0 if 自测() else 1)') < _主26.index('_仓.正址之验(ROOT)') < _主26.index("if a == ['--状']")
                     and '_记(ROOT, _址)' in _主26))
    except Exception as _e26:
        _仓局 = [('X146 _仓 之局崩：%s' % _e26, False)]
    for _n26, _c26 in _仓局:
        if not _c26:
            print('  ✗ ㉖ %s' % _n26)
    共 += 1; ok += all(_c for _, _c in _仓局)
    print('推·自测 %d/%d%s' % (ok, 共, ' 全通' if ok == 共 else ' ⛔未过'))
    return ok == 共


if __name__ == '__main__':
    a = sys.argv[1:]
    if a == ['--自测']:
        sys.exit(0 if 自测() else 1)
    try:                             # 〔W919·X146〕首步：origin 之址被环境改回旧仓即正之（工具/_仓.py·GitHub 之机、本地之路⛔动）、印一行入 .git/推.log
        import _仓
        _址 = _仓.正址之验(ROOT)
        if _址:
            print(_址); _记(ROOT, _址)
    except Exception as _e:
        print('⚠ origin 之址之验不成：%s' % _e)
    if a == ['--状']:
        状(); sys.exit(0)
    if a == ['--等']:
        sys.exit(0 if 等() else 1)
    if a[:1] == ['--候'] and len(a) >= 2:
        sys.exit(候(a[1], int(a[2]) if len(a) > 2 and a[2].isdigit() else 90))
    if a == ['--直']:
        rc = 直推()
        sys.exit(0 if rc in (0, 2) else 1)
    if a and a != ['--强']:
        print(__doc__); sys.exit(2)
    rc = 交(强=a == ['--强'])
    sys.exit(rc if rc == 3 else 0 if rc in (0, 2) else 1)
