# -*- coding: utf-8 -*-
"""脉络.py — 从书脑自身扒出〔脉络〕：逐章之脉、一伏之脉、一人之脉、一物之脉，并核其闭环。

⛔手抄互见（手抄必烂）：本器只读 九鼎镇气/书脑.md，一个字不自己编；书脑一改，脉络随之重出。
出 九鼎镇气/脉络.md。全测钉其与书脑同步（改了书脑没重出即红）。

闭环三档（1210 作者令「该有逻辑闭环就有，不该有的就不要有；有的要做得精彩，有的只要成立就行」）：
  甲·要做得精彩：跨度≥20 章，或去向越出本卷——读者等得久，兑时必须「啊」一声。
  乙·只要成立就行：同卷之内、跨度<20 章——用上了、不穿帮即闭，⛔再特意交代。
  丙·一次即闭：注明「读者自悟／情之线／当章自兑／不兑」者——它本身出现一次就已经闭了，
     ⛔逼它交代、⛔立账（如第1章的柴火、随手一张纸：登记它反伤书）。

用法：
  python3 工具/脉络.py          出 九鼎镇气/脉络.md 并印概要
  python3 工具/脉络.py --核      只印核查报（反复核查用）
  python3 工具/脉络.py --验      自测（负测）；全测调之
"""
import os, re, sys, collections

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
书脑 = os.path.join('九鼎镇气', '书脑.md')
出档 = os.path.join('九鼎镇气', '脉络.md')
出网 = '九鼎镇气_脉络.html'
总章数 = 288
# 〔1211 验伤〕卷界之真本在书脑自己的卷题行（### 第N卷 名（第a—b章））——
# 旧值硬写作 (1,16)(17,35)… 与书脑不合，自第17章起逐章分错了卷（作者令「脉络千万不要出错」）。
# 今以 卷界之(root) 自书脑扒出为准；下列常数只作扒不出时之後备，须与书脑同。
卷界 = [(1, 30), (31, 58), (59, 94), (95, 124), (125, 136),
        (137, 162), (163, 194), (195, 224), (225, 256), (257, 288)]
卷名 = ['一·守灵', '二·死城', '三·叫魂', '四·水下', '五·坑沿',
        '六·哨钟', '七·图与罪', '八·等潮', '九·一张网', '十·除夕']
卷题式 = re.compile(r'^### 第([一二三四五六七八九十]+)卷\s+(\S+)（第(\d{1,3})[—\-](\d{1,3})章）', re.M)


def 卷界之(root=ROOT):
    """自书脑之卷题行扒出（卷界, 卷名）。扒不全、或不连成 1—总章数者，退回上列常数。"""
    try:
        t = open(os.path.join(root, 书脑), encoding='utf-8').read()
    except OSError:
        return list(卷界), list(卷名)
    界, 名 = [], []
    for m in 卷题式.finditer(t):
        a, b = int(m.group(3)), int(m.group(4))
        界.append((a, b)); 名.append('%s·%s' % (m.group(1), m.group(2)))
    if len(界) != 10 or 界[0][0] != 1 or 界[-1][1] != 总章数:
        return list(卷界), list(卷名)
    for i in range(1, 10):
        if 界[i][0] != 界[i - 1][1] + 1:
            return list(卷界), list(卷名)
    return 界, 名
丙之记 = re.compile(r'读者自悟|读者自接|情之线|当章自兑|卷内不兑|不兑|病之钟|附页')
非章 = re.compile(r'^\d{1,3}(?=\s*[字行年页人处股息回道尺寸米分厘件月日岁级层次句])')


def 卷(n, 界=None):
    for k, (a, b) in enumerate(界 or 卷界):
        if a <= n <= b:
            return k + 1
    return 0


def 读(root=ROOT):
    return open(os.path.join(root, 书脑), encoding='utf-8').read().split('\n')


