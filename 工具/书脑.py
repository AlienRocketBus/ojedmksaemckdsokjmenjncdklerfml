#!/usr/bin/env python3
"""书脑（W925·作者 1128／1203 令「对全书了如指掌……做出最好的改书的方案」）——零 token 之诊料之口。

只供料、⛔下判、⛔改书一字；改与不改仍由蒙名比胜与盲读定之（作者 1201 慎改之令）。
⛔复写已有之算：剧情全图（生／一章／一线／行家评析）、查典（印／章式）、体系总图（_质之级）俱 import 而用。
⛔落常档之谱：每回即算、只印（预审 wf_3e337981-02d 取险之防）。

用法：
  python3 工具/书脑.py 章 N            # 一章之全：剧情全图之一章（漏／升原样）＋诊料（1—379 三席之节、病册之条、判後改否；380 起 soft、胜稿分旁注）＋设定之落
  python3 工具/书脑.py 节 起 止        # 一节之诊料汇（一回 生 之 ctx·⛔逐章重跑）
  python3 工具/书脑.py 开篇 [k]        # 前 k 章（默 10）之专诊：三席逐章之节之摘＋十章段之总判诸节之目＋判後改否（W932 第1—3章之首诊）
  python3 工具/书脑.py 弱 [起 止]      # 诊之序（默 1—100）：1—379 以病册引行之数按千字归一、380 起以 soft——两尺不可比、⛔跨段合排、⛔为改之判
  python3 工具/书脑.py 线料 名 词       # 环3 之片料（设定线之账之席只读此）
  python3 工具/书脑.py 问 词…          # 查典之诸层＋剧情全图一线之迹
  python3 工具/书脑.py 引 N[:L] [--全] # 被引之网（五式）：承载／诊分栏、账档默⛔入；＋词之回声（无行号引≠无下游）
  python3 工具/书脑.py --引验 <还账单.json> | --引验 --章 N   # 改前之查：所改诸行之下游｜整章重写之全部被引（带引後之文）
  python3 工具/书脑.py --验            # 今树之实跑之验（全测之格调之）
  python3 工具/书脑.py --自测
"""
import os, re, sys, glob, json, io, time, subprocess, contextlib
import os as _o, sys as _s
_s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__)))
try:
    import _账  # 跑账·自记（工具/跑账.py）
except Exception:
    pass

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, '工具'))
通读目 = os.path.join(ROOT, '设定', '大升级通读')
病册目 = os.path.join(ROOT, '设定', '全书病册')
判之日 = '2026-09-30'          # 大升级通读与全书病册之立日（其後所改之章，旧判「待复核」）
汉 = '零〇一二三四五六七八九十百千'


def _num(s):
    s = str(s)
    if s.isdigit():
        return int(s)
    import 自走
    return 自走._num(s)


_正文图 = {}


def 正文档(n, root=ROOT):
    if root not in _正文图:
        m = {}
        for f in glob.glob(os.path.join(root, '正文', '*.md')):
            r = re.search(r'第([%s]+)章' % 汉, os.path.basename(f))
            if r:
                m[_num(r.group(1))] = f
        _正文图[root] = m
    return _正文图[root].get(n)


def 末章(root=ROOT):
    正文档(1, root)
    return max(_正文图[root]) if _正文图[root] else 0


def 正文之行(n, root=ROOT):
    f = 正文档(n, root)
    return open(f, encoding='utf-8').read().split('\n') if f else []


def 白文字数(n, root=ROOT):
    L = 正文之行(n, root)
    t = '\n'.join(L)
    t = t.split('【本章亮点】')[0]
    return len(re.sub(r'\s', '', t))


def 判後改否(n, root=ROOT):
    """→ 09-30 後改过此章之提交（短号）之列；读不得即 None。"""
    f = 正文档(n, root)
    if not f:
        return None
    try:
        out = subprocess.run(['git', '-c', 'core.quotepath=off', 'log', '--since=' + 判之日, '--format=%h', '--', os.path.relpath(f, root)],
                             cwd=root, capture_output=True, text=True, timeout=60).stdout.split()
        return out
    except Exception:
        return None


