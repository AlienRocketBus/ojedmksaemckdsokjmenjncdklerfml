# -*- coding: utf-8 -*-
"""往来（作者与我之间来回的每一份文件·原样存、按时间记·零 token；1210 作者令）。

作者原话：「我扔给你的稿……这个word文档所有的东西都不能扔，都要保存到我们的GitHub上面……一点都不能扔……
每一个底稿，每一个我们的修改记录，所有的东西都要原模原样地保存在GitHub上面，都要有一个记录……类似于像那种时间线……
第一个这个word文档是哪个？第二个word文档是哪个？我们要最终版的那个word文档」

规矩（全测「正版与改稿录」之格连验，读者可见之闸，红即推不上去）：
  一、原样：作者发来的、我发给作者的，每一份都逐字节原样存进 `往来/原件/`，档名＝三位序号_收或发_原名；⛔删、⛔改。
  二、时间线：`往来/往来录.json`（器读）与 `往来/README.md`（人读）逐件记：第几件、时间、谁给谁、原名、原处、指纹、说明；
      Word 另起一表编号（第1个、第2个……）；每章最终版 Word 在 `封版/`（工具/改稿.py 随正版自动重出）。
  三、自动：发文件给作者（SendUserFile）之前，钩子自动存一份（--钩发）；作者每回发话，钩子自动扫上传与贴图（--钩收）；
      每回合末再扫一遍（--扫）。钩子⛔拦任何事：出错只吞、照常放行。
  四、仓里凡 .docx（`封版/`、`往来/` 之外）都须已入往来录——做了 Word 没登记，即红。
  五、本机能见到的作者上传与贴图都须已入往来——漏一件，即红（--扫 补）。

用：
  python3 工具/往来.py --发 档… [--说 "说明"] [--时 2026-12-10T01:52:14Z]   # 登记发给作者的文件
  python3 工具/往来.py --收 档 [--名 存名] [--说 "说明"] [--时 …]            # 登记作者发来的文件
  python3 工具/往来.py --扫          # 扫本机之作者上传与贴图，未入者入之
  python3 工具/往来.py --验          # 0 绿｜1 红
  python3 工具/往来.py --出          # 由往来录重生 README
  python3 工具/往来.py --自测
"""
import datetime, glob, hashlib, json, os, re, shutil, subprocess, sys, tempfile, urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
上传之处 = ['/root/.claude/uploads/*/*', '/tmp/claude-0/*/*/images/*']   # 作者之上传、贴图（本机）
向名 = {'收': '你 → 我', '发': '我 → 你'}


def _路(根):
    w = os.path.join(根, '往来')
    return w, os.path.join(w, '原件'), os.path.join(w, '往来录.json'), os.path.join(w, 'README.md')


