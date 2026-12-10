# -*- coding: utf-8 -*-
"""改稿（正版与旧稿之守·零 token；1210 作者令）。

作者原话：「我们这个最新稿，一定要作为小说的这个最新稿，这个是最基本的。一定要有一个机制……
所有的那个旧稿也都不能扔，都要保存着，都要有一个修改记录……每次只要我们修改，你都要在这个 GitHub 端都要有这么一个修改记录。」

三条死规矩（全测「正版与改稿录」之格守之，读者可见之闸，红即推不上去）：
  一、正版只在一处：`九鼎镇气/正文/第NNN章_*.md` 就是这一章的最新稿。改稿只改它；⛔另起「放开稿」放在别处
      （`正文/_候/` 里只许放旧稿与改前之存，档名须带「旧定稿」「改前」「封版前」之类；见 _候_活稿式）。
  二、每一版都存：每改一回，这一版整章另存一份到 `正文/_旧稿/第NNN章/v<版次>_<月日>_<指纹>.md`，⛔删、⛔改。
  三、每一版都记：`正文/改稿录.json`（器读）与 `正文/改稿录.md`（人读）逐版记：第几版、哪天、指纹、改了什么、存在哪。
      正版之指纹须等於改稿录里这一章末一版之指纹——改了没记，即红。

用：
  python3 工具/改稿.py --记 3 "改了什么"   # 改完一章即跑：存这一版、记一笔、重生改稿录.md
  python3 工具/改稿.py --自记             # 提交时钩子跑：凡正版与末一版不同者，自存自记（注「提交时自动存档」）
  python3 工具/改稿.py --验               # 三条规矩逐条验（0 绿｜1 红）
  python3 工具/改稿.py --补史 [3="注"…]   # 一次性：自 git 历史把各章过去每一版补进旧稿库与改稿录（当前未提交之正版可给注）
  python3 工具/改稿.py --自测
"""
import hashlib, json, os, re, subprocess, sys, tempfile, shutil, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
正文 = os.path.join(ROOT, '九鼎镇气', '正文')
旧库 = os.path.join(正文, '_旧稿')
录J = os.path.join(正文, '改稿录.json')
录M = os.path.join(正文, '改稿录.md')
章式 = re.compile(r'^第(\d{3})章_[^/]+\.md$')
_候_活稿式 = re.compile(r'^第\d{3}章_[^_/]+_放开稿\.md$')   # 「活」的另一份稿：⛔（正版只在 正文/）


def 指纹(路):
    return hashlib.sha256(open(路, 'rb').read()).hexdigest()


def 诸章(根=None):
    根 = 根 or 正文
    out = {}
    for f in sorted(os.listdir(根)):
        m = 章式.match(f)
        if m and os.path.isfile(os.path.join(根, f)) and not re.search(r'改前|旧定稿|放开稿|封版前', f):
            out[int(m.group(1))] = f
    return out


def 读录(p=None):
    p = p or 录J
    if not os.path.exists(p):
        return {'说明': '', '章': {}}
    return json.load(open(p, encoding='utf-8'))