def 栏(体, 名):
    """取章案中「- **名**：…」之块（含其下续行）。"""
    pat = re.compile(r'^\s*-\s*\*\*' + 名 + r'\*\*[：:]?\s*(.*)$')
    for t, l in enumerate(体):
        m = pat.match(l)
        if m:
            出 = [m.group(1)]
            for l2 in 体[t + 1:]:
                if re.match(r'^\s*-\s*\*\*', l2) or l2.startswith('#'):
                    break
                出.append(l2)
            return '\n'.join(出).strip()
    return ''


def 去向之章(片):
    """箭头之後的章号。先整块去掉「〔标〕及其後紧跟的数字串」，免得节标里的数字混作章号。"""
    片 = re.sub(r'〔[^〕]*〕[0-9０-９、，]*', ' ', 片)
    if '→' not in 片:
        return []
    片 = 片.split('→', 1)[1]
    出 = set()
    for m in re.finditer(r'(\d{1,3})\s*[—–\-~]\s*(\d{1,3})', 片):   # N—M 之域展开
        a, b = int(m.group(1)), int(m.group(2))
        if 1 <= a <= 总章数 and a < b <= 总章数 and b - a <= 20:
            出 |= set(range(a, b + 1))
    for m in re.finditer(r'\d{1,3}', 片):
        if 非章.match(片[m.start():]):
            continue
        v = int(m.group())
        if 1 <= v <= 总章数:
            出.add(v)
    return sorted(出)


def 章案(root=ROOT):
    """→ {章号: {名,日,在场,埋文,兑文,钩,揭,行}}"""
    L = 读(root)
    头 = [(i, m) for i, m in ((i, re.match(r'^#### 第(\d+)章\s*(.*?)\s*〔章·(\d{3})〕', l))
                              for i, l in enumerate(L)) if m]
    出 = {}
    for k, (i, m) in enumerate(头):
        j = 头[k + 1][0] if k + 1 < len(头) else len(L)
        体 = L[i:j]
        出[int(m.group(3))] = {
            '名': m.group(2), '日': 栏(体, '日期'),
            '在场': 栏(体, '在场') or 栏(体, '在场之人'),
            '埋文': 栏(体, '埋'), '兑文': 栏(体, '兑'),
            '钩': 栏(体, '钩') or 栏(体, '章末之钩') or 栏(体, '单元末之钩'),
            '揭': 栏(体, '揭示'), '行': i + 1,
            # 1210 作者令所要之四栏（今皆未立，核查报数之）
            '物': 栏(体, '物'), '能': 栏(体, '能'),
            '长': 栏(体, '长') or 栏(体, '弧'), '章外之脉': 栏(体, '章外之脉')}
    return 出


def 伏之脉(案, 界=None):
    """→ [{标,句,埋,去,跨,档,章}]：逐条之埋，自章案之「埋」栏扒，⛔自手抄之总账扒。"""
    出 = []
    for n in sorted(案):
        文 = 案[n]['埋文']
        # 条首之认：行首、「- 」、「；」「。」「｜」之後方算一条之头。
        # 〔1210〕⛔认条中互引之标（如「…读者独知；码仍记〔伏·057·01〕）」里那一个）为新条——否则一标两埋之误红。
        位 = []
        for mm in re.finditer(r'〔(伏·\d{3}·\d{2})〕', 文):
            前 = 文[:mm.start()].rstrip(' 　')
            if 前 == '' or 前[-1] in '\n-；;。｜':
                位.append((mm.start(), mm.group(1)))
        for p, (st, 标) in enumerate(位):
            片 = 文[st:(位[p + 1][0] if p + 1 < len(位) else len(文))].replace('\n', ' ').strip(' -；;')
            去 = [c for c in 去向之章(片) if c > n]
            回 = [c for c in 去向之章(片) if c < n]
            句 = re.sub(r'^〔[^〕]*〕', '', 片).strip()
            跨 = (max(去) - n) if 去 else 0
            if not 去:
                档 = '丙' if 丙之记.search(片) else '？'
            elif 跨 >= 20 or 卷(max(去), 界) != 卷(n, 界):
                档 = '甲'
            else:
                档 = '乙'
            出.append({'标': 标, '句': 句, '埋': n, '去': 去, '回': 回, '跨': 跨, '档': 档})
    return 出