def 指纹(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


def 读(根=ROOT):
    pj = _路(根)[2]
    if not os.path.exists(pj):
        return {'说明': '', '件': []}
    return json.load(open(pj, encoding='utf-8'))


def _现时():
    return datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')


def _显时(t):
    return t[5:10].replace('-', '') + ' ' + t[11:16]


def _净名(s):
    return re.sub(r'[\\/:*?"<>|\n\r\t]', '_', s).strip() or '无名'


def 登记(向, 源, 根=ROOT, 说='', 时=None, 名=None, 原处=None, 据='原件（登记时即刻复制）', 附言='', 章版='', 写=True):
    """把一份文件原样存进 往来/原件/ 并记一笔。→ 条"""
    assert 向 in ('收', '发')
    w, 原件, pj, pm = _路(根)
    os.makedirs(原件, exist_ok=True)
    d = 读(根)
    序 = len(d['件']) + 1
    原名 = 名 or os.path.basename(源)
    档 = '原件/%03d_%s_%s' % (序, 向, _净名(原名))
    shutil.copyfile(源, os.path.join(w, 档))
    条 = {'序': 序, '时': 时 or _现时(), '向': 向, '原名': 原名, '档': 档,
         '原处': 原处 if 原处 is not None else (os.path.relpath(os.path.abspath(源), 根) if os.path.abspath(源).startswith(os.path.abspath(根) + os.sep) else 源),
         '指': 指纹(源), '字节': os.path.getsize(源), '说': 说.strip(), '据': 据}
    if 附言:
        条['附言'] = 附言
    if 章版:
        条['章版'] = 章版
    d['件'].append(条)
    if 写:
        写录(d, 根)
    return 条


def 写录(d, 根=ROOT):
    w, 原件, pj, pm = _路(根)
    d['说明'] = ('作者与我之间来回的每一份文件（1210 作者令「所有的东西都要原模原样地保存在GitHub上面……要有一个时间线」）。'
               '原件在 往来/原件/，逐字节原样；本档由 工具/往来.py 写，⛔手改。时为 UTC。')
    json.dump(d, open(pj, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    open(pj, 'a', encoding='utf-8').write('\n')
    open(pm, 'w', encoding='utf-8').write(生页(d, 根))


def _链(档):
    return urllib.parse.quote(档)


def _改稿末版(根):
    p = os.path.join(根, '九鼎镇气', '正文', '改稿录.json')
    if not os.path.exists(p):
        return {}
    d = json.load(open(p, encoding='utf-8'))
    return {int(k): (vs[-1], vs[-1].get('正版档', '')) for k, vs in d.get('章', {}).items() if vs}


def 生页(d, 根=ROOT):
    件 = d['件']
    L = ['# 往来（你和我之间的每一份文件·时间线）', '',
         '> 你发给我的、我发给你的，每一份都**原样**存过，一份不扔；1222 以前的照作者令移出了仓，原件在 GitHub 的提交里（写在每一行后头），以后的还存在 `往来/原件/`。下面按时间排。',
         '> 时间是世界时（UTC），跟仓里各档的日子（1209、1210……）用的是同一个钟。',
         '> 本页由 `工具/往来.py` 自动生成；全测逐件核对：少一件、改一个字节、做了 Word 没登记，都推不上去。',
         '> 以后我每给你发一份文件、你每给我传一份文件，都自动存进来、排进这张时间线。', '']
    末 = _改稿末版(根)
    if 末:
        L += ['## 每章最终版（要看最终版，就看这里）', '',
              '| 章 | 最终版 Word | 正稿 | 第几版 | 改于 | 指纹 |', '|---|---|---|---|---|---|']
        for n in sorted(末):
            v, f = 末[n]
            if not f:
                continue
            wd = f[:-3] + '.docx'
            L.append('| 第%d章 | [封版/%s](../封版/%s) | [正文/%s](../九鼎镇气/正文/%s) | 第%d版 | %s | `%s` |' % (n, wd, _链(wd), f, _链(f), v['版'], v['日'], v['指'][:12]))
        L += ['', '> 最终版 Word 跟正版逐字相同，改一次稿自动重出；逐版记录在 `九鼎镇气/正文/改稿录.md`。', '']
    W = [x for x in 件 if x['原名'].lower().endswith(('.docx', '.doc'))]
    if W:
        L += ['## Word 一览（第1个、第2个……按时间）', '',
              '| 第几个 Word | 时间（UTC） | 谁给谁 | 文件 | 说明 |', '|---|---|---|---|---|']
        for i, x in enumerate(W, 1):
            L.append('| 第%d个 | %s | %s | [%s](%s) | %s |' % (i, _显时(x['时']), 向名[x['向']], x['原名'], _链(x['档']), x['说'].replace('|', '｜').replace('\n', ' ')))
        L.append('')
    L += ['## 全部往来（时间线）', '',
          '| 序 | 时间（UTC） | 谁给谁 | 文件 | 说明 | 指纹 |', '|---|---|---|---|---|---|']
    for x in 件:
        说 = x['说']
        if x.get('章版'):
            说 += '（%s）' % x['章版']
        if x.get('移出'):
            说 += '（原件已移出仓，在提交 %s）' % x['移出']
        if x.get('附言'):
            a = re.sub(r'\s+', ' ', x['附言'])
            说 += '　你的附言：「%s」' % (a[:80] + ('……' if len(a) > 80 else ''))
        L.append('| %d | %s | %s | [%s](%s) | %s | `%s` |' % (x['序'], _显时(x['时']), 向名[x['向']], x['原名'], _链(x['档']), 说.replace('|', '｜').replace('\n', ' '), x['指'][:12]))
    L += ['', '> 「据」一栏（在 `往来录.json` 里）写明每一份是怎么来的：原件即刻复制，或按发出的时刻从 GitHub 的提交里取回（发出前后都没改过）。', '']
    return '\n'.join(L)


def 验(根=ROOT, 扫本机=True):
    """→ [红之条]"""
    红 = []
    w, 原件, pj, pm = _路(根)
    if not os.path.exists(pj):
        return ['无 往来/往来录.json']
    d = 读(根)
    前时 = ''
    有 = set()
    for i, x in enumerate(d['件'], 1):
        if x['序'] != i:
            红.append('往来录：序不连（第%d条记作 %d）' % (i, x['序']))
        if x['时'] < 前时:
            红.append('往来录：第%d件之时早於前一件' % i)
        前时 = x['时']
        p = os.path.join(w, x['档'])
        有.add(os.path.normpath(p))
        if x.get('移出'):          # 〔1222·作者令：老东西全部移出仓〕原件在 GitHub 的提交 x['移出'] 里（git show <提交>:往来/<档>）
            continue
        if not os.path.exists(p):
            红.append('往来：第%d件不在了：%s（⛔删）' % (i, x['档']))
        elif 指纹(p) != x['指'] or os.path.getsize(p) != x['字节']:
            红.append('往来：第%d件被改过：%s（⛔改）' % (i, x['档']))
    if os.path.isdir(原件):
        for f in sorted(os.listdir(原件)):
            if os.path.normpath(os.path.join(原件, f)) not in 有:
                红.append('往来/原件/ 里有一份没登记：%s' % f)
    if not os.path.exists(pm) or open(pm, encoding='utf-8').read() != 生页(d, 根):
        红.append('往来/README.md 与往来录不合（python3 工具/往来.py --出）')
    发过 = {x['指'] for x in d['件']}
    for dp, dns, fns in os.walk(根):
        dns[:] = [n for n in dns if not n.startswith('.') and not (dp == 根 and n in ('往来', '封版', 'node_modules'))]
        for f in fns:
            if f.lower().endswith('.docx') and not f.startswith('~$'):
                p = os.path.join(dp, f)
                if 指纹(p) not in 发过:
                    红.append('仓里有一份 Word 没入往来：%s（发给作者前登记：python3 工具/往来.py --发 该档）' % os.path.relpath(p, 根))
    if 扫本机:
        收过 = {x['指'] for x in d['件'] if x['向'] == '收'}
        for p in 本机上传():
            if 指纹(p) not in 收过:
                红.append('作者发来的一份还没入往来：%s（python3 工具/往来.py --扫）' % p)
    return 红


def 本机上传(之处=None):
    out = []
    for g in (之处 or 上传之处):
        for p in sorted(glob.glob(g)):
            if os.path.isfile(p) and not os.path.basename(p).startswith('.'):
                out.append(p)
    return out


def _附言名(p):
    """上传之档名：平台去了汉字（如 afe6d384-_002__________1209.docx）→ 去掉前缀之编号"""
    b = os.path.basename(p)
    return re.sub(r'^[0-9a-f]{8}-', '', b)


def 扫(根=ROOT, 附言='', 之处=None):
    """本机之作者上传与贴图，未入往来者入之（按文件之时）。→ [条]"""
    d = 读(根)
    收过 = {x['指'] for x in d['件'] if x['向'] == '收'}
    新 = []
    for p in sorted(本机上传(之处), key=os.path.getmtime):
        h = 指纹(p)
        if h in 收过:
            continue
        t = datetime.datetime.fromtimestamp(os.path.getmtime(p), datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
        时 = max(t, d['件'][-1]['时']) if d['件'] else t
        类 = '贴图' if '/images/' in p else '上传之档'
        新.append(登记('收', p, 根, 说='作者发来的%s' % 类, 时=时, 名=_附言名(p), 原处=p, 据='原件（钩子自本机%s即刻复制）' % 类, 附言=附言))
        d = 读(根); 收过.add(h)
    return 新


def _钩入():
    try:
        return json.loads(sys.stdin.read() or '{}')
    except Exception:
        return {}


def 钩发(j):
    ti = j.get('tool_input') or {}
    cwd = j.get('cwd') or ROOT
    说 = ti.get('caption') or ''
    n = 0
    for f in ti.get('files') or []:
        p = f if os.path.isabs(f) else os.path.join(cwd, f)
        if os.path.isfile(p):
            登记('发', p, ROOT, 说=说); n += 1
    return n


def 自测():
    R = []
    t = tempfile.mkdtemp()
    try:
        up = os.path.join(t, '_up'); os.makedirs(up)
        open(os.path.join(t, 'a.md'), 'w', encoding='utf-8').write('一稿')
        R.append(('无录即红', bool(验(t, False))))
        登记('发', os.path.join(t, 'a.md'), t, 说='头一份', 时='2026-12-09T01:00:00Z')
        R.append(('登记後即绿', 验(t, False) == []))
        open(os.path.join(t, 'a.md'), 'w', encoding='utf-8').write('二稿')
        登记('发', os.path.join(t, 'a.md'), t, 说='第二份', 时='2026-12-09T02:00:00Z')
        d = 读(t)
        R.append(('同名两发俱存、各是各的', len(d['件']) == 2 and open(os.path.join(t, '往来', d['件'][0]['档']), encoding='utf-8').read() == '一稿'))
        p0 = os.path.join(t, '往来', d['件'][0]['档'])
        open(p0, 'w', encoding='utf-8').write('一稿改')
        R.append(('原件被改即红', any('被改过' in x for x in 验(t, False))))
        os.remove(p0)
        R.append(('原件被删即红', any('不在了' in x for x in 验(t, False))))
        open(p0, 'w', encoding='utf-8').write('一稿')
        open(os.path.join(t, '往来', '原件', '野.txt'), 'w').write('x')
        R.append(('原件夹多一份没登记即红', any('没登记' in x for x in 验(t, False))))
        os.remove(os.path.join(t, '往来', '原件', '野.txt'))
        open(os.path.join(t, '新.docx'), 'wb').write(b'PK-word')
        R.append(('仓里 Word 没入往来即红', any('Word 没入往来' in x for x in 验(t, False))))
        登记('发', os.path.join(t, '新.docx'), t, 说='Word')
        R.append(('Word 登记後即绿', 验(t, False) == []))
        open(os.path.join(up, 'afe6d384-_002_1209.docx'), 'wb').write(b'PK-author')
        R.append(('本机有作者上传未入即红', any('还没入往来' in x for x in 验(t, False) + _验扫(t, up))))
        新 = 扫(t, 附言='这是我改的', 之处=[os.path.join(up, '*')])
        d = 读(t)
        R.append(('扫即入、附言随记、名去编号', len(新) == 1 and d['件'][-1]['向'] == '收' and d['件'][-1]['附言'] == '这是我改的' and d['件'][-1]['原名'] == '_002_1209.docx'))
        R.append(('再扫不重入', 扫(t, 之处=[os.path.join(up, '*')]) == []))
        R.append(('页有 Word 一览、第1个第2个', '第1个' in open(os.path.join(t, '往来', 'README.md'), encoding='utf-8').read() and '第2个' in open(os.path.join(t, '往来', 'README.md'), encoding='utf-8').read()))
        open(os.path.join(t, '往来', 'README.md'), 'a', encoding='utf-8').write('手改')
        R.append(('README 被手改即红', any('README' in x for x in 验(t, False))))
        写录(读(t), t)
        j = {'tool_input': {'files': ['a.md'], 'caption': '钩之说'}, 'cwd': t}
        global ROOT
        旧 = ROOT; ROOT = t
        try:
            n = 钩发(j)
        finally:
            ROOT = 旧
        R.append(('钩发自存一份', n == 1 and 读(t)['件'][-1]['说'] == '钩之说' and 验(t, False) == []))
    finally:
        shutil.rmtree(t)
    for nm, ok in R:
        print('  %s %s' % ('✓' if ok else '⛔', nm))
    print('往来·自测 %d/%d' % (sum(o for _, o in R), len(R)))
    return all(o for _, o in R)


def _验扫(t, up):
    收过 = {x['指'] for x in 读(t)['件'] if x['向'] == '收'}
    return ['作者发来的一份还没入往来：%s' % p for p in 本机上传([os.path.join(up, '*')]) if 指纹(p) not in 收过]


def _取(a, k, 缺=None):
    return a[a.index(k) + 1] if k in a and a.index(k) + 1 < len(a) else 缺


if __name__ == '__main__':
    a = sys.argv[1:]
    if '--钩发' in a or '--钩收' in a or '--钩扫' in a:   # 钩子：⛔拦任何事，出错只吞
        try:
            j = _钩入()
            if '--钩发' in a:
                钩发(j)
            else:
                扫(ROOT, 附言=(j.get('prompt') or '') if '--钩收' in a else '')
        except Exception as e:
            sys.stderr.write('往来之钩未成（%s）——不拦\n' % e)
        sys.exit(0)
    if '--自测' in a:
        sys.exit(0 if 自测() else 1)
    if '--扫' in a:
        新 = 扫()
        print('✓ 扫：新入 %d 件' % len(新) + ''.join('\n  %03d %s' % (x['序'], x['档']) for x in 新)); sys.exit(0)
    if '--出' in a:
        写录(读()); print('✓ 往来/README.md 已重生'); sys.exit(0)
    if '--验' in a:
        红 = 验()
        print('✓ 往来：每一份原样在、时间线齐' if not 红 else '⛔ ' + '\n⛔ '.join(红))
        sys.exit(0 if not 红 else 1)
    for 向, 键 in (('发', '--发'), ('收', '--收')):
        if 键 in a:
            i = a.index(键); 档们 = []
            for x in a[i + 1:]:
                if x.startswith('--'):
                    break
                档们.append(x)
            for f in 档们:
                条 = 登记(向, f, 说=_取(a, '--说', ''), 时=_取(a, '--时'), 名=_取(a, '--名') if 向 == '收' else None)
                print('✓ 第%d件（%s）：%s' % (条['序'], 向名[向], 条['档']))
            sys.exit(0)
    print(__doc__)
