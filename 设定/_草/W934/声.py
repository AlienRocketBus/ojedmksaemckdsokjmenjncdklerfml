#!/usr/bin/env python3
"""W934 读者之声（零 token）：汇 W930 量具（原稿）、W930 读比（三法）、W932 R1（A1、乙修）诸读席之「最记之句」与「最想跳过之句」与放之页，
按版出——设计席只见句与数（何处留人、何处想跳），⛔见判据与读者之令。用：python3 设定/_草/W934/声.py > 读者之声.md
--数（W934 预审·攻骨之二）：只出数——逐页之续／放与欲之均、何页放下、想跳之处之数——⛔引一句（免把设计席拉回原拍）。
  用：python3 设定/_草/W934/声.py --数 > 设定/_草/W934/读者之声_数.md"""
import sys, json, os, collections
只数 = '--数' in sys.argv[1:]
根 = os.path.dirname(os.path.abspath(__file__)); 草 = os.path.join(根, '..')
def 版(名, rs):
    rs = [r for r in rs if r]
    print('\n## %s（%d 席）' % (名, len(rs)))
    放 = [next((p['page'] for p in r['pages'] if p['go'] == '放'), None) for r in rs]
    print('- 终欲：%s；中途放下：%d 席（页：%s）' % (sorted(r['final_desire'] for r in rs), sum(x is not None for x in 放), [x for x in 放 if x]))
    if 只数:
        页们 = sorted({p['page'] for r in rs for p in r['pages']})
        for pg in 页们:
            ps = [p for r in rs for p in r['pages'] if p['page'] == pg]
            print('  - 第%s页：读至 %d 席｜续 %d｜放 %d｜欲之均 %.1f' % (pg, len(ps), sum(p['go'] == '续' for p in ps), sum(p['go'] == '放' for p in ps),
                  sum(p.get('desire', 0) for p in ps) / len(ps)))
        跳 = collections.Counter(r['weak'][:60] for r in rs if r.get('weak'))
        print('- 想跳过之处：%d 席书之；异处 %d；同处被想跳之数（降序）：%s' % (sum(跳.values()), len(跳), sorted(跳.values(), reverse=True)))
        return
    记 = collections.Counter(p['line'].split('——')[0].strip('“”「」 ') for r in rs for p in r['pages'])
    print('- 最记之句（被引之数）：'); [print('  - %d× %s' % (c, s[:90])) for s, c in 记.most_common(8)]
    跳 = collections.Counter(r['weak'][:60] for r in rs if r.get('weak'))
    print('- 最想跳过之处：'); [print('  - %d× %s' % (c, s)) for s, c in 跳.most_common(8)]
量 = json.load(open(os.path.join(草, 'W930', '量具_结果.json'), encoding='utf-8'))
读 = json.load(open(os.path.join(草, 'W930', '读比_结果.json'), encoding='utf-8'))['果']
r1 = json.load(open(os.path.join(草, 'W932', 'R1_果.json'), encoding='utf-8'))
print('# 读者之声·第1—3章（W930、W932 新读者之实·%s）' % ('只数·⛔引句' if 只数 else '只句与数'))
版('原稿', 量['原'])
for k in ('甲_二_修', '乙_三_修', '丙_二_修'):
    版('W930 %s' % k, 读[k]['读'])
版('W932 A1（精修）', r1['读']['A1'])
版('W932 乙修（现定稿）', r1['读']['候'])