# ── 引之式（五式·带界）──
式_半 = re.compile(r'(?<![0-9A-Za-z_])([1-9]\d{0,2}):([1-9]\d{0,3})(?:\s*[—–\-~～]\s*(\d{1,4}))?(?![0-9A-Za-z])')
式_全 = re.compile(r'(?<![0-9A-Za-z_])([1-9]\d{0,2})：([1-9]\d{0,3})(?:\s*[—–\-~～]\s*(\d{1,4}))?(?![0-9A-Za-z])')
式_第 = re.compile(r'第(\d{1,3})章第(\d{1,4})行')
式_裸 = re.compile(r'(?<![0-9])[:：](\d{1,4})(?:\s*[—–\-~～]\s*(\d{1,4}))?(?![0-9])')
式_章 = re.compile(r'(?<![0-9])(\d{1,3}):|第(\d{1,3})章')


def _时乎(行, s, e):
    """「08-09 01:05」「12:58 UTC」「T03:31」之时刻⛔作引。"""
    前, 後 = 行[max(0, s - 7):s], 行[e:e + 5]
    return bool(re.search(r'\d{1,2}[-/]\d{1,2}[\sT]*$|T$', 前) or re.match(r'\s*(UTC|Z\b|:\d)', 後))


def 行中之引(行, 前章=None, 目章=None):
    """→ [(章, 起, 止, 式)]；「:L」归目章（版本/第N章/）或本行／前文最近之章（前章）；归不得之章作 None。"""
    出 = []
    占 = []
    for 式, 名 in ((式_半, '半'), (式_全, '全')):
        for m in 式.finditer(行):
            if _时乎(行, m.start(), m.end()):
                占.append((m.start(), m.end()))
                continue
            a, b = int(m.group(2)), int(m.group(3) or m.group(2))
            出.append((int(m.group(1)), a, max(a, b), 名))
            占.append((m.start(), m.end()))
    for m in 式_第.finditer(行):
        出.append((int(m.group(1)), int(m.group(2)), int(m.group(2)), '第'))
    for m in 式_裸.finditer(行):
        if any(s <= m.start() < e for s, e in 占):
            continue
        前 = 行[:m.start()]
        近 = [int(x or y) for x, y in 式_章.findall(前)]
        章 = 目章 or (近[-1] if 近 else 前章)
        a, b = int(m.group(1)), int(m.group(2) or m.group(1))
        出.append((章, a, max(a, b), '裸'))
    return 出


账档式 = re.compile(r'(改单账\.json|修改清单|/回执_|费账\.json|跑账|_器之迹|工作流账\.json|/_台账\.json|/_席记\.json|/_席之因\.json|/_补前稿账\.json|设定/方案/|设定/剧情庭题/)')
诊档式 = re.compile(r'(设定/大升级通读/|设定/全书病册/|设定/大审_至第|设定/大审_|/_十一轮|/_总核)')
自生式 = re.compile(r'(设定/全书记忆/剧情全图\.md|设定/书脑/|设定/全书记忆/剧情链\.md|设定/体系总图\.md|设定/执行清单\.md)')
稿档式 = re.compile(r'(/v\d+\.md$|/起草_|/_料(_前文)?\.md$|/_承\.js$)')


def _诸档(root=ROOT, 全=False):
    fs = []
    for d, _, ns in os.walk(os.path.join(root, '设定')):
        for x in ns:
            if x.endswith(('.md', '.json')):
                fs.append(os.path.join(d, x))
    for d in glob.glob(os.path.join(root, '版本', '第*章')):
        for x in os.listdir(d):
            if x.endswith(('.md', '.json', '.js')):
                fs.append(os.path.join(d, x))
    出 = []
    for f in fs:
        r = os.path.relpath(f, root).replace(os.sep, '/')
        if 自生式.search(r) or 稿档式.search(r):
            continue
        if 账档式.search(r) and not 全:
            continue
        出.append((f, r))
    for n, f in sorted((_正文图.get(root) or {}).items()):
        出.append((f, os.path.relpath(f, root).replace(os.sep, '/') + '#骨记'))
    return 出


