# -*- coding: utf-8 -*-
"""卷後——十章单元写毕之後一条命令（1203 器之大汰立·替旧 封版 --後 之同步之口）。

【其立之由】1203 作者令「那些伤书的……全都给我废掉」「工具不要过多，我们只用最有用的这几个工具」：
  旧之逐章封版流水线（封版、自走、造章……）俱删；二稿依新全书大纲以十章为一单元从头重写。
  而 进化树、体系总图 原只由 封版 --後 跑——口删则诸图俱停。故立本器：十章单元写毕之後（正文已落、提交之前）跑一回，
  依次同步诸图与诸账，零 token。〔1203 器之二汰〕一稿正文之同步与闸（阅读器、详记、剧情与人物之链图、崩坏与格式之闸）
  俱删——其所读係旧正文，二稿之器另立於 九鼎镇气/；本器只留二稿与体系之步。

【步】（依次；同步之步败只 ⚠ 照跑下一步，验之步败 rc 1）
  进化树 --随 → 总站（总图、人物册、动机图·自二稿圣经）→ 体系总图 --随治 → 法用之守 --报（〔1203〕只报·⛔拦：法用册之红⛔阻单元之同步）

用法：
    python3 工具/卷後.py            # 跑诸步（十章单元写毕之後）
    python3 工具/卷後.py --演       # 只印其步、⛔跑
    python3 工具/卷後.py --自测     # 负测
"""
import os as _o, sys as _s
_s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__)))
try:
    import _账  # 跑账·自记（工具/跑账.py）
except Exception:
    pass
import os, re, subprocess, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# (名, 器, 参, 验否)——验之步红即 rc 1；同步之步红只 ⚠（⛔停後步：一图之败⛔拖诸图）
步们 = (
    ('进化树', '进化树.py', ['--随'], False),
    ('总站', '总站.py', [], False),
    ('体系总图', '体系总图.py', ['--随治'], False),
    ('法用之守', '法用之守.py', ['--报'], False),   # 〔1203〕只报（⛔验之步）
)


def 跑(root=ROOT, 演=False, 步=None, 限=900):
    """依次跑诸步 → rc（0 俱过｜1 验之步红）。演：只印其步。"""
    print('════ 卷後（十章单元写毕之後·%s）════' % ('演：只印' if 演 else '依次同步诸图与诸账'))
    红 = []
    for 名, 器, 参, 验 in (步 or 步们):
        令 = [sys.executable, os.path.join(root, '工具', 器)] + list(参)
        if 演:
            print('  · %-8s python3 工具/%s %s' % (名, 器, ' '.join(参)))
            continue
        t0 = time.time()
        try:
            r = subprocess.run(令, cwd=root, capture_output=True, text=True, timeout=限)
            rc, out = r.returncode, (r.stdout or '') + (r.stderr or '')
        except subprocess.TimeoutExpired:
            rc, out = -1, '逾 %d 秒' % 限
        except OSError as e:
            rc, out = -2, str(e)
        末 = ([l.strip() for l in out.split('\n') if l.strip()] or ['（无印）'])[-1]
        符 = '✓' if rc == 0 else ('⛔' if 验 else '⚠')
        print('  %s %-8s rc=%d %4.0fs  %s' % (符, 名, rc, time.time() - t0, 末[:150]))
        if rc != 0 and 验:
            红.append(名)
    if 演:
        return 0
    if 红:
        print('⛔ 卷後：验之步红 %d（%s）——逐条治後再跑' % (len(红), '、'.join(红)))
        return 1
    print('✓ 卷後：诸图诸账已同步、诸验俱过——提交之（正文、设定/体系总图.md、设定/进化树.md、总站）；本单元之纲若有改，同回更新 设定/总剧情/（作者 1203 令：总剧情俱存 GitHub）')
    return 0


def 自测():
    import tempfile, shutil, io, contextlib
    R = []

    def T(名, ok):
        R.append((名, bool(ok)))
    # ① 诸步之器俱在盘、无已删之器（旧流水线之器⛔复入）
    T('①诸步之器俱在 工具/', all(os.path.isfile(os.path.join(ROOT, '工具', 器)) for _, 器, _, _ in 步们))
    # ② 诸参俱为其器所认（参之字面见於其器之码）
    T('②诸参为其器所认', all(all(p in open(os.path.join(ROOT, '工具', 器), encoding='utf-8').read() for p in 参)
                        for _, 器, 参, _ in 步们))
    # ③ 体系总图 --随治、进化树 --随、总站 俱在（替 封版 --後 之口）；一稿正文之器（器之二汰）⛔复入
    名们 = [x[0] for x in 步们]
    T('③替旧口：进化树、总站、体系总图、法用之守 俱在其步', all(x in 名们 for x in ('进化树', '总站', '体系总图', '法用之守')))
    T('③之二 体系总图先於法用之守之报（图随而後报）；〔1203〕法用之守只报、⛔验之步', 名们.index('体系总图') < 名们.index('法用之守')
      and not any(验 for 名, _, _, 验 in 步们 if 名 == '法用之守'))
    _旧 = ('同步全本' + '阅读器', '全书' + '记忆', '剧情' + '链', '剧情' + '全图', '人物' + '链', '崩坏' + '闸', '硬' + '闸')
    T('③之三 一稿正文之器（器之二汰）⛔在其步', not any(x in 名们 for x in _旧))
    # ④ 演：只印、⛔跑
    b = io.StringIO()
    with contextlib.redirect_stdout(b):
        rc = 跑(演=True)
    T('④--演 只印诸步（rc 0、%d 行）' % len(步们), rc == 0 and all(('工具/' + 器) in b.getvalue() for _, 器, _, _ in 步们))
    # ⑤ 假仓：同步之步红只 ⚠ 照跑後步；验之步红 → rc 1
    t = tempfile.mkdtemp(prefix='卷後_')
    try:
        os.makedirs(os.path.join(t, '工具'))
        for n, 码 in (('甲.py', 'print("甲成")'), ('乙.py', 'import sys; print("乙坏"); sys.exit(3)'),
                      ('丙.py', 'open("丙.跑", "w").write("x"); print("丙成")'), ('丁.py', 'import sys; sys.exit(1)')):
            open(os.path.join(t, '工具', n), 'w', encoding='utf-8').write(码 + '\n')
        b = io.StringIO()
        with contextlib.redirect_stdout(b):
            rc1 = 跑(t, 步=(('甲', '甲.py', [], False), ('乙', '乙.py', [], False), ('丙', '丙.py', [], True)))
            rc2 = 跑(t, 步=(('甲', '甲.py', [], False), ('丁', '丁.py', [], True)))
        T('⑤同步之步红只 ⚠、後步照跑、rc 0', rc1 == 0 and os.path.exists(os.path.join(t, '丙.跑')) and '⚠ 乙' in b.getvalue())
        T('⑤之二 验之步红 → rc 1 且印其名', rc2 == 1 and '⛔ 卷後：验之步红 1（丁）' in b.getvalue())
    finally:
        shutil.rmtree(t, ignore_errors=True)
    坏 = [n for n, ok in R if not ok]
    for n, ok in R:
        print('  %s %s' % ('✓' if ok else '⛔', n))
    print('卷後·自测 %d/%d%s' % (len(R) - len(坏), len(R), ' 全通' if not 坏 else ''))
    return not 坏


if __name__ == '__main__':
    a = sys.argv[1:]
    if '--自测' in a:
        sys.exit(0 if 自测() else 1)
    sys.exit(跑(演='--演' in a))