def 总账(root=ROOT):
    """手抄之〔联·伏笔埋兑总账〕——只作对照，⛔作脉络之本。"""
    L = 读(root)
    a = next((i for i, l in enumerate(L) if l.startswith('### 伏笔埋兑总账')), None)
    b = next((i for i, l in enumerate(L) if l.startswith('### 卷内兑之账')), len(L))
    出 = []
    if a is None:
        return 出
    for l in L[a:b]:
        if not l.startswith('|'):
            continue
        c = [x.strip() for x in l.strip('|').split('|')]
        if len(c) < 5 or set(c[0]) <= set('-:') or c[0] == '标':
            continue
        出.append(c)
    return 出


def 人之脉(案):
    """→ {人: [章…]}：自各章「在场」栏。⛔猜：只认顿号、逗号、分号所分之名。"""
    出 = collections.defaultdict(list)
    for n in sorted(案):
        s = 案[n]['在场']
        if not s:
            continue
        s = re.sub(r'（[^）]*）', '', s).replace('**', '')
        for 名 in re.split(r'[、，,；;。\s]+', s):
            名 = 名.strip('｜|　 ')
            if 名 and 2 <= len(名) <= 6 and not re.search(r'[0-9A-Za-z〔〕]', 名):
                出[名].append(n)
    return 出


def 物之脉(root=ROOT):
    """→ [(物, 落章之文)]：自〔物·总表〕之表。"""
    L = 读(root)
    a = next((i for i, l in enumerate(L) if l.startswith('### 物之册·总表')), None)
    出 = []
    if a is None:
        return 出
    for l in L[a:a + 400]:
        if l.startswith('###') and '总表' not in l:
            break
        if not l.startswith('|'):
            continue
        c = [x.strip() for x in l.strip('|').split('|')]
        if len(c) < 3 or set(c[0]) <= set('-:') or c[0] in ('物', '一样'):
            continue
        章 = [x for x in c if re.search(r'\d', x)]
        出.append((c[0].replace('**', ''), 章[0] if 章 else ''))
    return 出


def 区间(ns):
    """[1,2,3,7,8] → 「1—3、7—8」"""
    if not ns:
        return ''
    ns = sorted(set(ns)); 段 = [[ns[0], ns[0]]]
    for v in ns[1:]:
        if v == 段[-1][1] + 1:
            段[-1][1] = v
        else:
            段.append([v, v])
    return '、'.join(str(a) if a == b else '%d—%d' % (a, b) for a, b in 段)


