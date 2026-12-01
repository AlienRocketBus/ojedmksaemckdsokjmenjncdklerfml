#!/usr/bin/env python3
"""查典（1128 立·坑68·治「判书之有无而未查」）——零 token。

为何立：作者 1128 交「气之构想」，总编辑评之曰「安禄山与唐，与本书之时代不接」——实则作者 1107 已令、已裁
（`设定/裁_20261107_气祸账_五胡盛唐安史.md`·圣经:976），正文已载 484:105「北边有一股，倒着灌了回来」。
一 grep 即见（设定之下「安史」八十一处），总编辑未查而断。剧情全图（W907）只并正文之层，裁档八十九份、圣经之层⛔入；
正文又只载一象（⛔朝名年号），故查图亦连不上——**两层之缺：判者未查、图缺设定之层**。

本器一令查遍诸层：圣经、裁档、剧情庭、段案、事实库、余设定、全书记忆、正文——逐词逐层之数与前三处（档:行）；
末印一行「查典：…」，判档照抄（`--验` 认之）。`--索引` 重生 `设定/设定索引.md`：裁档一档一行（日｜题｜所落之章），
判「书里有没有」之前一眼。

律（坑68·器守）：凡设定之档（`设定/*构想*.md`、`设定/裁_*.md`）书「书中无／书里没有／正文 0 处／不接／前所未有」之类
有无之判者，须有「查典：」一行（本器所出）——缺即红（`--验`·全测「查典」之格）。设定索引旧只 ⚠（裁档常由写书之坐新添，⛔拦章）。

律之闸（X196·1129·治「总编辑评构想而未读《气鼎之律》」）：判档论气者（「## 附」前「气」字 ≥ 20）须指律
（律N／母律／气鼎之律）——缺即红；查词而《气鼎之律》有之，即印其所属之律（「律  气鼎之律.md:行〔律N·题〕」），判者⛔绕律。

用法：
  python3 工具/查典.py 词 [词…]     # 诸层之数与前三处；《气鼎之律》所涉之律；末行「查典：…」
  python3 工具/查典.py --索引        # 重生 设定/设定索引.md
  python3 工具/查典.py --验          # 判档缺「查典：」即红；索引旧只 ⚠
  python3 工具/查典.py --自测
"""
import os, sys, re, glob, json, tempfile, shutil
import os as _o, sys as _s
_s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__)))
try:
    import _账  # 跑账·自记（工具/跑账.py）
except Exception:
    pass

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
索引档 = os.path.join('设定', '设定索引.md')
判式 = re.compile(r'书(?:里|中)(?:没有|无)|正文\s*0\s*处|与本书之?时代不接|不接本书|前所未有之设定|无此设定')
章式 = re.compile(r'(?<![\d.])([1-5]\d{2}):\d+|第([1-5]\d{2})章')
律档 = os.path.join('设定', '气鼎之律.md')
律式 = re.compile(r'律[一二三四五六七八九十]+|母律|气鼎之律')
论气之限 = 20
_律名式 = re.compile(r'^\s*-\s*\*\*(律[一二三四五六七八九十]+[^*]*?)\*\*')


def 律之行(词, root=ROOT, 例=5):
    """《气鼎之律》中含词之行 → [(行号, 所属之律〔律N·题／母律／节名〕, 文)]——判论气之事先见其律（X196）。"""
    try:
        t = open(os.path.join(root, 律档), encoding='utf-8').read()
    except Exception:
        return []
    出, 属 = [], ''
    for i, l in enumerate(t.split('\n'), 1):
        if l.startswith('#'):
            属 = '母律' if '母律' in l else l.lstrip('#').strip()[:24]
        m = _律名式.match(l)
        if m:
            属 = m.group(1)[:24]
        p = l.find(词)
        if p >= 0 and not l.startswith('# '):
            出.append((i, 属, l[max(0, p - 30):p + len(词) + 40].strip()))
            if len(出) >= 例:
                break
    return 出


