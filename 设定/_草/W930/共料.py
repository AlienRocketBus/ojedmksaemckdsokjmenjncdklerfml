#!/usr/bin/env python3
"""W930 环1：第1—3章之共料（三法一字相同·零 token）→ 设定/_草/W930/共料_第1-3章.md
诸源：书脑之器（正文之行、_席节、_病册条、行中之引、_诸档）、料_第1章.md 之评委总判与设定线之账摘。
守锚只取明引（N:L、N：L、第N章第L行），⛔裸「:L」（噪）；诊档（大升级通读、病册、大审）⛔计。
用：python3 设定/_草/W930/共料.py [--自测]"""
import os, re, sys, collections
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.path.join(ROOT, '工具'))
import 书脑 as B
章们 = (1, 2, 3)
出档 = os.path.join(ROOT, '设定', '_草', 'W930', '共料_第1-3章.md')
重档式 = re.compile(r'(圣经|canon|人物状态册|全书记忆/|二稿账|悬线|施工表)')

def 守锚():
    数 = collections.defaultdict(lambda: [0, set(), False])
    for f, r in B._诸档(ROOT):
        if B.诊档式.search(r):
            continue
        try:
            L = open(f, encoding='utf-8').read().split('\n')
        except Exception:
            continue
        for x in L:
            if not re.search(r'[:：]\d|第\d+章第\d+行', x):
                continue
            for 章, a, b, 名 in B.行中之引(x):
                if 名 == '裸' or 章 not in 章们 or b - a > 40:
                    continue
                for l in range(a, b + 1):
                    v = 数[(章, l)]
                    v[0] += 1; v[1].add(r.split('#')[0]); v[2] = v[2] or bool(重档式.search(r))
    return 数

def 节(题, 文):
    return '## %s\n\n%s\n' % (题, 文.strip())

def 旧节(题头):
    p = os.path.join(ROOT, '设定', '_草', 'W930', '料_第1章.md')
    t = open(p, encoding='utf-8').read()
    i = t.index(题头)
    m = re.compile(r'\n## [一二三四五六七八九十]+、').search(t, i + 1)
    j = m.start() if m else -1
    return t[i:j if j != -1 else None].split('\n', 1)[1]


def 读者之证():
    import json, collections
    p = os.path.join(ROOT, '设定', '_草', 'W930', '量具_结果.json')
    if not os.path.exists(p):
        return None
    o = json.load(open(p, encoding='utf-8'))['原']
    放 = collections.Counter(); 跳 = collections.Counter(); 页欲 = collections.defaultdict(list)
    for x in o:
        for g in x['pages']:
            页欲[g['page']].append(g['desire'])
            if g['go'] == '放':
                放[g['page']] += 1
        if x['weak'].strip():
            跳[x['weak'].strip()[:80]] += 1
    行 = ['原稿交十二位新读者（去名·六型各二）初读之实（W930 环2·零·wf_fb1157a5-01d）：此为三证①「病之实」之读者之证——诊所指之病与读者之放下处相合者为真病。', '', '逐页（约三千字一页）续读之欲之均：' + '；'.join('第%d页 %.1f（%d 人）' % (k, sum(v) / len(v), len(v)) for k, v in sorted(页欲.items())), '中途放下：' + ('；'.join('第%d页 %d 人' % kv for kv in sorted(放.items())) or '无'), '', '最想跳过之一处（人数）：']
    行 += ['- %d 人：「%s」' % (n, t) for t, n in 跳.most_common()]
    return '\n'.join(行)

def 生():
    诸 = ['# 第1—3章之共料（W930 环1·三法一字相同·器生·⛔手改）\n\n> 设定诸裁之态：一律照现行圣经（`设定/00_镇冢秘术_唯一总圣经.md`）；评委六节动圣经之裁只作参，稿中所用者逐条标出。章号与章界⛔动（三章不并）。⛔改圣经本档。\n']
    文 = []
    for n in 章们:
        L = B.正文之行(n, ROOT)
        文.append('### 第%d章（%s·白文 %d 字）\n' % (n, os.path.basename(B.正文档(n, ROOT)), B.白文字数(n, ROOT)) + '\n'.join('%d: %s' % (i + 1, x) for i, x in enumerate(L) if x.strip()))
    诸.append(节('一、原稿第1—3章（全文·行号）', '\n\n'.join(文)))
    席 = []
    for n in 章们:
        for 名, 档, a, b, t in B._席节(n, ROOT):
            席.append('### 第%d章·%s（%s:%d—%d）\n%s' % (n, 名, 档, a, b, t))
    诸.append(节('二、三席第1—3章之节（大升级通读·09-30）', '\n\n'.join(席)))
    诸.append(节('三、评委·十章段之总判（摘）', 旧节('## 三、评委·十章段之总判')))
    病 = []
    for n in 章们:
        病.append('### 第%d章\n' % n + '\n'.join('- %s｜%s' % x for x in B._病册条(n, ROOT)))
    诸.append(节('四、病册引第1—3章之条', '\n\n'.join(病)))
    数 = 守锚()
    锚 = []
    for n in 章们:
        L = B.正文之行(n, ROOT)
        行 = sorted(l for (c, l), v in 数.items() if c == n and (v[0] >= 2 or v[2]) and 1 <= l <= len(L) and L[l - 1].strip())
        锚.append('### 第%d章（守锚 %d 行）\n' % (n, len(行)) + '\n'.join('- %d:%d｜被明引 %d｜%s｜「%s」' % (n, l, 数[(n, l)][0], '、'.join(sorted(数[(n, l)][1])[:3]), L[l - 1].strip()[:90]) for l in 行))
    诸.append(节('五、守锚（被明引 ≥2 或见於圣经／canon／人物状态册／全书记忆／二稿账／悬线／施工表之句）', '新稿若动此诸句之事、物、话，须与其被引之处相合；动之者於稿末逐条列「动锚：N:L→新稿何处·何以仍合」。\n\n' + '\n\n'.join(锚)))
    接 = []
    for n in range(4, 11):
        L = [x for x in B.正文之行(n, ROOT) if x.strip()]
        接.append('### 第%d章·首\n%s\n### 第%d章·尾\n%s' % (n, '\n'.join(L[:10]), n, '\n'.join(L[-10:])))
    诸.append(节('六、接续之约：第4—10章各章首尾各十行（新稿须与之接得上）', '\n\n'.join(接)))
    诸.append(节('七、设定线之账·前百章应落（摘）', 旧节('## 六、设定线之账·前百章应落')))
    证 = 读者之证()
    if 证:
        诸.append(节('八、新读者於原稿之放下处与最想跳过之句', 证))
    return '\n'.join(诸)

def 自测():
    t = 生()
    for k in ('一、原稿', '二、三席', '三、评委', '四、病册', '五、守锚', '六、接续', '七、设定线'):
        assert ('## ' + k) in t, k
    assert '判据' not in t.split('## 二、')[0][:400], '共料⛔含判据'
    assert '第1章（守锚' in t and '第3章（守锚' in t
    print('自测 4/4')

if __name__ == '__main__':
    if sys.argv[1:] == ['--自测']:
        自测(); sys.exit()
    t = 生()
    open(出档, 'w', encoding='utf-8').write(t)
    print('✓ %s（%d 字）' % (os.path.relpath(出档, ROOT), len(t)))