def 核(root=ROOT):
    """→ (红[拦推之病], 报[须治而不拦者])"""
    _界, _名 = 卷界之(root)
    案 = 章案(root); 脉 = 伏之脉(案, _界); 账 = 总账(root)
    # 〔1211〕常数与书脑之卷题行不同即报：旧常数曾硬写错而无人知，害得越卷之判全偏
    if _界 != 卷界:
        报.append('本器所存之卷界常数与书脑之卷题行不同（已照书脑为准跑）：常数 %s｜书脑 %s——请改常数'
                  % (卷界, _界))
    红, 报 = [], []
    if len(案) != 总章数 or sorted(案) != list(range(1, 总章数 + 1)):
        红.append('章案不全或章号不连：%d 个' % len(案))
    越 = [x for x in 脉 if any(c > 总章数 or c < 1 for c in x['去'])]
    if 越:
        红.append('去向之章越界：%s' % '、'.join('%s→%s' % (x['标'], x['去']) for x in 越[:6]))
    重 = [t for t, v in collections.Counter(x['标'] for x in 脉).items() if v > 1]
    if 重:
        红.append('同一伏标埋在两处：%s' % '、'.join(sorted(重)[:8]))
    漏 = [x for x in 脉 if x['档'] == '？']
    if 漏:
        报.append('伏无去向、又未注其为「一次即闭」（丙）：%d 条——%s'
                  % (len(漏), '、'.join('%s(埋%d)' % (x['标'], x['埋']) for x in 漏[:8])))
    缺在场 = [n for n in sorted(案) if not 案[n]['在场']]
    if 缺在场:
        报.append('章案缺「在场」一栏：%d 章——%s' % (len(缺在场), 区间(缺在场)))
    缺埋 = [n for n in sorted(案) if not 案[n]['埋文']]
    if 缺埋:
        报.append('章案缺「埋」一栏：%d 章——%s' % (len(缺埋), 区间(缺埋)))
    标们 = {x['标'] for x in 脉}
    账标 = {r[0].strip('〔〕') for r in 账}
    只在账 = sorted(账标 - 标们)
    if 只在账:
        报.append('手抄总账有而章案之「埋」无此标：%d 条——%s（账与章案相抵，以章案为准）'
                  % (len(只在账), '、'.join(只在账[:8])))
    只在案 = 标们 - 账标
    if 只在案 and 账标:
        报.append('章案所埋而手抄总账未收：%d 条（总账只收 %d／章案共 %d，故总账之「未兑」之数不足为凭；'
                  '脉络以章案为本）' % (len(只在案), len(账标), len(标们)))
    for 名, 义 in (('物', '本章用到之物与其去向'), ('能', '本章用到之能耐'),
                   ('长', '本章谁长了一级、认知增了什么'), ('章外之脉', '牵动哪一条设定、奇人奇物奇景、哪一个对头')):
        缺 = [n for n in sorted(案) if not 案[n].get(名)]
        if 缺:
            报.append('章案尚无「%s」一栏（%s）：%d／%d 章——1210 作者所要而书脑现无，须逐章补（令49 亲补）'
                      % (名, 义, len(缺), 总章数))
    回 = [x for x in 脉 if x['回']]
    if 回:
        报.append('去向之章早于埋章（多为「读者自接」之回指，逐条须人眼核）：%d 条——%s'
                  % (len(回), '、'.join('%s 埋%d→%s' % (x['标'], x['埋'], x['回']) for x in 回[:6])))
    return 红, 报