def 层(root=ROOT):
    """→ [(层名, [相对之档…])]——诸层不相重。"""
    j = lambda *p: os.path.join(root, *p)
    rel = lambda fs: sorted(os.path.relpath(f, root) for f in fs)
    圣 = [j('设定', '00_镇冢秘术_唯一总圣经.md')]
    裁 = glob.glob(j('设定', '裁_*.md'))
    庭 = glob.glob(j('设定', '剧情庭_*.md')) + glob.glob(j('设定', '剧情庭题', '*.md'))
    段 = glob.glob(j('设定', '段案', '*.md'))
    库 = [j('设定', 'canon事实库.json')]
    已 = set(圣 + 裁 + 庭)
    余 = [f for f in glob.glob(j('设定', '*.md')) if f not in 已 and os.path.basename(f) != '设定索引.md']
    记 = glob.glob(j('设定', '全书记忆', '*.md'))
    正 = glob.glob(j('正文', '*.md'))
    return [(n, rel([f for f in fs if os.path.isfile(f)])) for n, fs in
            (('圣经', 圣), ('裁档', 裁), ('剧情庭', 庭), ('段案', 段), ('事实库', 库), ('余设定', 余), ('记忆', 记), ('正文', 正))]


def 查(词, root=ROOT, 例=3):
    """→ {层名: (数, 档数, [(档, 行号, 文)…])}"""
    出 = {}
    for n, fs in 层(root):
        数 = 档数 = 0
        处 = []
        for f in fs:
            try:
                t = open(os.path.join(root, f), encoding='utf-8').read()
            except Exception:
                continue
            k = t.count(词)
            if not k:
                continue
            数 += k
            档数 += 1
            if len(处) < 例:
                for i, l in enumerate(t.split('\n'), 1):
                    p = l.find(词)
                    if p >= 0:
                        处.append((f, i, l[max(0, p - 30):p + len(词) + 40].strip()))
                        if len(处) >= 例:
                            break
        出[n] = (数, 档数, 处)
    return 出


def 一行(诸果):
    """诸词之果 → 「查典：词 圣经N·裁档N…；词…」（数为 0 之层不书）——判档照抄。"""
    段 = []
    for 词, 果 in 诸果:
        有 = ['%s%d' % (n, v[0]) for n, v in 果.items() if v[0]]
        段.append('%s %s' % (词, '·'.join(有) if 有 else '诸层俱无'))
    return '查典：' + '；'.join(段)


def 印(词们, root=ROOT):
    诸 = []
    for 词 in 词们:
        果 = 查(词, root)
        诸.append((词, 果))
        有 = [n for n, v in 果.items() if v[0]]
        print('「%s」：%s' % (词, ('书已有——' + '、'.join('%s %d 处（%d 档）' % (n, 果[n][0], 果[n][1]) for n in 有)) if 有 else '诸层俱无——方可言「书中无」'))
        for n in 有:
            for f, i, s in 果[n][2]:
                print('   %s  %s:%d  %s' % (n, f, i, s))
        for i, 属, s in 律之行(词, root):
            print('   律  %s:%d〔%s〕  %s' % (律档.replace(os.sep, '/'), i, 属, s))
    print(一行(诸))
    return 诸


def 索引文(root=ROOT):
    行 = ['# 设定索引（器生·`python3 工具/查典.py --索引`·⛔手改）', '',
          '> 何用：判「书里有没有某设定」之前一眼——裁档一档一行：日｜档｜题｜所落之章（自档中「NNN:行」「第NNN章」所取·至多十）。'
          '题不尽其义：凡有无之判，仍跑 `python3 工具/查典.py 词…`（诸层俱查）。', '',
          '| 日 | 档 | 题 | 落 |', '|---|---|---|---|']
    for f in sorted(glob.glob(os.path.join(root, '设定', '裁_*.md'))):
        b = os.path.basename(f)
        m = re.match(r'裁_(\d{8}|\d{4})', b)
        日 = m.group(1) if m else ''
        try:
            t = open(f, encoding='utf-8').read()
        except Exception:
            continue
        题 = next((l.lstrip('#').strip() for l in t.split('\n') if l.startswith('#')), b)
        题 = re.sub(r'^裁\s*[·・]\s*[\d-]+\s*[·・]\s*', '', 题).replace('|', '｜')
        if len(题) > 70:
            题 = 题[:70] + '…'
        章 = sorted({int(a or b2) for a, b2 in 章式.findall(t)})
        行.append('| %s | %s | %s | %s |' % (日, b[:-3], 题, '、'.join(str(x) for x in 章[:10]) + ('…' if len(章) > 10 else '')))
    return '\n'.join(行) + '\n'