def 被引(n, l=None, root=ROOT, 全=False):
    """→ {'承载': [(档:行, 片)], '诊': {档: 数}, '未归': 数}。l=None 即本章任一行之引。"""
    正文档(1, root)
    承, 诊, 未归 = [], {}, 0
    for f, r in _诸档(root, 全):
        骨 = r.endswith('#骨记')
        try:
            L = open(f, encoding='utf-8').read().split('\n')
        except Exception:
            continue
        if 骨:
            k = next((i for i, x in enumerate(L) if '【本章亮点】' in x), None)
            if k is None:
                continue
            起 = k
        else:
            起 = 0
        m = re.search(r'版本/第(\d+)章/', r)
        目章 = int(m.group(1)) if m else None
        if 骨:
            mm = re.search(r'第([%s]+)章' % 汉, os.path.basename(f))
            目章 = _num(mm.group(1)) if mm else None
        前章 = None
        for i in range(起, len(L)):
            x = L[i]
            if not re.search(r'[:：]\d|第\d+章第\d+行', x):
                近 = [int(a or b) for a, b in 式_章.findall(x)]
                if 近:
                    前章 = 近[-1]
                continue
            for 章, a, b, 名 in 行中之引(x, 前章, 目章):
                if 章 is None:
                    未归 += 1
                    continue
                if 章 != n or (l is not None and not (a <= l <= b)):
                    continue
                if 骨 and 章 == 目章 and 名 == '裸':
                    pass
                if 诊档式.search(r):
                    诊[r] = 诊.get(r, 0) + 1
                else:
                    j = x.find(str(a))
                    承.append(('%s:%d' % (r, i + 1), x[max(0, j - 10): j + 30].strip()))
                break
            近 = [int(a or b) for a, b in 式_章.findall(x)]
            if 近:
                前章 = 近[-1]
    return {'承载': 承, '诊': 诊, '未归': 未归}


_全书之文 = {}


def 词之回声(n, l, root=ROOT, 至多=6):
    """所指之行之稀串（4 字·全书现 1—30 回）→ 他章之所现；无行号引≠无下游。"""
    L = 正文之行(n, root)
    if not (1 <= l <= len(L)):
        return []
    行 = re.sub(r'[\s「」『』，。、！？；：…—“”‘’（）]', '', L[l - 1])
    if root not in _全书之文:
        _全书之文[root] = {m: '\n'.join(正文之行(m, root)).split('【本章亮点】')[0] for m in sorted(_正文图[root])}
    书 = _全书之文[root]
    合 = '\n'.join(书.values())
    候 = []
    for i in range(len(行) - 3):
        s = 行[i:i + 4]
        c = 合.count(s)
        if 2 <= c <= 30:
            候.append((c, s))
    候.sort()
    出, 见 = [], set()
    for c, s in 候:
        if s in 见 or any(s[:3] in y or s[1:] in y for y in 见):
            continue
        见.add(s)
        章们 = [m for m, t in 书.items() if m != n and s in t]
        if 章们:
            出.append((s, c, 章们[:12]))
        if len(出) >= 至多:
            break
    return 出


def _席节(n, root=ROOT):
    """→ [(席, 档, 起行, 止行, 文)]：三席档中本章之节（标题含 第N章／第汉数章）。"""
    出 = []
    for f in sorted(glob.glob(os.path.join(root, '设定', '大升级通读', '第*章_*.md'))):
        m = re.search(r'第(\d+)-(\d+)章_(.+)\.md$', os.path.basename(f))
        if not m or not (int(m.group(1)) <= n <= int(m.group(2))):
            continue
        L = open(f, encoding='utf-8').read().split('\n')
        for i, x in enumerate(L):
            h = re.match(r'^(#{2,4})\s', x)
            if not h:
                continue
            r = re.search(r'第(\d+|[%s]+)章' % 汉, x)
            if not r or _num(r.group(1)) != n:
                continue
            级 = len(h.group(1))
            j = i + 1
            while j < len(L) and not (re.match(r'^(#{1,4})\s', L[j]) and len(re.match(r'^(#+)', L[j]).group(1)) <= 级):
                j += 1
            出.append((m.group(3), os.path.relpath(f, root), i + 1, j, '\n'.join(L[i:j]).strip()))
            break
    return 出


def _病册条(n, root=ROOT):
    """→ [(档:行, 片)]：病册八册中引本章之行。"""
    出 = []
    for f in sorted(glob.glob(os.path.join(root, '设定', '全书病册', '*.md'))):
        r = os.path.relpath(f, root)
        for i, x in enumerate(open(f, encoding='utf-8').read().split('\n')):
            if any(章 == n for 章, *_ in 行中之引(x) if 章):
                出.append(('%s:%d' % (r, i + 1), x.strip()[:160]))
    return 出


