# -*- coding: utf-8 -*-
"""负测·硬闸（2026-09-01 立；1203 器之大汰改）

★1203 硬闸削至三类之格：半角标点（, : ; ? ! " '）、英文、段间空行。本测守三件：
　①所留之格该认的认；②**所去之格（破折、五逗、禁抖、章号入正文、叠词）一格不许再报**——伤书之格⛔借尸还魂；
　③硬项之处逐格与硬项同数（全书回灌），且其印行号对。
★★旧式（削前之十余格）回灌②之料须报——证此测非陪跑。
"""
import os as _o, sys as _s
_s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__)))
try:
    import _账  # 跑账·自记（工具/跑账.py）
except Exception:
    pass
import io, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, '工具'))
from 硬闸 import 硬项, 硬项之处, 处之印   # noqa: E402


def 旧式(txt):
    """削前之格（逐字抄下作回灌之据）。"""
    body = re.sub(r'^.*?第.+?章[^\n]*\n', '', txt.split('【本章亮点】')[0], count=1, flags=re.S)
    sents = re.split(r'(?<=[。！？…])', txt)
    return {
        '破折': txt.count('—'),
        '五逗句': sum(1 for s in sents if s.count('，') >= 5),
        '章号入正文': len(re.findall(r'(?:[一二三四五六七八九十百零〇]+|\d+)章', body)),
        '禁抖': body.count('抖') + body.count('颤'),
        '叠词粘连': len(re.findall(r'(那包|那个|那块|那道|那把|那面|这个|这块)\1', body)),
    }


须认 = [
    ('半角逗', '他说,好。\n'), ('半角冒', '他说:好。\n'), ('半角分', '又一句;还有下文。\n'),
    ('半角问', '你去哪儿?\n'), ('半角叹', '真的!\n'), ('半角引号', '他说"好"。\n'), ('半角撇', "他说的是'那一样'。\n"),
    ('英文', '他看了一眼OK。\n'),
    ('段间空行病', '第一章　题\n\n真的！\n下一段紧挨着。\n'),
    ('段间空行病', '第一章　题\n\n＊\n下一拍紧挨着分节符。\n'),
]

已去 = [
    ('破折', '他停了——又走。\n'),
    ('五逗句', '他走了，走了，又走，再走，还走，终于停了。\n'),
    ('禁抖', '第一章　题\n\n他的手颤了一下，又抖了一下。\n'),
    ('章号入正文', '第一章　题\n\n第37章那天他没来。\n'),
    ('叠词粘连', '第一章　题\n\n他把那个那个记号又描了一遍。\n'),
]


def _处之对():
    import collections, glob
    坏 = []
    for f in sorted(glob.glob(os.path.join(ROOT, '正文', '*.md'))):
        t = io.open(f, encoding='utf-8').read()
        c = collections.Counter(x[0] for x in 硬项之处(t))
        for k, v in 硬项(t).items():
            if c.get(k, 0) != v:
                坏.append('%s·%s 硬项%d 处%d' % (os.path.basename(f)[:20], k, v, c.get(k, 0)))
    印 = 处之印(硬项之处('第一章　题\n\n他说,好,走。\n'))
    if 印 != ['  白文 L3 半角逗×2：他说,好,走。']:
        坏.append('处之印走样：%s' % 印)
    return 坏


def 跑():
    坏, 旧报 = [], 0
    for 格, s in 须认:
        if not 硬项(s).get(格):
            坏.append('漏认 %s：%s' % (格, s.strip()))
    for 格, s in 已去:
        h = 硬项(s)
        if 格 in h or any(h.values()):
            坏.append('已去之格复报 %s：%s → %s' % (格, s.strip(), {k: v for k, v in h.items() if v}))
        if 旧式(s).get(格):
            旧报 += 1
    if 硬项('他停了——又走。\n').get('段间空行病'):
        坏.append('无章题之单行误报段间空行')
    处坏 = _处之对()
    if 处坏:
        坏.append('★硬项之处 %d 处不对：%s' % (len(处坏), 处坏[0]))
    if 旧报 == 0:
        坏.append('★此测在旧式下亦全过——陪跑之测，不算数。')
    n = len(须认) + len(已去) + 3
    if 坏:
        print('✗ 负测·硬闸 %d/%d' % (n - len(坏), n))
        for x in 坏:
            print('   ⛔ ' + x)
        return 1
    print('✓ 负测·硬闸 %d/%d 全通｜三类九格｜已去五格不复报｜硬项之处逐格同数｜旧式报已去之格 %d 项，故非陪跑' % (n, n, 旧报))
    return 0


if __name__ == '__main__':
    sys.exit(跑())