def 判档(root=ROOT):
    """构想之档俱验；裁档只验 1128 起者（档名 裁_YYYYMMDD ≥ 20261128·律立之日；旧裁係当时之定、⛔追验）。"""
    fs = glob.glob(os.path.join(root, '设定', '*构想*.md'))
    for f in glob.glob(os.path.join(root, '设定', '裁_*.md')):
        m = re.match(r'裁_(\d{8})', os.path.basename(f))
        if m and m.group(1) >= '20261128':
            fs.append(f)
    return sorted(set(fs))


def 验(root=ROOT):
    """→ (红[], 黄[])"""
    红, 黄 = [], []
    for f in 判档(root):
        try:
            t = open(f, encoding='utf-8').read()
        except Exception:
            continue
        # 原稿之附（作者原话）⛔算判：只验「## 附」之前
        体 = t.split('\n## 附')[0]
        m = 判式.search(体)
        if m and '查典：' not in 体:
            红.append('⛔ %s 有有无之判（「%s」）而无「查典：」一行——跑 `python3 工具/查典.py 词…`，照抄其末行（坑68）'
                     % (os.path.relpath(f, root), m.group(0)))
        if 体.count('气') >= 论气之限 and not 律式.search(体):
            红.append('⛔ %s 论气（「气」%d 字）而⛔指律——先读 `设定/气鼎之律.md`，判语书其所据之律（律N／母律）（X196）'
                     % (os.path.relpath(f, root), 体.count('气')))
    p = os.path.join(root, 索引档)
    旧 = open(p, encoding='utf-8').read() if os.path.exists(p) else None
    if 旧 != 索引文(root):
        黄.append('⚠ 设定索引旧（或无）——`python3 工具/查典.py --索引` 重生（只 ⚠·⛔拦章）')
    return 红, 黄