def _质380(n, root=ROOT):
    soft = 胜 = None
    try:
        import 体系总图
        soft, _ = 体系总图._质之级(root, n)
    except Exception:
        pass
    try:
        import 剧情全图
        p = os.path.join(root, '版本', '第%d章' % n, '_行家评.md')
        if os.path.exists(p):
            r = 剧情全图.行家评析(open(p, encoding='utf-8').read())
            胜 = r and r.get('十分')
    except Exception:
        pass
    return soft, 胜


@contextlib.contextmanager
def _一回生(root=ROOT):
    """剧情全图.生 一回而复用（⛔逐章重跑·约 4.3 秒一回）。"""
    import 剧情全图
    原 = 剧情全图.生
    存 = 原(root)
    剧情全图.生 = lambda root=root, 器=None: 存
    try:
        yield 剧情全图, 存
    finally:
        剧情全图.生 = 原


def _截印(f, *a):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        try:
            f(*a)
        except Exception as e:
            print('⚠ 崩：%s' % e)
    return buf.getvalue()


def 设定之落(n, root=ROOT):
    """裁档、圣经引本章者：带引文或「落／载／已写」者为落，余为提及（章式取自 查典.章式·⛔另写）。"""
    import 查典
    落, 提 = [], []
    fs = sorted(glob.glob(os.path.join(root, '设定', '裁_*.md'))) + [os.path.join(root, '设定', '00_镇冢秘术_唯一总圣经.md')]
    for f in fs:
        if not os.path.exists(f):
            continue
        r = os.path.relpath(f, root)
        for i, x in enumerate(open(f, encoding='utf-8').read().split('\n')):
            if any(int(a or b) == n for a, b in 查典.章式.findall(x)):
                (落 if re.search(r'「[^」]{2,}」|落|载|已写', x) else 提).append('%s:%d' % (r, i + 1))
    return 落, 提


def 一章之诊(n, root=ROOT, ctx之器=None, 详=True):
    L = []
    末 = 末章(root)
    if ctx之器:
        印 = _截印(ctx之器.一章, n, root)
        L.append(印.rstrip() if '无详记' not in 印 else '  剧情全图：缺·待封版（第 %d 章无详记）' % n)
    改 = 判後改否(n, root)
    待 = bool(改)
    L.append('  ── 诊料（书脑·只供料、⛔下判）──')
    L.append('  判後改否：%s' % ('读不得' if 改 is None else ('改过 %d 回（%s…）——旧判「待复核」' % (len(改), '、'.join(改[:3])) if 改 else '未改（旧判之行号仍有效）')))
    if n <= 379:
        节 = _席节(n, root)
        L.append('  三席之节：%s' % ('；'.join('%s %s:%d—%d' % (席, 档, a, b) for 席, 档, a, b, _ in 节) or '缺'))
        if 详:
            for 席, 档, a, b, 文 in 节:
                L.append('   〔%s〕%s' % (席, 文[:700].replace('\n', '\n      ') + ('…' if len(文) > 700 else '')))
        病 = _病册条(n, root)
        L.append('  病册引本章之行：%d%s' % (len(病), '（待复核）' if 待 else ''))
        if 详:
            for k, x in 病[:12]:
                L.append('    %s｜%s' % (k, x))
    else:
        soft, 胜 = _质380(n, root)
        L.append('  380 起之尺：soft %s｜胜稿分（十分制·旁注）%s｜盲读「想否」476 起饱和⛔入' % ('缺' if soft is None else soft, '缺' if 胜 is None else 胜))
    落, 提 = 设定之落(n, root)
    L.append('  设定之落：落 %d（%s）｜提及 %d' % (len(落), '、'.join(落[:5]), len(提)))
    if n > 末:
        L.append('  ⚠ 第 %d 章逾末章 %d：正文缺·待封版' % (n, 末))
    return '\n'.join(L)


