# -*- coding: utf-8 -*-
"""图六：柏冢，地面上与地底下。上半张按方位（上北下南，不按比例），下半张是地底下的路，只管先后，不管方位。"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import Board, INK, RED, BLUE, PAPER
W, H = 1900, 2180
b = Board(W, H, 10, 0, 0)
G = '#6b5a48'; YW = '#a58a63'; WL = '#5a4534'; GR = '#2e7d4f'
b.text(W / 2, 62, '图六　柏冢 · 地面上与地底下', size=46, anchor='middle', weight='bold', px=True, halo=False)
b.text(W / 2, 108, '第5—8章、第13—27章都照它（上半张上北下南，不按比例；下半张只管先后）', size=26, anchor='middle', fill=G, px=True, halo=False)

# ================= 上半张：地面上 =================
b.rect(3, 13.5, 187, 118, fill='#f6efdf', stroke='#cdbfa5', sw=2, rx=14)
# 梁那边的沟、裂口
b.path([(118, 20), (186, 40), (186, 30), (126, 14.5)], fill='#ddd3bd', stroke='none', close=True)
b.text(133, 21.5, '梁那边的沟：工程队的车停在沟口', size=24, fill=G)
b.circle(141, 27.5, 9, fill='#222'); b.text(143, 28.6, '隔山的裂口（通暗河）', size=23)
# 梁
b.path([(108, 24), (178, 47), (176, 56), (104, 33)], fill='url(#earth)', stroke='#b39f78', sw=1.5, close=True)
b.text(150, 46.6, '一道梁', size=26, fill=G)
# 封土
b.raw('<circle cx="1230" cy="520" r="92" fill="#cdb98f" stroke="#8a744c" stroke-width="3"/><circle cx="1230" cy="520" r="55" fill="none" stroke="#8a744c" stroke-width="1.5"/>')
b.text(123, 51.6, '封土', size=30, anchor='middle', weight='bold'); b.text(123, 55, '底下是雍鼎', size=20, anchor='middle')
# 柏冢沟、沟沿
b.path([(72, 47), (74, 62), (76, 78), (82, 92), (95, 100), (110, 105)], stroke='#7a6748', sw=7)
b.text(57.5, 45.6, '沟沿：爬上来，手机才有信号', size=24, fill=G)
b.text(86, 54.6, '柏冢沟', size=30, fill=G, weight='bold')
# 围挡
b.path([(84, 63), (84, 58), (114, 58), (114, 88), (108, 88)], stroke=WL, sw=9, join='miter')
b.path([(102, 88), (84, 88), (84, 69)], stroke=WL, sw=9, join='miter')
# 方坑、墓道、斜口
b.rect(101, 62, 110, 70.5, fill='#e8f0ea', stroke='#5f8a72', sw=3, dash='10 6'); b.rect(103.2, 64.2, 107.8, 68.3, fill='#7d6a52', stroke='#4a3b29', sw=2)
b.text(105.5, 73, '方坑（罩着大棚）', size=21, anchor='middle')
b.path([(107.8, 64.8), (115.5, 57.2)], stroke='#4a3b29', sw=9, dash='4 8'); b.leader(121, 64.6, 112.6, 60.2, stroke=G); b.text(121.5, 65.3, '墓道：第7章塌死', size=22)
b.circle(92, 65.5, 11, fill='#444'); b.text(92, 69.3, '斜口', size=23, anchor='middle', weight='bold')
b.rect(100, 76, 111, 80, fill='#fff', stroke=INK, sw=2); b.text(105.5, 78.9, '板房（电话）', size=20, anchor='middle', halo=False)
b.rect(87, 76, 96, 80, fill='#fff', stroke=INK, sw=2); b.text(91.5, 78.9, '工棚', size=21, anchor='middle', halo=False)
b.text(99, 84.8, '一圈铁皮围挡', size=21, anchor='middle', fill=G)
# 两个口
b.circle(105, 88, 9, fill='#f4d03f', stroke='#8a6508'); b.leader(121, 90.4, 106.6, 88.5, stroke=G); b.text(121.5, 91.2, '营门：一盏登记灯', size=23)
b.leader(66, 72.4, 83.2, 66, stroke=G); b.text(47.5, 73.6, '缺口（钱满叫豁口）', size=23)
# 沟口
b.text(125, 97.2, '沟口：一间小铺；进沟的车走这儿', size=24, fill=G); b.rect(118.5, 94.4, 122, 97.6, fill='#fff', stroke=INK, sw=2)
b.path([(126, 117.5), (127, 109), (116, 98.5), (106, 91.5)], stroke='#b9a988', sw=16, op=0.7); b.text(130, 113, '来柏冢的路，从南边进沟', size=22, fill=G)
# 村子
for x, y in [(43, 51), (49, 49.5), (55, 52), (41.5, 57.5), (47.5, 57), (43, 64), (49.5, 64.8)]:
    b.rect(x, y, x + 4, y + 3, fill='#e9dcc0', stroke='#8a744c', sw=2)
b.rect(55.5, 57.5, 62, 62, fill='#f3d9b8', stroke=INK, sw=2.5); b.text(58.7, 60.7, '村部', size=22, anchor='middle', halo=False, weight='bold')
b.text(63, 56.8, '房顶上架着喇叭', size=20, fill=G); b.text(40.5, 47.2, '村子', size=30, weight='bold')
# 村后头的沟、王家坬
b.path([(40, 55), (33, 68), (24, 82), (15, 97), (8, 108)], stroke='#ddd3bd', sw=46); b.text(15.5, 66.5, '村后头另一道沟', size=24, fill=G)
b.text(27.4, 88.6, '往西南七八里', size=22, fill=G)
b.circle(16.5, 100, 13, fill='#8a5a2b', stroke='#fff', sw=3); b.text(20, 100.2, '王家坬那孔窑', size=26, weight='bold')
b.text(20, 103.6, '窑在沟坡半腰；上去是崖畔，下去是沟；\n沟尾一眼不上冻的泉；\n另一头还有一孔塌了半边的烂窑', size=21, fill=G)
# 路线
b.path([(105, 89.5), (112, 95), (101, 98.4), (94, 95.6)], stroke=RED, sw=4.5, marker='arR'); b.num(94.5, 92.6, '6')
b.path([(83, 66), (75.4, 66.5), (64, 60.5), (52, 61), (41, 57), (33, 68), (24, 82), (17.6, 97.6)], stroke=RED, sw=4.5, dash='14 8', marker='arR'); b.num(37.5, 61.5, '8')
b.path([(19, 97), (27, 83.5), (36, 72), (62, 77), (77, 72), (83, 67.4), (90.4, 65.6)], stroke=GR, sw=4.5, marker='arK'); b.num(50, 77.6, '13', fill=GR)
# 图例
b.rect(125, 71, 185.5, 87, fill='#fff', stroke='#cdbfa5', sw=1.5, rx=8)
b.text(127, 74.8, '红线 6：第6章夜里，出营门，小铺关着，往沟沿', size=21, halo=False); b.text(127, 77.6, '　　　　上爬，差十来步叫手电拦回来', size=21, halo=False)
b.text(127, 80.6, '虚线 8：第8章，从缺口出来，一路到王家坬', size=21, halo=False)
b.text(127, 83.6, '绿线 13：第13章，四个人从缺口进，下斜口', size=21, halo=False)
b.text(127, 86.1, '（出墓那一回走裂口，翻梁回王家坬，第26章）', size=20, halo=False, fill=G)
# 指北针
cx, cy = 250, 250
b.raw(f'<circle cx="{cx}" cy="{cy}" r="58" fill="#fff" stroke="{INK}" stroke-width="2.5"/><path d="M{cx},{cy-50} L{cx+15},{cy+8} L{cx},{cy-4} L{cx-15},{cy+8} Z" fill="{RED}"/><path d="M{cx},{cy+50} L{cx+15},{cy-8} L{cx},{cy+4} L{cx-15},{cy-8} Z" fill="#bbb"/>')
for t, x, y in [('北', cx, cy - 68), ('南', cx, cy + 92), ('西', cx - 84, cy + 9), ('东', cx + 84, cy + 9)]: b.text(x, y, t, size=26, anchor='middle', px=True)

# ================= 下半张：地底下 =================
b.rect(3, 122, 187, 214, fill='#f1efe8', stroke='#cdbfa5', sw=2, rx=14)
b.text(6, 127.2, '地底下的路（从左往右走，是往上游走；水从右往左流）', size=28, weight='bold')
RV = '#bcd3e6'
b.path([(40, 151), (60, 153), (72, 160), (92, 160), (110, 156), (132, 155)], stroke=RV, sw=34)          # 主河
b.path([(132, 155), (146, 147), (166, 143), (185, 141)], stroke=RV, sw=34)                                # 宽的一岔
b.path([(132, 155), (140, 164), (147, 172)], stroke=RV, sw=20)                                           # 窄的一岔
b.path([(64, 156.4), (56, 153.2)], stroke=BLUE, sw=3, marker='arB'); b.text(52, 158, '水流', size=20, fill=BLUE)
def box(x, y, w, t, fill='#fff', h=5, size=22): b.rect(x, y, x + w, y + h, fill=fill, stroke=INK, sw=2.5, rx=6); b.text(x + w / 2, y + h / 2 + 0.8, t, size=size, anchor='middle', halo=False)
box(6, 134, 15, '方坑墓道', '#ddd'); b.text(6, 142, '第7章塌死', size=19, fill=G)
box(6, 146, 15, '斜口'); b.text(6, 154, '第14章洞口塌断', size=19, fill=G)
b.path([(21, 148.5), (27, 145)], sw=3); b.path([(21, 137), (27, 141)], sw=3, dash='6 6')
b.rect(27, 138, 30, 149, fill=WL); b.text(28.5, 136.6, '石门', size=25, anchor='middle', weight='bold')
b.path([(30, 144), (40, 149)], sw=4, dash='3 7'); b.text(31, 141.6, '下行的道，墙上零散的人名', size=20, fill=G)
b.path([(40, 147.5), (57, 149.4)], sw=5, stroke='#8a744c'); b.text(43, 146, '高岸', size=21, fill=G)
b.circle(60, 150.4, 9, fill=RED); b.leader(60.5, 140.5, 60, 149.6, stroke=RED); b.text(56, 139.6, '叫水掏空的一截（第16章踩塌）', size=20, fill=RED)
b.text(66.5, 151.2, '拐弯，岸矮下来', size=20, fill=G)
b.rect(75, 155.5, 95, 164.5, fill='#4a4a4a', op=0.82, rx=6); b.text(85, 159.4, '灭灯的那一段', size=24, anchor='middle', fill='#fff', halo=False, weight='bold'); b.text(85, 162.6, '矮岩檐，六十来步', size=20, anchor='middle', fill='#fff', halo=False)
b.text(75, 168.6, '工程队站在上游那一头的檐口放灯\n验气，从来不进檐底', size=20, fill=G)
for i in range(6): b.rect(98.6 + i * 2.1, 150.8, 100 + i * 2.1, 152.2, fill='#a5824e', stroke=INK, sw=1.5)
b.text(98.4, 149.6, '河滩：六个土包', size=22)
box(116, 146.6, 12, '料间', '#f3d9b8'); b.text(116, 145.6, '第18章', size=19, fill=G)
b.text(133.5, 160.6, '河分两岔', size=21, fill=BLUE)
b.rect(143, 174, 146, 188, fill=WL); b.text(141.6, 180, '匠名墙', size=25, anchor='end', weight='bold'); b.text(141.6, 183.2, '第19、20章', size=20, anchor='end', fill=G)
b.path([(146.5, 185), (154, 188)], stroke=RED, sw=5); b.text(128, 192.2, '墙边一道窄缝，\n侧着身子挤（第21章）', size=20, fill=RED)
b.raw('<ellipse cx="1650" cy="1880" rx="110" ry="80" fill="#fff" stroke="#2b2118" stroke-width="3"/>')
b.circle(165, 188, 26, fill='#5d7a5a', stroke=INK, sw=3); b.text(165, 193.6, '雍鼎', size=24, anchor='middle', weight='bold'); b.text(165, 183.2, '鼎室', size=24, anchor='middle', weight='bold')
b.rect(163, 178.4, 167, 180.6, fill='#fff', stroke=WL, sw=3); b.text(168, 180.6, '拱门', size=20)
b.rect(151, 154, 181, 177.5, stroke='#8a744c', sw=3, dash='10 7', rx=10); b.text(153, 158, '厅堂（第23章）', size=24, weight='bold')
b.line(153, 170.6, 179, 170.6, stroke='#fff', sw=9); b.line(153, 170.6, 179, 170.6, stroke='#999', sw=2, dash='6 5'); b.text(153, 169.2, '白灰线：离拱门十来步', size=20, fill=G)
b.path([(166, 145), (166, 154)], stroke=BLUE, sw=4, marker='arB'); b.text(168, 151.6, '工程队从这儿来', size=20, fill=BLUE)
b.text(171, 137.6, '往裂口 →', size=23, weight='bold')
b.text(6, 199, '四个人：斜口 → 石门 → 灭灯的那一段 → 河滩 → 料间 → 窄的一岔 → 匠名墙 → 窄缝 → 鼎室。', size=23)
b.text(6, 203.4, '工程队：裂口 → 宽的一岔 → 厅堂，或 → 料间、河滩。他们不走石门，也不走灭灯的那一段。', size=23)
b.text(6, 207.8, '出墓：鼎室 → 拱门 → 厅堂 → 宽的一岔 → 裂口（第26章）。', size=23)
b.text(6, 212, '第22章钱满回料间要水：窄缝 → 匠名墙 → 窄的一岔 → 料间，不用过灭灯的那一段。', size=23)
os.makedirs(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out'), exist_ok=True)
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out', '图六_柏冢_地面与地底.svg'), 'w', encoding='utf-8').write(b.svg()); print('fig6 ok')
