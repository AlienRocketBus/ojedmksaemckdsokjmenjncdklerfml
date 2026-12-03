#!/usr/bin/env python3
"""W937 环1 切料（零 token·预审 wf_8c11fad6-f77 二攻之防）：圣经按节切、长行按句折（≤1500 字）、每行带「圣经:行」之号；
出 料_核.md（诸席共读：一、全书之约 4962、末尾五覆节、诸剧情庭之「裁（一句）」、十之定性与日历锚之首、十一之补）与四角之分料。
用：python3 设定/_草/W937/切料.py  → 印各档字数与最长行；--自测"""
import os, re, sys, subprocess
仓 = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
出 = os.path.dirname(os.path.abspath(__file__))
经 = os.path.join(仓, '设定/00_镇冢秘术_唯一总圣经.md')
def 折(l, 限=1500):
    if len(l) <= 限: return [l]
    块, 今 = [], ''
    for 句 in re.split(r'(?<=[。；！？])', l):
        if len(今) + len(句) > 限 and 今: 块.append(今); 今 = ''
        今 += 句
        while len(今) > 限: 块.append(今[:限]); 今 = 今[限:]
    if 今: 块.append(今)
    return 块
def 节(L, H, 起, 顶=None):
    i = 起 - 1; j = next((h for h in H if h > i), len(L)); 行, n = [], 0
    for k in range(i, j):
        for p in 折(L[k]):
            if 顶 and n + len(p) > 顶: 行.append('〔节余略：以 grep -n 於 设定/00_镇冢秘术_唯一总圣经.md 第%d—%d行 查·⛔通读〕' % (k + 1, j)); return '\n'.join(行)
            行.append('经%d｜%s' % (k + 1, p)); n += len(p)
    return '\n'.join(行)
def 庭之裁(p, 顶=40):
    t = open(p, encoding='utf-8').read().split('\n')
    def 取(判):
        for i, l in enumerate(t):
            if l.startswith('## ') and 判(l):
                j = next((k for k in range(i + 1, len(t)) if t[k].startswith('## ')), len(t))
                return '\n'.join(t[i:min(j, i + 顶)])
    return (取(lambda l: l.startswith('## 裁') or l.startswith('## ⛔此裁无效'))
            or 取(lambda l: re.match(r'## [甲壹一子][、，]裁定', l)) or '\n'.join(t[:25]))
def 跑(*a):
    return subprocess.run([sys.executable, *a], cwd=仓, capture_output=True, text=True).stdout
def 造():
    L = open(经, encoding='utf-8').read().split('\n'); H = [i for i, l in enumerate(L) if l.startswith('## ')]
    S = lambda s, 顶=None: 节(L, H, s, 顶)
    庭 = sorted(f for f in os.listdir(os.path.join(仓, '设定')) if f.startswith('剧情庭_'))
    核 = ['# W937 料之核（诸席共读·先读）', '> 行首「经N｜」＝总圣经第 N 行（证之格「圣经:N」）。正文在 `正文/镇冢秘术_第{汉字章号}章_*.md`（`ls 正文 | grep 第X章`）；前三章之现稿在 `二稿/`（已定二稿，覆 正文/ 之第1—3章）。证之格只二：「圣经:行」或「正文/档名:行」，书脑之摘⛔充证。',
          '> ★现行之准：下「覆节」五与诸剧情庭之裁，凡与圣经上文相抵者以此为准；节题带「〔…作废〕」「旧章号作废」者以後裁为准。案若触已裁之题（D1、D3、D4、D6、D10、D11、终局庭_510、势诸段）须引原裁之由并书何以翻案，否则攻者直判弃。',
          '\n## 一', S(745), '\n## 全书之约（4962 节·⛔读 5011—8011「书之终点与三段」全节，只许 grep）', S(4962),
          '\n## 覆节五（以此为准）', S(11494), S(11576), S(11591), S(11604), S(11619),
          '\n## 十一之补（章数实图）', S(2311), '\n## 十之首（定性与日历锚·逐章之记⛔读）', S(2180, 4000),
          '\n## 诸剧情庭之裁（各取「裁」节·全档在 设定/剧情庭_*.md，要时 grep）']
    for f in 庭: 核 += ['\n### ' + f, 庭之裁(os.path.join(仓, '设定', f))]
    角 = {
     '吸引': [S(829), S(1484), S(1671), '\n## 读者之实', open(os.path.join(仓, '设定/_草/W934/读者之声_数.md'), encoding='utf-8').read()],
     '闭环': [S(829), S(2396), S(2572), S(2746), '\n## 查下游之器（零 token·案之 touches 须列实查所得之章号并带命令）\n- `python3 工具/书脑.py 问 词…`（查典诸层＋一线之迹）\n- `python3 工具/书脑.py 引 N[:L]`（被引之网）\n- `python3 工具/书脑.py 线料 名 词`（设定线之片料）\n- `python3 工具/书脑.py 约 N`（守锚、後揭、年月、地理诸约）\n- 设定线之账、大问挂账、悬线俱只许 grep 或经上器取片，⛔通读'],
     '前三十': [S(2687), S(2707), '\n## 读者之实', open(os.path.join(仓, '设定/_草/W934/读者之声_数.md'), encoding='utf-8').read(), '\n## 第1—30章之诊料（书脑 节 1 30）', 跑('工具/书脑.py', '节', '1', '30')],
     '人物': [S(1700), S(2123), S(2746), S(2811), '\n## 人物新册', open(os.path.join(仓, '设定/03_人物新册.md'), encoding='utf-8').read(), '\n## 废案墓地之目（全档 设定/99_镇冢秘术_废案墓地.md·要时 grep）', '\n'.join(l for l in open(os.path.join(仓, '设定/99_镇冢秘术_废案墓地.md'), encoding='utf-8').read().split('\n') if l.startswith('#'))],
    }
    写 = {'料_核.md': '\n'.join(核)}
    for k, v in 角.items(): 写['料_%s.md' % k] = '# W937 料·%s角\n' % k + '\n'.join(v)
    for n, t in 写.items():
        open(os.path.join(出, n), 'w', encoding='utf-8').write(t)
        print('%s %d 字·最长行 %d' % (n, len(t), max(map(len, t.split('\n')))))
def 自测():
    assert all(len(x) <= 1500 for x in 折('甲。' * 2000)) and ''.join(折('甲。' * 2000)) == '甲。' * 2000
    assert 折('短') == ['短']
    L = ['## a', 'x' * 10, '## b', 'y']; assert '经2｜' in 节(L, [0, 2], 1) and 'y' not in 节(L, [0, 2], 1)
    d4 = 庭之裁(os.path.join(仓, '设定/剧情庭_D4_玄微走九站.md')); assert d4.startswith('## 一、裁定'), d4[:40]
    for f in ('D1_老头之年', 'D6_床上那人', 'D10_师兄师弟'): assert '裁定' in 庭之裁(os.path.join(仓, '设定/剧情庭_%s.md' % f)).split('\n')[0], f
    print('切料·自测 5/5（折无失字、短行不动、节界、D4 之裁定入核、D1/D6/D10 之裁定入核）')
if __name__ == '__main__':
    自测() if sys.argv[1:] == ['--自测'] else 造()