def 弱(起=1, 止=100, root=ROOT):
    行 = []
    for n in range(起, 止 + 1):
        if not 正文档(n, root):
            continue
        if n <= 379:
            字 = max(白文字数(n, root), 1)
            k = len(_病册条(n, root))
            行.append(('甲', n, round(k / (字 / 1000.0), 2), k, bool(判後改否(n, root))))
        else:
            soft, _ = _质380(n, root)
            行.append(('乙', n, soft, soft, False))
    print('════ 书脑·诊之序（第 %d—%d 章）════' % (起, 止))
    print('  ⚠ 两尺不可比、只为诊之序、⛔为改之判（改与否由蒙名比胜与盲读定）')
    甲 = sorted([x for x in 行 if x[0] == '甲' and not x[4]], key=lambda x: -x[2])
    复 = [x for x in 行 if x[0] == '甲' and x[4]]
    乙 = sorted([x for x in 行 if x[0] == '乙' and x[2] is not None], key=lambda x: -x[2])
    if 甲 or 复:
        print('  ── 1—379：病册引行之数／千字（09-30 後未改者）──')
        for _, n, v, k, _ in 甲[:30]:
            print('    第%d章  %.2f（%d 行）' % (n, v, k))
        if 复:
            print('  ── 1—379：09-30 後改过（旧病待复核·⛔计入序）：%s' % '、'.join(str(x[1]) for x in 复))
    if 乙:
        print('  ── 380 起：soft 之数 ──')
        for _, n, v, _, _ in 乙[:30]:
            print('    第%d章  soft %s' % (n, v))
    缺 = [x[1] for x in 行 if x[0] == '乙' and x[2] is None]
    if 缺:
        print('  380 起 soft 缺：%s' % '、'.join(map(str, 缺)))
    return 0


def 开篇(k=10, root=ROOT, 全=False):
    print('════ 书脑·开篇之专诊（第 1—%d 章·W932 首诊料）════' % k)
    法 = os.path.join(root, '设定', '後续总法.md')      # W930 已裁之二稿之法：路由表与段之法（W932 照行）
    if os.path.exists(法):
        L = open(法, encoding='utf-8').read().split('\n')
        节 = [(i + 1, x.lstrip('# ')) for i, x in enumerate(L) if re.match(r'^###? ', x) and re.search(r'路由表|段一|段二|段三|审之单元', x)]
        print('  〔二稿之法·W930 已裁〕设定/後续总法.md：%s' % '；'.join('%d %s' % (i, x[:16]) for i, x in 节))
        三证 = os.path.join(root, '设定', '_草', 'W930', '三证_第1-3章.md')
        if os.path.exists(三证):
            print('  〔第1—3章之三证〕%s' % os.path.relpath(三证, root))
    for f in sorted(glob.glob(os.path.join(root, '设定', '大升级通读', '第1-10章_*.md'))):
        L = open(f, encoding='utf-8').read().split('\n')
        目 = [(i + 1, x) for i, x in enumerate(L) if re.match(r'^##\s', x) and not re.search(r'第(\d+|[%s]+)章' % 汉, x)]
        print('  〔%s〕十章段之总判诸节：%s' % (os.path.basename(f)[:-3], '；'.join('%s:%d %s' % (os.path.relpath(f, root), i, x.lstrip('# ')[:24]) for i, x in 目)))
    for n in range(1, k + 1):
        改 = 判後改否(n, root)
        print('\n  ── 第 %d 章（%d 字）·判後改否：%s ──' % (n, 白文字数(n, root), ('改过 %d 回·待复核' % len(改)) if 改 else '未改'))
        for 席, 档, a, b, 文 in _席节(n, root):
            片 = 文 if 全 else (文[:900] + ('…（全：--全）' if len(文) > 900 else ''))
            print('   〔%s〕%s:%d—%d\n      %s' % (席, 档, a, b, 片.replace('\n', '\n      ')))
    return 0


