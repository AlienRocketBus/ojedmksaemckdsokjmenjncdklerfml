# -*- coding: utf-8 -*-
"""图一：苏家老宅与地窖·俯视图（上北下南）。米制坐标：x 向东，y 向南，原点在房子西北外角。"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from svgkit import Board, INK, RED, BLUE, PAPER
from 坐标 import *

W, H, S, OX, OY = 1780, 1850, 110, 250, 610
b = Board(W, H, S, OX, OY)
WALL = '#5a4534'
FLOOR = '#f6efdf'
T = TREAD

# ---------- 标题 ----------
b.text(W / 2, 62, '图一　苏家老宅与地窖 · 俯视图', size=46, anchor='middle', weight='bold', px=True, halo=False)
b.text(W / 2, 112, '第1章《不死药》方位示意（上北下南，非精确比例）', size=27, anchor='middle', fill='#6b5a48', px=True, halo=False)

# ---------- 屋后土塄 ----------
b.rect(BANK[0], BANK[2], BANK[1], BANK[3], fill='url(#earth)', stroke='#b39f78', sw=1.5)
b.text(-0.35, -1.92, '屋后：一人多高的土塄（实土）', size=25, fill='#6b5a48')
# ---------- 后院：西边到土塄，北边一道土墙，没有门；靠沟塌矮了一段 ----------
YW = '#a58a63'
b.rect(YARD[0], YARD[1], EASTCUT, 0, fill='#f3ecdb', stroke='none')
b.rect(YARD[0], YARD[1], YARD[0] + 0.18, BANK[2], fill=YW)
b.rect(YARD[0], YARD[1] - 0.18, LOW[0], YARD[1], fill=YW)
b.rect(LOW[1], YARD[1] - 0.18, EASTCUT, YARD[1], fill=YW)
b.line(LOW[0], YARD[1] - 0.09, LOW[1], YARD[1] - 0.09, stroke=YW, sw=6, cap='butt', dash='5 7')
b.text(5.75, -2.52, '后院：一圈土墙，没有门', size=25, fill='#6b5a48')
b.text(5.75, -2.2, '（梯道在它底下）', size=22, fill='#6b5a48')
b.text(8.95, -2.6, '这一段塌矮了，翻得过去', size=22, fill='#6b5a48')
b.text((LOW[0] + LOW[1]) / 2, YARD[1] - 0.55, '↑ 后沟', size=30, anchor='middle', fill='#6b5a48', weight='bold')

# ---------- 屋内地面 ----------
b.rect(WEST[0], 0.4, WEST[1], 5.4, fill=FLOOR)
b.rect(HALL[0], 0.4, HALL[1], 5.4, fill=FLOOR)
b.rect(PART_E[1], 0.4, EASTCUT, 5.4, fill=FLOOR)

# ---------- 地下：门后土台、梯道、入口、土窖（淡蓝底）----------
UG = 'rgba(31,95,168,0.13)'
under = [(DOOR[0], LAND_N), (ENT[1], LAND_N), (ENT[1], 0.3), (PIT[1], 0.3), (PIT[1], PIT_Y[1]), (PIT[0], PIT_Y[1]), (PIT[0], 0.3),
         (XE, 0.3), (XE, STAIR_Y[1]), (XS, STAIR_Y[1]), (XS, 0.0), (DOOR[0], 0.0)]
b.path(under, fill=UG, stroke='none', close=True)
# 台阶踏步线
for i in range(1, 28):
    x = XS + i * T
    b.line(x, -0.95, x, -0.15, stroke=BLUE, sw=1.4, op=0.75)
# 第十五节（塌了半边）
x15 = XS + 14 * T
b.rect(x15, -0.55, x15 + T, -0.15, fill=RED, op=0.85)

# ---------- 地下：先人的黑漆棺材（在爷爷棺材正下方，画在下层）----------
b.rect(BLK[0], 1.45, BLK[1], 2.15, fill='rgba(20,20,20,0.30)', stroke='none')

# ---------- 墙 ----------
def wall(x0, y0, x1, y1): b.rect(x0, y0, x1, y1, fill=WALL)
wall(0, 0, DOOR[0], 0.4); wall(DOOR[1], 0, BDOOR[0], 0.4); wall(BDOOR[1], 0, EASTCUT, 0.4)     # 北墙（后墙），留出暗门、后门
wall(0, 0, 0.4, 5.8)                                            # 西山墙
wall(0, 5.4, HDOOR[0], 5.8); wall(HDOOR[1], 5.4, EASTCUT, 5.8)           # 南墙，留出堂屋门
wall(PART_W[0], 0.4, PART_W[1], 2.6); wall(PART_W[0], 3.5, PART_W[1], 5.4)             # 西隔墙，留出西间的门
wall(PART_E[0], 0.4, PART_E[1], 2.6); wall(PART_E[0], 3.5, PART_E[1], 5.4)             # 东隔墙
# 东间截断的折线
zz = [(EASTCUT, -3.3), (EASTCUT + 0.12, -2.6), (EASTCUT - 0.12, -1.8), (EASTCUT + 0.12, -1.0), (EASTCUT - 0.12, -0.2), (EASTCUT + 0.12, 0.6), (EASTCUT - 0.12, 1.4), (EASTCUT + 0.12, 2.2), (EASTCUT - 0.12, 3.0),
      (EASTCUT + 0.12, 3.8), (EASTCUT - 0.12, 4.6), (EASTCUT + 0.12, 5.3), (EASTCUT, 5.9)]
b.path(zz, stroke='#8a7a66', sw=2.5)

# ---------- 暗门（门扇贴着墙的外皮，外头糊一层黄泥；推开以后往里转）----------
b.rect(DOOR[0], 0.0, DOOR[1], 0.4, fill='#e9dcc0', stroke=WALL, sw=1.5)                      # 门洞（穿过后墙）
b.line(DOOR[0], 0.38, DOOR[1], 0.38, stroke='#c9a767', sw=6, cap='butt', dash='7 5')          # 关着的时候门扇在这一线，跟墙面一般平
b.line(DOOR[0] + 0.04, 0.36, DOOR[0] + 0.10, -0.42, stroke='#7a5a2e', sw=7)                   # 推开以后：左边（西）是轴，右边往里（北）转
b.raw(f'<path d="M{b.X(DOOR[1])},{b.Y(0.38)} A{0.8 * S},{0.8 * S} 0 0 0 {b.X(DOOR[0] + 0.10)},{b.Y(-0.42)}" fill="none" stroke="#7a5a2e" stroke-width="2" stroke-dasharray="6 6"/>')
# 钥匙（左）与铜轮（右，紧挨着门缝）
b.circle(KEY[0], 0.4, 9, fill='#b03a2e', stroke='#fff', sw=2)
b.circle(WHEEL[0], 0.4, 9, fill='#b8860b', stroke='#fff', sw=2)
# 门后土壁上的空钉
b.circle(1.6, LAND_N, 6, fill='#444')

# ---------- 地下轮廓（蓝色虚线，画在墙上面）----------
b.path(under, stroke=BLUE, sw=3.2, dash='12 8', close=True)

# ---------- 西间陈设 ----------
b.rect(PILE[0], 0.4, GAP[0], 1.45, fill='url(#wood)', stroke='#7a5a2e', sw=2)      # 柴垛（西半）
b.rect(GAP[1], 0.4, PILE[1], 1.45, fill='url(#wood)', stroke='#7a5a2e', sw=2)       # 柴垛（东半）
for (cx, cy, rot) in LOGS:  # 扒下来的几捆柴
    x, y = b.X(cx), b.Y(cy)
    b.raw(f'<rect x="{x - 42}" y="{y - 13}" width="84" height="26" rx="6" fill="url(#wood)" stroke="#7a5a2e" stroke-width="2" transform="rotate({rot} {x} {y})"/>')
# 二八大杠（靠西山墙）
b.line(0.62, 3.0, 0.62, 4.7, stroke='#444', sw=6)
b.line(0.5, 3.2, 0.78, 3.2, stroke='#444', sw=5)
b.circle(0.62, 3.0, 9, fill='none', stroke='#444', sw=3); b.circle(0.62, 4.7, 9, fill='none', stroke='#444', sw=3)
# 农具
b.line(1.25, 4.6, 1.25, 5.25, stroke='#6b4a2a', sw=5); b.line(1.5, 4.6, 1.5, 5.25, stroke='#6b4a2a', sw=5)
b.circle(1.95, 5.0, 15, fill='none', stroke='#8a6a3a', sw=4); b.circle(1.95, 5.0, 8, fill='none', stroke='#8a6a3a', sw=3)

# ---------- 堂屋（灵堂）陈设 ----------
b.rect(COF[0], 1.45, COF[1], 2.15, fill='#a8733a', stroke='#4a2f14', sw=3, rx=6)            # 爷爷的柏木棺材
b.rect(BLK[0], 1.45, BLK[1], 2.15, stroke='#111', sw=2.6, dash='9 6')                        # 地下棺材的轮廓（虚线）
b.rect(TABLE[0], TABLE[2], TABLE[1], TABLE[3], fill='#c79a5e', stroke='#6b4a2a', sw=2.5)     # 供桌
b.rect(CX - 0.16, 2.37, CX + 0.16, 2.5, fill='#fff', stroke='#111', sw=4)                    # 遗像
b.circle(CX - 0.42, 2.6, 7, fill='#fff', stroke='#c0392b', sw=3); b.circle(CX + 0.42, 2.6, 7, fill='#fff', stroke='#c0392b', sw=3)  # 两根白蜡
b.rect(MAT[0], MAT[2], MAT[1], MAT[3], fill='url(#straw)', stroke='#8f7a35', sw=2.5, rx=5)   # 草垫子
b.circle(FIRE[0], FIRE[1], 20, fill='#5a4a40', stroke='#2b2118', sw=2); b.circle(FIRE[0], FIRE[1], 9, fill='#d35400')   # 火盆（在草垫子西边）
b.rect(5.38, 3.98, 6.22, 4.1, fill='#b98a4d', stroke='#6b4a2a', sw=1.5, rx=3)   # 条凳
b.rect(5.12, 3.62, 5.24, 4.2, fill='#b98a4d', stroke='#6b4a2a', sw=1.5, rx=3)   # 条凳
# 堂屋门：两扇，带上了，当中留着两指宽的一道缝
b.line(HDOOR[0], 5.6, CX - 0.04, 5.6, stroke='#7a5a2e', sw=7, cap='butt')
b.line(HDOOR[1], 5.6, CX + 0.04, 5.57, stroke='#7a5a2e', sw=7, cap='butt')
# 后门：关着，从里头闩
b.rect(BDOOR[0], 0, BDOOR[1], 0.4, fill='#f3ecdb', stroke=WALL, sw=1.5)
b.line(BDOOR[0], 0.3, BDOOR[1], 0.3, stroke='#7a5a2e', sw=8, cap='butt')
b.line(BDOOR[0] - 0.12, 0.43, BDOOR[1] + 0.06, 0.43, stroke='#3a2a18', sw=5, cap='butt')
# 从门缝漏进屋的那一道灯光（灵棚的灯泡在门外正南）
b.line(CX, 5.42, CX, 4.2, stroke='#e6b422', sw=5, cap='butt', op=0.9)
# 西间的门、东间的门（开着）。西间的门轴在南边：这样站在暗门跟前回头，才隔着门洞望得见堂屋砖地上那道灯光
b.line(4.65, 3.5, 4.05, 4.08, stroke='#7a5a2e', sw=6)
b.line(9.35, 2.6, 9.9, 3.05, stroke='#7a5a2e', sw=6)
# 站在暗门跟前回头看出去的视线
b.line(1.65, 0.95, CX - 0.04, 4.75, stroke='#8a6508', sw=1.8, dash='3 7')
# 东间：炕
b.rect(9.55, 0.55, EASTCUT - 0.15, 2.1, fill='#eadcc0', stroke='#a8926b', sw=2)

# ---------- 院子：灵棚 ----------
b.rect(SHED[0], SHED[2], SHED[1], SHED[3], stroke='#8a7a66', sw=2.5, dash='10 7')
b.circle(BULB[0], BULB[1], 11, fill='#f4d03f', stroke='#b7950b', sw=2)
import random
random.seed(7)
for _ in range(70):
    x, y = random.uniform(-0.3, EASTCUT), random.uniform(5.95, 8.75)
    b.circle(x, y, 2.6, fill='#b9c4cf')

# ---------- 这一夜走的路（红线）----------
route = [(CX, 3.3), (6.35, 3.1), (5.05, 3.05), (4.1, 2.95), (1.75, 1.75), (1.6, 0.45), (1.6, -0.55), (7.65, -0.55), (7.65, 0.45), (7.15, 1.28)]
b.path(route, stroke=RED, sw=5, marker='arR')
b.num(CX, 3.32, '1')
b.num(5.8, 3.06, '2')
b.num(4.75, 3.03, '3')
b.num(1.66, 1.2, '4')
b.num(1.62, -0.55, '5')
b.num(4.2, -0.55, '6')
b.num(7.65, -0.55, '7')
b.num(7.42, 0.85, '8')

# ---------- 房间名 ----------
b.text(2.95, 3.6, '西间', size=38, anchor='middle', weight='bold')
b.text(2.8, 4.0, '堆柴火、放农具', size=24, anchor='middle', fill='#6b5a48')
b.text(8.1, 5.16, '堂屋（灵堂）', size=36, anchor='middle', weight='bold')
b.text(10.55, 3.6, '东间', size=38, anchor='middle', weight='bold')
b.text(10.5, 1.42, '爷爷的炕', size=24, anchor='middle', fill='#6b5a48')
b.text(CX, 8.05, '灵棚（吊着一只大灯泡，白亮亮的）', size=25, anchor='middle', fill='#6b5a48')
b.text(1.6, 7.2, '院子（落着雪）', size=27, anchor='middle', fill='#6b5a48')
b.text(10.3, 8.3, '↓ 往南：东厦房、院门', size=24, anchor='middle', fill='#6b5a48')
b.text(1.6, 8.3, '↓ 往南：西厦房、茅房', size=24, anchor='middle', fill='#6b5a48')

# ---------- 物件标注 ----------
b.text(CX, 1.89, '爷爷的柏木棺材', size=25, anchor='middle', fill='#fff', halo=False, weight='bold')
b.text(5.35, 0.74, '地窖在灵堂正底下：\n先人的黑漆棺材，\n正对着上头这一口', size=22, fill=BLUE)
b.text(6.15, 2.7, '供桌', size=23, anchor='middle')
b.text(7.63, 2.7, '遗像、白蜡', size=21)
b.text(7.56, 3.28, '草垫子：我跪了\n三天，脸朝北', size=22)
b.text(5.0, 4.72, '火盆和条凳：头两夜\n老汉们围着打牌', size=21)
b.text(CX, 6.05, '堂屋门（两扇）：带上了，当中留着两指宽的缝', size=23, anchor='middle')
b.text(CX + 0.14, 4.3, '门缝漏进来的灯光\n（从暗门回头望得见）', size=20, fill='#8a6508')
b.text(0.52, 2.72, '二八大杠', size=22)
b.text(2.25, 5.08, '锄头、镢头、井绳', size=22)
b.text(0.5, 1.75, '柴垛', size=23)
b.text(2.5, 1.75, '柴垛', size=23)
b.text(0.5, 2.3, '扒下来的柴', size=22)
# 暗门标注（放到左边空白处）
b.text(-2.1, 0.32, '暗门（糊着黄泥）\n红点：钥匙，在左\n黄点：铜轮，在右\n细部见图三', size=23)
b.leader(-0.25, 0.42, 0.94, 0.4, stroke='#555')
b.text(-2.1, -1.05, '门后一步：迎面\n是土墙，墙上\n一枚空钉', size=23)
b.leader(-0.6, -0.95, 1.54, -0.95, stroke='#555')
b.text(2.2, -1.2, '二十七节土台阶（朝东、往下）', size=24, fill=BLUE)
b.text(5.95, -1.2, '红块：第十五节塌了半边', size=22, fill=RED)
b.leader(5.92, -1.25, 4.8, -0.5, stroke=RED)
b.text(8.15, -0.92, '梯底：往右（南）\n一拐就是地窖', size=24, fill=BLUE)
b.text(9.05, -0.14, '后门：从里头闩', size=22)

# ---------- 指北针 ----------
cx, cy = 1655, 330
b.raw(f'<circle cx="{cx}" cy="{cy}" r="58" fill="#fff" stroke="{INK}" stroke-width="2.5"/>'
      f'<path d="M{cx},{cy - 50} L{cx + 15},{cy + 8} L{cx},{cy - 4} L{cx - 15},{cy + 8} Z" fill="{RED}"/>'
      f'<path d="M{cx},{cy + 50} L{cx + 15},{cy - 8} L{cx},{cy + 4} L{cx - 15},{cy - 8} Z" fill="#bbb"/>')
b.text(cx, cy - 68, '北', size=30, anchor='middle', weight='bold', px=True)
b.text(cx, cy + 96, '南', size=24, anchor='middle', px=True)
b.text(cx - 84, cy + 9, '西', size=24, anchor='middle', px=True)
b.text(cx + 84, cy + 9, '东', size=24, anchor='middle', px=True)
b.text(1545, 910, '东边隔壁 →\n那座黑着的院子\n（独眼的那一家）', size=23, fill='#6b5a48', px=True)

# ---------- 下方：路线说明与图例 ----------
y0 = 1625
b.raw(f'<rect x="40" y="{y0 - 45}" width="{W - 80}" height="250" rx="14" fill="#fff" stroke="#cdbfa5" stroke-width="2"/>')
b.text(70, y0, '这一夜我走的路（红线）', size=28, weight='bold', px=True, halo=False)
steps = ['① 草垫子：跪着，面前是供桌和棺材，背后是门，左手边是西', '② 绕过火盆，往西走到第三步：玉烫了',
         '③ 西间门口', '④ 柴垛缺口后头的墙：左钥匙、右铜轮，当中是门',
         '⑤ 门后一步的土台', '⑥ 二十七节台阶，一直往东、往下',
         '⑦ 梯底，往右（南）一拐', '⑧ 黑漆棺材跟前：正在灵堂底下']
for i, t in enumerate(steps):
    col, row = i % 2, i // 2
    b.text(70 + col * 800, y0 + 46 + row * 40, t, size=24, px=True, halo=False)
b.raw(f'<line x1="900" y1="{y0 - 12}" x2="980" y2="{y0 - 12}" stroke="{BLUE}" stroke-width="3.2" stroke-dasharray="12 8"/>')
b.text(992, y0 - 3, '蓝色虚线：地面以下', size=24, fill=BLUE, px=True, halo=False)
b.raw(f'<rect x="1270" y="{y0 - 26}" width="46" height="26" fill="{WALL}"/>')
b.text(1328, y0 - 3, '深色：墙', size=24, px=True, halo=False)

open(os.path.join(os.path.dirname(__file__), 'out', '图一_老宅与地窖_俯视图.svg'), 'w', encoding='utf-8').write(b.svg())
print('fig1 ok')
