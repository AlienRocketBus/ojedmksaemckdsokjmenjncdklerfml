#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""正文硬守（1203 坑76·拒错之源头守）：凡工具调用之後（PostToolUse 钩），正文/ 下有改动之章即当场跑硬闸之硬项，
有一格非零即 rc 2、印其格与句——改正文者当场见红、当场治，⛔待造式验、封版、推闸方逮。

其由：1203 总编辑亲手改 510 之白文与骨记，两回写出「一句五逗」（硬错）。坑75 之守在「验」（看 rc、红兼印 ⛔✗），
     第二回造式验 rc 1 逮之、未入定稿——然拒错之的是「⛔犯第二回」：守须在写之当下，⛔只在下游。
     已封诸章硬项俱零（硬闸、检察官逐章守），故凡非零者即新入之病，⛔误报旧章。

用法：
  python3 工具/正文硬守.py          # 钩用：查 git 工作区里正文/ 之改动章（已改、未跟踪），非零 rc 2
  python3 工具/正文硬守.py --自测
"""
import os as _o, sys as _s
_s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__)))
try:
    import _账  # 跑账·自记（工具/跑账.py）
except Exception:
    pass
import os, sys, re, subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, '工具'))


def 改动之章(root=ROOT):
    """→ 正文/ 下工作区有改动（含未跟踪）之 .md 档之列。git 不得即 []（⛔因器崩拦人）。"""
    try:
        r = subprocess.run(['git', '-c', 'core.quotepath=false', 'status', '--porcelain', '--untracked-files=all', '--', '正文/'],
                           cwd=root, capture_output=True, text=True, timeout=10)
    except Exception:
        return []
    out = []
    for l in (r.stdout or '').splitlines():
        p = l[3:].strip().strip('"')
        if ' -> ' in p:
            p = p.split(' -> ')[-1]
        if p.endswith('.md') and os.path.isfile(os.path.join(root, p)):
            out.append(p)
    return out


def 句之示(txt, 格):
    """五逗句之首二十字（至多三句），余格只报数。"""
    if 格 not in ('五逗句', '亮点段五逗'):
        return []
    return [s.strip().split('\n')[-1].strip()[:20] for s in re.split(r'(?<=[。！？…])', txt) if s.count('，') >= 5][:3]


def 查(root=ROOT, 档们=None):
    """→ [(档, {格: 数}, [句…])]，只列有非零之档。"""
    import 硬闸
    红 = []
    for p in (档们 if 档们 is not None else 改动之章(root)):
        try:
            txt = open(os.path.join(root, p), encoding='utf-8').read()
            h = 硬闸.硬项(txt)
        except Exception:
            continue
        nz = {k: v for k, v in h.items() if isinstance(v, int) and v > 0}
        if nz:
            示 = []
            for k in nz:
                示 += 句之示(txt, k)
            红.append((p, nz, 示))
    return 红


def 自测():
    import tempfile, shutil
    ok = 共 = 0
    t = tempfile.mkdtemp()
    try:
        os.makedirs(os.path.join(t, '正文'))
        subprocess.run(['git', 'init', '-q'], cwd=t)
        好 = '《镇冢秘术》\n\n第五百一十章　第一日\n\n屋是後晌租下的。一张桌，一条凳。\n\n【本章亮点】\n\n一、好。\n'
        坏 = 好.replace('屋是後晌租下的。', '往上是那几道，颜色比它深，有的重，有的淡，都是往掌沿上去的，跟掌纹挨着。')
        open(os.path.join(t, '正文', '甲.md'), 'w', encoding='utf-8').write(好)
        共 += 1; ok += (查(t) == [])                                  # 未跟踪之好章：零红
        open(os.path.join(t, '正文', '甲.md'), 'w', encoding='utf-8').write(坏)
        r = 查(t)
        共 += 1; ok += (len(r) == 1 and r[0][1].get('五逗句') == 1 and r[0][2] and r[0][2][0].startswith('往上是那几道'))
        open(os.path.join(t, '正文', '甲.md'), 'w', encoding='utf-8').write(好.replace('第一日', '第一日v2:'))
        r = 查(t)
        共 += 1; ok += (len(r) == 1 and r[0][1].get('英文') and r[0][1].get('半角冒'))
        共 += 1; ok += (查(t, []) == [])                              # 无改动之章：零
    finally:
        shutil.rmtree(t, ignore_errors=True)
    # 真仓：已封诸章非改动者⛔入（钩只看改动）；钩已挂
    import json
    try:
        s = json.load(open(os.path.join(ROOT, '.claude', 'settings.json'), encoding='utf-8'))
        挂 = any('正文硬守.py' in h.get('command', '') for m in s.get('hooks', {}).get('PostToolUse', []) for h in m.get('hooks', []))
    except Exception:
        挂 = False
    共 += 1; ok += 挂
    print('正文硬守·自测 %d/%d %s' % (ok, 共, '全通' if ok == 共 else '有败'))
    return 0 if ok == 共 else 1


def main():
    if '--自测' in sys.argv:
        sys.exit(自测())
    红 = 查()
    if not 红:
        sys.exit(0)
    行 = ['⛔ 正文硬守（坑76·拒错）：改动之正文有硬错——当场治，⛔留待造式验／封版：']
    for p, nz, 示 in 红:
        行.append('  %s：%s' % (p, '、'.join('%s %d' % kv for kv in nz.items())))
        for s in 示:
            行.append('    五逗之句：「%s…」' % s)
    sys.stderr.write('\n'.join(行) + '\n')
    sys.exit(2)


if __name__ == '__main__':
    main()