def 出页(root=ROOT):
    案 = 章案(root); 脉 = 伏之脉(案, 卷界之(root)[0]); 人 = 人之脉(案); 物 = 物之脉(root)
    红, 报 = 核(root)
    承 = collections.defaultdict(list)      # 第N章兑的伏来自哪几章
    for x in 脉:
        for c in x['去']:
            承[c].append((x['埋'], x['标']))
    档数 = collections.Counter(x['档'] for x in 脉)
    O = []
    O.append('# 脉络·逐章与诸脉（机器自书脑生成，⛔手改）\n')
    O.append('> 本档由 `工具/脉络.py` 自 `九鼎镇气/书脑.md` 扒出，书脑一改即须重出（`python3 工具/脉络.py`）；'
             '全测钉其同步。**⛔手改本档**——改书脑，不改这里。\n')
    O.append('## 一、总 〔脉·总〕\n')
    O.append('| 项 | 数 |\n|---|---|')
    O.append('| 章案 | %d／%d |' % (len(案), 总章数))
    O.append('| 逐条之埋（自各章「埋」栏） | %d |' % len(脉))
    O.append('| 其中 甲·要做得精彩（跨度≥20 章或越卷） | %d |' % 档数['甲'])
    O.append('| 其中 乙·只要成立就行（同卷、跨度<20） | %d |' % 档数['乙'])
    O.append('| 其中 丙·一次即闭（⛔逼它交代） | %d |' % 档数['丙'])
    O.append('| 其中 档未定（无去向又无「一次即闭」之注） | %d |' % 档数['？'])
    O.append('| 手抄总账所收 | %d |' % len({r[0].strip('〔〕') for r in 总账(root)}))
    O.append('| 缺「在场」之章 | %d |' % sum(1 for n in 案 if not 案[n]['在场']))
    O.append('')
    O.append('**闭环三档之义**（1210 作者令）：甲者兑时要读者「啊」一声；乙者用上了、不穿帮即闭，⛔再特意交代；'
             '丙者本身出现一次就已经闭了（随手一张纸、第1章的柴火），**⛔逼它交代、⛔立账**。\n')

    O.append('## 二、核查报 〔脉·核〕\n')
    O.append('（「反复核查」之处：每回改书脑，重出本档、先读此节。）\n')
    if 红:
        O.append('**红（拦推）**：\n')
        O += ['- ❌ ' + x for x in 红]
        O.append('')
    else:
        O.append('**红（拦推）**：无。\n')
    O.append('**须治而不拦者**：\n')
    O += ['- ⚠ ' + x for x in 报] if 报 else ['- 无']
    O.append('')

    O.append('## 三、逐章之脉 〔脉·逐章〕\n')
    O.append('（承前＝本章兑的伏埋在哪几章；启后＝本章埋的伏兑在哪几章。点一章即见其前後。）\n')
    _界, _名 = 卷界之(root)
    for q, (a, b) in enumerate(_界, 1):
        O.append('### 卷%s（第%d—%d章） 〔脉·逐章·卷%d〕\n' % (_名[q - 1], a, b, q))
        O.append('| 章 | 名 | 日期·余股 | 在场 | 埋 | 启后 | 承前 | 钩 |')
        O.append('|---|---|---|---|---|---|---|---|')
        for n in range(a, b + 1):
            v = 案.get(n)
            if not v:
                continue
            本 = [x for x in 脉 if x['埋'] == n]
            启 = 区间([c for x in 本 for c in x['去']])
            承前 = 区间([m for m, t in 承.get(n, [])])
            O.append('| 〔章·%03d〕 | %s | %s | %s | %d 条 | %s | %s | %s |' % (
                n, v['名'], v['日'].replace('|', '｜')[:40] or '—',
                (v['在场'].replace('|', '｜')[:46] or '**缺**'), len(本),
                启 or '—', 承前 or '—', v['钩'].replace('|', '｜')[:52] or '—'))
        O.append('')

    O.append('## 四、一伏之脉 〔脉·伏〕\n')
    O.append('| 标 | 一句 | 埋 | 去向之章 | 跨 | 档 |')
    O.append('|---|---|---|---|---|---|')
    for x in 脉:
        O.append('| 〔%s〕 | %s | %d | %s | %s | %s |' % (
            x['标'], x['句'].replace('|', '｜')[:72], x['埋'],
            区间(x['去']) or '—', x['跨'] or '—', x['档']))
    O.append('')

    O.append('## 五、一人之脉 〔脉·人〕\n')
    O.append('（只认各章「在场」栏之名；缺「在场」之章不计，故此表是**下限**，非全貌。）\n')
    O.append('| 人 | 在场章数 | 首现 | 末现 | 在场之章 |')
    O.append('|---|---|---|---|---|')
    for 名, ns in sorted(人.items(), key=lambda kv: -len(kv[1])):
        if len(ns) < 2:
            continue
        O.append('| %s | %d | %d | %d | %s |' % (名, len(ns), min(ns), max(ns), 区间(ns)))
    O.append('')

    O.append('## 六、一物之脉 〔脉·物〕\n')
    O.append('（自〔物·总表〕之落章栏；逐样之卡见〔物·器用册〕与〔物·玄之器〕九门。）\n')
    O.append('| 物 | 落章 |\n|---|---|')
    for 名, 章 in 物:
        O.append('| %s | %s |' % (名.replace('|', '｜')[:40], 章.replace('|', '｜')[:60] or '—'))
    O.append('')
    return '\n'.join(O) + '\n'


