#!/usr/bin/env python3
"""W939 全书料（零 token）：全书剧情重构之设计席一档读齐——
①诊：九站之章段与篇幅、核心之词於正文之首见（零 token 实查）；②现行之核：W937 料_核（圣经一、全书之约、覆节五、诸剧情庭之裁）；
③W937 设定升级案全文（取之约 16）；④剧情全图之「一眼」「一页之脊」「开环之账」；⑤原第1—30章之要（书脑）；⑥读者之声之数。
用：python3 设定/_草/W939/全书料.py｜--自测"""
import os, re, sys, importlib.util
根 = os.path.dirname(os.path.abspath(__file__)); 仓 = os.path.abspath(os.path.join(根, '..', '..', '..'))
def 载(名, p):
    s = importlib.util.spec_from_file_location(名, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
切 = 载('切料', os.path.join(仓, '设定/_草/W937/切料.py'))
def 读(p): return open(os.path.join(仓, p), encoding='utf-8').read()
def 汉数(s):
    m = dict(zip('零一二三四五六七八九', range(10))); v = cur = 0
    for c in s:
        if c in m: cur = m[c]
        elif c == '十': v += (cur or 1) * 10; cur = 0
        elif c == '百': v += cur * 100; cur = 0
    return v + cur
def 正文():
    d = {}
    for f in os.listdir(os.path.join(仓, '正文')):
        mm = re.match(r'镇冢秘术_第(.+?)章_', f)
        if mm: d[汉数(mm.group(1))] = 读('正文/' + f)
    return d
def 诊():
    文 = 正文(); 图 = 读('设定/全书记忆/剧情全图.md')
    脊 = [x for x in 图.split('\n') if x.startswith('- **脊**')][0]
    o = ['## 诊（零 token 实查）', '- 正文：%d 章、%d 字' % (len(文), sum(map(len, 文.values()))), '- 九站之章段：']
    for seg in 脊.split('｜'):
        m = re.search(r'(E\d+ [^\s〔]+)[^〔]*?\s(\d+)—(\d+)', seg)
        if m: a, b = int(m.group(2)), int(m.group(3)); o.append('  - %s：第%d—%d章，共 %d 章（%.0f%%）' % (m.group(1), a, b, b - a + 1, (b - a + 1) * 100 / len(文)))
    o.append('- 核心之词於正文之首见（读者何时在页上读到）：')
    for w in ['鼎', '不死药', '长生', '秦始皇', '玄微', '赵阙', '骊山', '九股', '九站', '血图', '古尸', '霍钧', '钥']:
        h = sorted(n for n, t in 文.items() if w in t)
        o.append('  - 「%s」：%s，见於 %d 章' % (w, ('第%d章首见' % h[0]) if h else '正文从未出现', len(h)))
    return '\n'.join(o)
def 节(t, 起, 止):
    a = t.index(起); b = t.index(止, a + 1) if 止 else len(t); return t[a:b]
def 造():
    图 = 读('设定/全书记忆/剧情全图.md')
    读法 = ('## 此程读法（先读）\n'
          '- 本程二稿＝从头到尾重写（作者 1203 令）。骨：世界之机、前史（玄微、赵阙、九鼎、不死药）、人物、主题——见「现行之核」之圣经一与 W937 升级案。\n'
          '- 下文诸剧情庭之裁、「定稿诸句」「一字不动」「守原」「⛔改经就文」「触已裁即弃」俱係一稿之落法，於本程**只作素材、⛔为约**；终局、反派之见面、骊山、长生之真相俱可重造。\n'
          '- 一稿之病（诊）：核心之物⛔上页、谜压末卷、青溪一站 212 章、终局反派只称「那人」——新纲⛔复蹈。\n'
          '- 圣经末节「二稿总裁」：禁词、首现之锁、二线人名零、知情阶梯、⛔说破只身体话、文风之禁，於二稿俱废。')
    o = ['# W939 全书料（全书剧情重构之设计席一档读齐）', 读法, 诊(),
         '## 一稿之核与诸裁（只作素材·⛔为约）', 读('设定/_草/W937/料_核.md').replace('否则攻者直判弃', '（W939 不适用：只作素材）'),
         '## W937 设定升级案（取之约 16·与开篇骨无关者为核；触开篇者可选）', 读('设定/设定升级_W937.md'),
         '## 现书之剧情（剧情全图）', 节(图, '## 一眼', '## ⓪'), 节(图, '## ① 一页之脊', '## ③'),
         '## 读者之声之数', 读('设定/_草/W934/读者之声_数.md'),
         '## 圣经末节·二稿总裁', 读('设定/00_镇冢秘术_唯一总圣经.md').split('## 二稿总裁')[-1]]
    t = '\n\n'.join(o); t = '\n'.join(p for l in t.split('\n') for p in 切.折(l))
    open(os.path.join(根, '全书料.md'), 'w', encoding='utf-8').write(t)
    print('全书料.md %d 字·最长行 %d' % (len(t), max(map(len, t.split('\n')))))
def 自测():
    assert 汉数('五百一十') == 510 and 汉数('三百四十四') == 344 and 汉数('十二') == 12 and 汉数('一') == 1
    print('全书料·自测 1/1（汉数）')
if __name__ == '__main__':
    自测() if sys.argv[1:] == ['--自测'] else 造()