def 引(n, l=None, root=ROOT, 全=False):
    r = 被引(n, l, root, 全)
    print('════ 书脑·被引之网：第 %d 章%s ════' % (n, (':%d' % l) if l else ''))
    print('  ── 承载 %d ──' % len(r['承载']))
    for k, x in r['承载'][:60]:
        print('    %s｜%s' % (k, x))
    if len(r['承载']) > 60:
        print('    …另 %d 处' % (len(r['承载']) - 60))
    print('  ── 诊（折叠）%d 档 %d 处 ──' % (len(r['诊']), sum(r['诊'].values())))
    for k, v in sorted(r['诊'].items(), key=lambda kv: -kv[1])[:8]:
        print('    %s ×%d' % (k, v))
    print('  未归之「:L」%d 处（章号无可归·⛔计）' % r['未归'])
    if l:
        回 = 词之回声(n, l, root)
        print('  ── 词之回声（无行号引≠无下游）%d ──' % len(回))
        for s, c, 章们 in 回:
            print('    「%s」全书 %d 见｜他章：%s' % (s, c, '、'.join(map(str, 章们))))
    else:
        print('  （词之回声须指行：引 %d:L）' % n)
    print('  ⚠ 无行号引≠无下游：正文之回声多无行号，须并看词之回声与 剧情全图 一线')
    return 0


def 引验(参, root=ROOT):
    if 参[:1] == ['--章']:
        n = int(参[1])
        r = 被引(n, None, root, False)
        print('════ 书脑·整章重写之被引：第 %d 章（承载 %d·按文对上，⛔按行号）════' % (n, len(r['承载'])))
        for k, x in r['承载']:
            print('    %s｜%s' % (k, x))
        return 0
    单 = json.load(open(参[0], encoding='utf-8'))
    ops = 单.get('ops', 单) if isinstance(单, dict) else 单
    for op in ops:
        n, l = int(op.get('章')), int(op.get('行'))
        print('\n▶ %s %d:%d' % (op.get('G', ''), n, l))
        引(n, l, root)
    print('\n⚠ 以改前之 HEAD 为准：改後行号已移者，网以改前为准')
    return 0


def 问(词们, root=ROOT):
    import 查典
    查典.印(词们, root)
    import 剧情全图
    for w in 词们:
        剧情全图.一线(w, root)
    return 0


def 自测():
    R = []
    正文档(1)
    t = 判後改否(7)
    R.append(('①第7章判後改否：改过而标待复核', bool(t) and '待复核' in 一章之诊(7, 详=False)))
    t0 = time.time()
    with _一回生() as (器, _):
        s = '\n'.join(一章之诊(n, ctx之器=器, 详=False) for n in range(1, 11))
    dt = time.time() - t0
    R.append(('②节 1 10 一回生 ≤10 秒（实 %.1f 秒）' % dt, dt <= 10 and s.count('诊料') == 10))
    末 = 末章()
    R.append(('③末章＋1 ⛔崩：印「待封版」', '待封版' in 一章之诊(末 + 1, 详=False)))
    R.append(('④之二 时刻与散列⛔作引：「08-09 01:05」「12:58 UTC」「sha1：5aed」', 行中之引('08-09 01:05') == [] and 行中之引('12:58 UTC') == [] and 行中之引('sha1：5aed') == []))
    R.append(('④五式：502：83（全）、502:20—30 含 23（区间）、第5章第3行、「:41」归目章、半角带界',
              (502, 83, 83, '全') in 行中之引('「502：83」') and any(a <= 23 <= b for c, a, b, k in 行中之引('502:20—30') if c == 502)
              and (5, 3, 3, '第') in 行中之引('第5章第3行') and (503, 41, 41, '裸') in 行中之引('（:41 灯亮）', 目章=503)
              and not any(c == 502 and a <= 23 <= b for c, a, b, k in 行中之引('502:230')) and 行中之引('1502:23') == []))
    回 = 词之回声(1, 5)
    R.append(('⑤词之回声：给一行即列他章之稀串（或空而⛔崩）', isinstance(回, list)))
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        弱(1, 10)
    R.append(('⑥弱 之表头书「两尺不可比」与「⛔为改之判」', '两尺不可比' in buf.getvalue() and '⛔为改之判' in buf.getvalue()))
    R.append(('⑦三席之节：第1章三席俱切得', len({x[0] for x in _席节(1)}) == 3))
    ok = sum(1 for _, v in R if v)
    for k, v in R:
        print('  %s %s' % ('✓' if v else '⛔', k))
    print('书脑·自测 %d/%d' % (ok, len(R)))
    return 0 if ok == len(R) else 1