def 出网页(root=ROOT, 文=None):
    """借 总站.py 之 页()／md()／链() 出 九鼎镇气_脉络.html（⛔另写一套样式：一器一式）。
    诸标（〔章·NNN〕〔律·…〕〔伏·…〕）一律链到书脑那一页之锚——「点进去就见其节」。"""
    import importlib.util
    sp = importlib.util.spec_from_file_location('_zz', os.path.join(root, '工具', '总站.py'))
    Z = importlib.util.module_from_spec(sp); sp.loader.exec_module(Z)
    文 = 文 if 文 is not None else 出页(root)
    书 = open(os.path.join(root, 书脑), encoding='utf-8').read()
    全标 = set(Z.标式.findall(书)) | set(re.findall(r'〔((?:伏|兑)·\d{3}·\d{2})〕', 书))
    全标 |= set(re.findall(r'〔(脉·[^〕]*)〕', 文))
    L = Z.链(全标, {})          # 归空＝诸标俱落书脑那一页（其页有全文之锚）
    L.当 = '脉络'
    行 = 文.split('\n')
    toc = ''.join('<a class="%s" href="#%s">%s</a>' % ('s' if l.startswith('### ') else '',
                  Z.锚(m.group(1)), Z.e(l.strip('# ').split(' 〔')[0]))
                  for l in 行 for m in [re.search(r'〔(脉·[^〕]*)〕', l)] if m and l.startswith('#'))
    体 = ('<header class="band"><div class="in"><div class="seal">脉络 · 逐章与诸脉</div>'
          '<h1>《九鼎镇气》脉络</h1><p class="lede">机器自书脑扒出：逐章之脉、一伏之脉、一人之脉、一物之脉，并核其闭环。'
          '⛔手改——改书脑，跑 <code>python3 工具/脉络.py</code>。</p><!--导--></div></header>'
          '<main class="band"><div class="in main"><nav class="toc">%s</nav><div class="read wide">%s</div></div></main>') % (
        toc, Z.md(行, L))
    return Z.页('九鼎镇气脉络', '脉络', 体, '《九鼎镇气》脉络：逐章、伏、人、物与闭环之核')


def 同步(root=ROOT):
    """→ (同否, 说)：脉络.md 与此刻之书脑是否同步。"""
    p = os.path.join(root, 出档)
    if not os.path.exists(p):
        return False, '无 %s（跑 python3 工具/脉络.py）' % 出档
    旧 = open(p, encoding='utf-8').read()
    新 = 出页(root)
    if 旧 != 新:
        return False, '%s 与书脑不同步（书脑改过而未重出：跑 python3 工具/脉络.py）' % 出档
    h = os.path.join(root, 出网)
    if not os.path.exists(h):
        return False, '无 %s（跑 python3 工具/脉络.py）' % 出网
    if open(h, encoding='utf-8').read() != 出网页(root, 新):
        return False, '%s 未随书脑重生（跑 python3 工具/脉络.py）' % 出网
    return True, '同步'