def 自测():
    n = ok = 0
    def T(名, 真):
        nonlocal n, ok
        n += 1
        ok += bool(真)
        if not 真:
            print('  ✗', 名)
    d = tempfile.mkdtemp()
    try:
        os.makedirs(os.path.join(d, '设定', '全书记忆'))
        os.makedirs(os.path.join(d, '正文'))
        w = lambda p, s: open(os.path.join(d, p), 'w', encoding='utf-8').write(s)
        w('设定/00_镇冢秘术_唯一总圣经.md', '# 圣\n气祸账：盛唐、安史。\n')
        w('设定/裁_20261107_气祸账.md', '# 裁 · 2026-11-07 · 气祸账：安史\n挂 484:105 之後一象；第471章段庭。\n')
        w('设定/气之构想_甲.md', '# 构想\n安史与本书之时代不接。\n## 附：原稿\n书里没有。\n')
        w('正文/镇冢秘术_第四百八十四章_一根.md', '北边有一股，倒着灌了回来。\n')
        果 = 查('安史', d)
        T('①圣经、裁档俱得、正文 0', 果['圣经'][0] == 1 and 果['裁档'][0] == 1 and 果['正文'][0] == 0)
        T('②处带档:行（题行亦算）', 果['裁档'][2] and 果['裁档'][2][0][1] == 1)
        T('③一行：数为 0 之层⛔书；俱无书「诸层俱无」', 一行([('安史', 果), ('鲧', 查('鲧', d))]) == '查典：安史 圣经1·裁档1·余设定1；鲧 诸层俱无')
        红, 黄 = 验(d)
        T('④判档有判无查典 → 红（附之後⛔算）', len(红) == 1 and '气之构想_甲' in 红[0] and '不接' in 红[0])
        T('⑤索引无 → ⚠', any('设定索引' in x for x in 黄))
        w('设定/气之构想_甲.md', '# 构想\n安史与本书之时代不接。\n- 查典：安史 圣经1·裁档1\n')
        open(os.path.join(d, 索引档), 'w', encoding='utf-8').write(索引文(d))
        红, 黄 = 验(d)
        T('⑥补查典、重生索引 → 无红无黄', not 红 and not 黄)
        T('⑦索引一行：日、题去「裁 · 日 ·」、落 471、484', '| 20261107 | 裁_20261107_气祸账 | 气祸账：安史 | 471、484 |' in 索引文(d))
        w('设定/裁_0927_旧.md', '# 旧\n书里没有这样东西。\n')
        w('设定/裁_20261129_新.md', '# 新\n书中无此物。\n')
        红, _ = 验(d)
        T('⑦之二 旧裁（MMDD）⛔追验；1128 起之裁有判无查典 → 红', len(红) == 1 and '裁_20261129_新' in 红[0])
        os.remove(os.path.join(d, '设定', '裁_20261129_新.md'))
        open(os.path.join(d, 索引档), 'w', encoding='utf-8').write(索引文(d))
        T('⑧层⛔相重（裁档⛔入余设定、索引⛔入）', all(not f.endswith('设定索引.md') for _, fs in 层(d) for f in fs)
          and not any('裁_' in f for f in dict(层(d))['余设定']))
        # 〔X196〕论气之判档须指律；查词即见其律
        w('设定/气鼎之律.md', '# 气鼎之律\n## 母律\n- 气只在脉里自己走。\n## 一、脉\n- **律三·气乱则水乱**：洪、旱、风。\n')
        w('设定/气之构想_乙.md', '# 构想\n' + '天气、气数、运气、和气。\n' * 6)
        红, _ = 验(d)
        T('⑩论气（气≥20）而⛔指律 → 红；附之後⛔算', len(红) == 1 and '气之构想_乙' in 红[0] and 'X196' in 红[0])
        w('设定/气之构想_乙.md', '# 构想\n' + '天气、气数、运气、和气。\n' * 6 + '天气即律三之表症。\n')
        红, _ = 验(d)
        T('⑩之二 书「律三」→ 无红', not 红)
        w('设定/气之构想_丙.md', '# 构想\n' + '天气。\n' * 4 + '\n## 附\n' + '气数气数。\n' * 10)
        红, _ = 验(d)
        T('⑩之三 气字在附後⛔算（附前 4 字 → ⛔红）', not 红)
        T('⑪律之行：词「洪」→ 属律三；词「脉里」→ 属母律', 律之行('洪', d)[:1] == [(5, '律三·气乱则水乱', '- **律三·气乱则水乱**：洪、旱、风。')]
          and 律之行('脉里', d)[0][1] == '母律')
    finally:
        shutil.rmtree(d, ignore_errors=True)
    # 真仓：1128 之踩复演——「安史」须见於裁档
    if os.path.exists(os.path.join(ROOT, '设定', '裁_20261107_气祸账_五胡盛唐安史.md')):
        T('⑨真仓：「安史」裁档有、正文 0（1128 之踩·484 只一象）', 查('安史')['裁档'][0] > 0)
    print('查典·自测 %d/%d' % (ok, n))
    return ok == n


if __name__ == '__main__':
    a = sys.argv[1:]
    if a == ['--自测']:
        sys.exit(0 if 自测() else 1)
    if a == ['--索引']:
        open(os.path.join(ROOT, 索引档), 'w', encoding='utf-8').write(索引文())
        print('✓ 设定索引已重生（%s）' % 索引档)
        sys.exit(0)
    if a == ['--验']:
        红, 黄 = 验()
        for x in 红 + 黄:
            print(x)
        print('查典·验：红 %d、黄 %d' % (len(红), len(黄)))
        sys.exit(1 if 红 else 0)
    if a and not a[0].startswith('--'):
        印(a)
        sys.exit(0)
    print(__doc__)
    sys.exit(2)