def 线料(名, 词, root=ROOT, 窗=5, 至多窗=36):
    """环3 之片料（⛔全书正文）：剧情全图一线之全迹＋查典诸层之数与首处＋圣经／裁档首二处之窗（±8）＋正文所现之窗（±窗·至多 至多窗 处）。→ 文。"""
    import 剧情全图, 查典
    出 = ['# 线料：%s（词「%s」·书脑 环3 器切）' % (名, 词), '']
    出.append('## 查典诸层')
    出.append(_截印(查典.印, [词], root).strip()[:3000])
    出.append('\n## 剧情全图·一线之迹（全）')
    with _一回生(root) as (器, _):
        出.append(_截印(器.一线, 词, root).strip()[:12000])
    出.append('\n## 圣经与裁档之窗（首二处·±8 行）')
    fs = [os.path.join(root, '设定', '00_镇冢秘术_唯一总圣经.md')] + sorted(glob.glob(os.path.join(root, '设定', '裁_*.md')))
    for f in fs:
        L = open(f, encoding='utf-8').read().split('\n')
        hits = [i for i, x in enumerate(L) if 词 in x][:2]
        for i in hits:
            出.append('### %s:%d' % (os.path.relpath(f, root), i + 1))
            出.append('\n'.join(L[max(0, i - 8): i + 9])[:1800])
    出.append('\n## 正文所现之窗（±%d 行·至多 %d 处）' % (窗, 至多窗))
    正文档(1, root)
    n_窗 = 0
    for n in sorted(_正文图[root]):
        L = 正文之行(n, root)
        k = next((i for i, x in enumerate(L) if '【本章亮点】' in x), len(L))
        for i in range(k):
            if 词 in L[i] and n_窗 < 至多窗:
                出.append('### 第%d章:%d' % (n, i + 1))
                出.append('\n'.join(L[max(0, i - 窗): i + 窗 + 1]))
                n_窗 += 1
    if n_窗 == 0:
        出.append('（正文零见「%s」——落与否须凭一线之迹与其义之所现判之；无正文之档:行者书「未证」）' % 词)
    return '\n'.join(出)


def 验(root=ROOT):
    """今树之实跑之验（全测之格调之）：开篇 1—3 三章俱有三席之节；弱 1 100 出序；引 1:5 有承载之引；末章之诊⛔崩。"""
    红 = []
    for n in (1, 2, 3):
        if len({x[0] for x in _席节(n, root)}) < 3:
            红.append('第%d章三席之节不全' % n)
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        弱(1, 100, root)
    if '病册引行之数' not in buf.getvalue():
        红.append('弱 1 100 无序')
    if not 被引(1, 5, root)['承载']:
        红.append('引 1:5 无承载之引')
    try:
        一章之诊(末章(root), root, 详=False)
    except Exception as e:
        红.append('末章之诊崩：%s' % e)
    for x in 红:
        print('⛔ ' + x)
    print('书脑·验：%s' % ('红 %d' % len(红) if 红 else '绿（开篇三章、弱之序、引之网、末章之诊俱成）'))
    return 1 if 红 else 0


def main(a):
    if not a or a[0] in ('-h', '--help'):
        print(__doc__)
        return 0
    if a[0] == '--自测':
        return 自测()
    if a[0] == '--验':
        return 验()
    if a[0] == '--引验':
        return 引验(a[1:])
    if a[0] == '章':
        with _一回生() as (器, _):
            print(一章之诊(int(a[1]), ctx之器=器))
        return 0
    if a[0] == '节':
        起, 止 = int(a[1]), int(a[2])
        with _一回生() as (器, _):
            for n in range(起, 止 + 1):
                print(一章之诊(n, ctx之器=器, 详=False))
                print()
        return 0
    if a[0] == '开篇':
        return 开篇(int(a[1]) if len(a) > 1 and a[1].isdigit() else 10, 全='--全' in a)
    if a[0] == '弱':
        return 弱(int(a[1]), int(a[2])) if len(a) >= 3 else 弱()
    if a[0] == '线料':
        print(线料(a[1], a[2] if len(a) > 2 else a[1]))
        return 0
    if a[0] == '问':
        return 问(a[1:])
    if a[0] == '引':
        m = re.match(r'(\d+)(?::(\d+))?$', a[1])
        return 引(int(m.group(1)), int(m.group(2)) if m.group(2) else None, 全='--全' in a)
    print(__doc__)
    return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