def 验(root=ROOT):
    """负测：造一棵假树，看诸红真会红、丙类（一次即闭）⛔误红。"""
    import tempfile, shutil
    共 = ok = 0
    t = tempfile.mkdtemp()
    坏 = []
    try:
        os.makedirs(os.path.join(t, '九鼎镇气'))

        def 写(文):
            open(os.path.join(t, 书脑), 'w', encoding='utf-8').write(文)

        def 章(n):
            尾 = '→%d' % (n + 1) if n < 总章数 else '（当章自兑）'
            return ('#### 第%d章 名%d 〔章·%03d〕\n- **日期**：d\n- **在场**：苏衍、老头\n'
                    '- **物**：马灯→%d\n- **能**：望气·见\n- **长**：苏衍知其一\n- **章外之脉**：雍鼎\n'
                    '- **埋**：〔伏·%03d·01〕一句%s\n- **兑**：无\n- **钩**：k\n\n'
                    % (n, n, n, min(n + 1, 总章数), n, 尾))
        基 = ''.join(章(n) for n in range(1, 总章数 + 1))

        def 试(名, 文, 判):
            nonlocal 共, ok
            写(文); 红, 报 = 核(t); 共 += 1
            if 判(红, 报): ok += 1
            else: 坏.append('%s（红=%s｜报=%s）' % (名, 红[:2], 报[:2]))

        试('正料⛔红⛔报', 基, lambda 红, 报: 红 == [] and 报 == [])
        试('章号断即红', 基.replace('〔章·288〕', '〔章·888〕'),
           lambda 红, 报: any('章号不连' in x for x in 红))
        试('一标两埋即红', 基.replace('〔伏·002·01〕', '〔伏·001·01〕'),
           lambda 红, 报: any('同一伏标埋在两处' in x for x in 红))
        试('四位之数⛔认作章号（⛔误红）', 基.replace('一句→4\n', '一句→999\n'),
           lambda 红, 报: 红 == [])
        试('丙类（情之线）⛔报', 基.replace('〔伏·003·01〕一句→4', '〔伏·003·01〕一句（情之线）'),
           lambda 红, 报: 红 == [] and not any('伏无去向' in x for x in 报))
        试('无去向又无丙之注即报', 基.replace('〔伏·004·01〕一句→5', '〔伏·004·01〕一句'),
           lambda 红, 报: 红 == [] and any('伏无去向' in x for x in 报))
        试('缺在场即报', 基.replace('#### 第5章 名5 〔章·005〕\n- **日期**：d\n- **在场**：苏衍、老头\n',
                                  '#### 第5章 名5 〔章·005〕\n- **日期**：d\n'),
           lambda 红, 报: any('缺「在场」' in x for x in 报))
        试('缺「能」一栏即报', 基.replace('- **能**：望气·见\n', '', 1),
           lambda 红, 报: any('尚无「能」一栏' in x for x in 报))
        试('域 N—M 展开（10—12 认作三章）',
           基.replace('〔伏·006·01〕一句→7', '〔伏·006·01〕一句→10—12'),
           lambda 红, 报: 10 in [c for x in 伏之脉(章案(t)) if x['标'] == '伏·006·01' for c in x['去']]
                          and 11 in [c for x in 伏之脉(章案(t)) if x['标'] == '伏·006·01' for c in x['去']])
    finally:
        shutil.rmtree(t)
    return 共, ok, 坏


def main():
    if '--验' in sys.argv:
        共, ok, 坏 = 验()
        print(('✓' if ok == 共 else '✗') + ' 脉络负测：%d/%d' % (ok, 共))
        for x in 坏: print('  ✗ ' + x)
        sys.exit(0 if ok == 共 else 1)
    红, 报 = 核()
    if '--核' in sys.argv:
        print('脉络·核查报')
        for x in 红: print('  ❌ ' + x)
        for x in 报: print('  ⚠ ' + x)
        if not 红 and not 报: print('  俱清')
        sys.exit(1 if 红 else 0)
    文 = 出页()
    open(os.path.join(ROOT, 出档), 'w', encoding='utf-8').write(文)
    open(os.path.join(ROOT, 出网), 'w', encoding='utf-8').write(出网页(ROOT, 文))
    案 = 章案(); 脉 = 伏之脉(案, 卷界之()[0]); d = collections.Counter(x['档'] for x in 脉)
    print('✓ %s、%s（章 %d／%d、逐条之埋 %d：甲 %d、乙 %d、丙 %d、待定 %d）'
          % (出档, 出网, len(案), 总章数, len(脉), d['甲'], d['乙'], d['丙'], d['？']))
    for x in 红: print('  ❌ ' + x)
    for x in 报: print('  ⚠ ' + x)
    sys.exit(1 if 红 else 0)


if __name__ == '__main__':
    main()