def 写录(d, pj=None, pm=None):
    pj = pj or 录J; pm = pm or 录M
    d['说明'] = ('每章每一版之记（1210 作者令「旧稿都不能扔，都要保存着，都要有一个修改记录」）。'
               '正版＝正文/第NNN章_*.md；每版全文存 正文/_旧稿/第NNN章/；本档由 工具/改稿.py 写，⛔手改。')
    json.dump(d, open(pj, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    open(pj, 'a', encoding='utf-8').write('\n')
    open(pm, 'w', encoding='utf-8').write(生MD(d))


def 生MD(d):
    L = ['# 改稿录（《九鼎镇气》正文每章每一版）', '',
         '> 正版（最新稿）只在 `九鼎镇气/正文/第NNN章_*.md`；每一版的全文都存在 `九鼎镇气/正文/_旧稿/第NNN章/`，一版不扔。',
         '> 本页由 `工具/改稿.py` 自动生成；全测「正版与改稿录」逐版核对：正版与末一版不同、旧稿缺一版，都推不上去。', '']
    for k in sorted(d['章'], key=int):
        vs = d['章'][k]
        L.append('## 第%d章（共 %d 版，末一版即正版）' % (int(k), len(vs)))
        L.append('')
        L.append('| 版 | 日子 | 指纹 | 改了什么 | 存档 |')
        L.append('|---|---|---|---|---|')
        for v in vs:
            L.append('| %d | %s | `%s` | %s | `%s` |' % (v['版'], v['日'], v['指'][:12], v['注'].replace('|', '｜').replace('\n', ' '), v['档']))
        L.append('')
    return '\n'.join(L)


def _存(d, n, 档名, 内容路或文, 注, 日, 根=None, is_text=False):
    """存一版：内容写进旧稿库、记一笔。→ 新版之条"""
    根 = 根 or 正文
    k = str(n)
    vs = d['章'].setdefault(k, [])
    文 = 内容路或文 if is_text else open(内容路或文, encoding='utf-8').read()
    h = hashlib.sha256(文.encode('utf-8')).hexdigest()
    if vs and vs[-1]['指'] == h:
        return None
    if any(v['指'] == h for v in vs):
        # 改回了某一旧版：照样记一版（存档同文），⛔漏记
        pass
    版 = len(vs) + 1
    子 = os.path.join(根, '_旧稿', '第%03d章' % n)
    os.makedirs(子, exist_ok=True)
    名 = 'v%02d_%s_%s.md' % (版, 日, h[:12])
    open(os.path.join(子, 名), 'w', encoding='utf-8').write(文)
    条 = {'版': 版, '日': 日, '指': h, '注': 注, '档': '_旧稿/第%03d章/%s' % (n, 名), '正版档': 档名}
    vs.append(条)
    return 条


def 记(n, 注, 日=None, 根=None):
    根 = 根 or 正文
    章们 = 诸章(根)
    assert n in 章们, '正文里没有第%d章' % n
    d = 读录(os.path.join(根, '改稿录.json'))
    条 = _存(d, n, 章们[n], os.path.join(根, 章们[n]), 注, 日 or time.strftime('%m%d'), 根)
    写录(d, os.path.join(根, '改稿录.json'), os.path.join(根, '改稿录.md'))
    return 条


def 自记(根=None):
    根 = 根 or 正文
    d = 读录(os.path.join(根, '改稿录.json'))
    新 = []
    for n, f in 诸章(根).items():
        vs = d['章'].get(str(n), [])
        if not vs or vs[-1]['指'] != 指纹(os.path.join(根, f)):
            条 = _存(d, n, f, os.path.join(根, f), '提交时自动存档（改了什么见该提交之说明）', time.strftime('%m%d'), 根)
            if 条:
                新.append((n, 条['版']))
    if 新:
        写录(d, os.path.join(根, '改稿录.json'), os.path.join(根, '改稿录.md'))
    return 新


def 验(根=None):
    """→ [红之条]"""
    根 = 根 or 正文
    红 = []
    pj = os.path.join(根, '改稿录.json'); pm = os.path.join(根, '改稿录.md')
    if not os.path.exists(pj):
        return ['无改稿录（python3 工具/改稿.py --补史 或 --记）']
    d = 读录(pj)
    for n, f in 诸章(根).items():
        vs = d['章'].get(str(n))
        if not vs:
            红.append('第%d章：改稿录里没有它（python3 工具/改稿.py --记 %d "…"）' % (n, n)); continue
        if vs[-1]['指'] != 指纹(os.path.join(根, f)):
            红.append('第%d章：正版改了没记（正版之指纹≠改稿录末一版；python3 工具/改稿.py --记 %d "改了什么"）' % (n, n))
    for k, vs in d['章'].items():
        for i, v in enumerate(vs):
            p = os.path.join(根, v['档'])
            if v['版'] != i + 1:
                红.append('第%s章：版次不连（第%d条记作第%d版）' % (k, i + 1, v['版']))
            if not os.path.exists(p):
                红.append('第%s章第%d版之旧稿不在：%s（旧稿⛔删）' % (k, v['版'], v['档']))
            elif 指纹(p) != v['指']:
                红.append('第%s章第%d版之旧稿被改过：%s（旧稿⛔改）' % (k, v['版'], v['档']))
            if not v.get('注', '').strip():
                红.append('第%s章第%d版没写改了什么' % (k, v['版']))
    for f in sorted(os.listdir(根)):
        if 章式.match(f) and re.search(r'改前|旧定稿|放开稿|封版前', f):
            红.append('正文/ 根下只放正版，%s 是旧稿或另一份稿——挪去 正文/_候/' % f)
    候 = os.path.join(根, '_候')
    if os.path.isdir(候):
        for f in sorted(os.listdir(候)):
            if _候_活稿式.match(f):
                红.append('_候 里有一份「活」的稿：%s——正版只在 正文/，新稿直接改正版（旧的改名带「改前」「旧定稿」存着）' % f)
    if os.path.exists(pm) and open(pm, encoding='utf-8').read() != 生MD(d):
        红.append('改稿录.md 与 改稿录.json 不合（python3 工具/改稿.py --记 或 --自记 重生）')
    if not os.path.exists(pm):
        红.append('无 改稿录.md')
    return 红


def 补史(注们=None):
    """自 git 历史补齐：各章正版档与旧「放开稿」档之每一个提交过的版本，按提交时序，去重，逐版存、逐版记；末了补上当前正版。"""
    def git(*a):
        return subprocess.run(['git', '-c', 'core.quotePath=false'] + list(a), cwd=ROOT, capture_output=True, text=True).stdout
    d = 读录()
    if d['章']:
        print('改稿录已有，⛔重补（只许 --记 往後添）'); return False
    for n, f in 诸章().items():
        题 = f[:-3]
        路们 = [('九鼎镇气/正文/' + f, '正版线'), ('九鼎镇气/正文/_候/%s_放开稿.md' % 题, '放开稿线')]
        版们 = []
        for p, 线 in 路们:
            for ln in git('log', '--format=%H\t%ct\t%cd\t%s', '--date=format:%m%d', '--', p).splitlines():
                c, ts, 日, 题目 = ln.split('\t', 3)
                文 = subprocess.run(['git', 'show', '%s:%s' % (c, p)], cwd=ROOT, capture_output=True).stdout
                if not 文:
                    continue
                版们.append((int(ts), 日, 文.decode('utf-8'), '〔%s〕%s（提交 %s）' % (线, 题目[:90], c[:9])))
        版们.sort(key=lambda x: x[0])
        已 = set()
        for ts, 日, 文, 注 in 版们:
            h = hashlib.sha256(文.encode('utf-8')).hexdigest()
            if h in 已:
                continue
            已.add(h)
            _存(d, n, f, 文, 注, 日, is_text=True)
        # 当前正版（含未提交之改）
        cur = open(os.path.join(正文, f), encoding='utf-8').read()
        vs = d['章'].get(str(n), [])
        if not vs or vs[-1]['指'] != hashlib.sha256(cur.encode('utf-8')).hexdigest():
            _存(d, n, f, cur, (注们 or {}).get(n, '（补史时之正版，含未提交之改）'), time.strftime('%m%d'), is_text=True)
    写录(d)
    for k, vs in sorted(d['章'].items(), key=lambda x: int(x[0])):
        print('  第%s章：补得 %d 版' % (k, len(vs)))
    return True


def 自测():
    R = []
    t = tempfile.mkdtemp()
    try:
        os.makedirs(os.path.join(t, '_候'))
        z = os.path.join(t, '第001章_试.md')
        open(z, 'w', encoding='utf-8').write('一稿')
        R.append(('无录即红', bool(验(t))))
        记(1, '头一版', '1210', t)
        R.append(('记後即绿', 验(t) == []))
        open(z, 'w', encoding='utf-8').write('二稿')
        R.append(('改了没记即红', any('改了没记' in x for x in 验(t))))
        新 = 自记(t)
        R.append(('自记补上一版、即绿', 新 == [(1, 2)] and 验(t) == []))
        d = 读录(os.path.join(t, '改稿录.json'))
        R.append(('两版俱存、旧稿全文在', len(d['章']['1']) == 2 and open(os.path.join(t, d['章']['1'][0]['档']), encoding='utf-8').read() == '一稿'))
        os.remove(os.path.join(t, d['章']['1'][0]['档']))
        R.append(('删旧稿即红', any('旧稿不在' in x for x in 验(t))))
        open(os.path.join(t, d['章']['1'][0]['档']), 'w', encoding='utf-8').write('一稿')
        open(os.path.join(t, '_候', '第002章_试_放开稿.md'), 'w', encoding='utf-8').write('x')
        R.append(('_候 藏活稿即红', any('活」的稿' in x for x in 验(t))))
        os.rename(os.path.join(t, '_候', '第002章_试_放开稿.md'), os.path.join(t, '_候', '第002章_试_放开稿_改前1210.md'))
        R.append(('改前之存不红', 验(t) == []))
        R.append(('记同一版不重记', 记(1, '又记', '1210', t) is None))
    finally:
        shutil.rmtree(t)
    for nm, ok in R:
        print('  %s %s' % ('✓' if ok else '⛔', nm))
    print('改稿·自测 %d/%d' % (sum(o for _, o in R), len(R)))
    return all(o for _, o in R)


if __name__ == '__main__':
    a = sys.argv[1:]
    if '--自测' in a:
        sys.exit(0 if 自测() else 1)
    if '--补史' in a:
        注们 = {}
        for x in a:
            m = re.match(r'^(\d+)=(.+)$', x, re.S)
            if m: 注们[int(m.group(1))] = m.group(2)
        sys.exit(0 if 补史(注们) else 1)
    if '--自记' in a:
        新 = 自记()
        print('✓ 自记：%s' % ('、'.join('第%d章第%d版' % x for x in 新) if 新 else '无新版'))
        sys.exit(0)
    if '--记' in a:
        i = a.index('--记'); n = int(a[i + 1]); 注 = a[i + 2] if len(a) > i + 2 else ''
        assert 注.strip(), '须写改了什么'
        条 = 记(n, 注)
        print('✓ 第%d章第%d版已存已记：%s' % (n, 条['版'], 条['档']) if 条 else '· 第%d章正版与末一版同，不重记' % n)
        sys.exit(0)
    if '--验' in a:
        红 = 验()
        print('✓ 正版即最新稿、每版俱存俱记' if not 红 else '⛔ ' + '\n⛔ '.join(红))
        sys.exit(0 if not 红 else 1)
    print(__doc__)
