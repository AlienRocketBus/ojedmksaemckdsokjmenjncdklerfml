# -*- coding: utf-8 -*-
"""图二：剖面图（人站在院子里朝北看；左西右东）。x 与图一对齐；纵向 z：地面为 0，往下为负。"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from svgkit import Board, INK, RED, BLUE, PAPER

W, H, S, OX, OY = 1700, 1500, 110, 250, 560
b = Board(W, H, S, OX, OY)
b.defs.append('<pattern id="soil" width="22" height="22" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="22" height="22" fill="#ecdfc4"/><line x1="0" y1="0" x2="0" y2="22" stroke="#d9c7a2" stroke-width="3"/></pattern>'
              '<pattern id="tile" width="26" height="14" patternUnits="userSpaceOnUse"><rect width="26" height="14" fill="#8d7b68"/><path d="M0,14 Q13,2 26,14" fill="none" stroke="#6f5f4f" stroke-width="2"/></pattern>')
WALL = '#5a4534'; ROOM = '#f8f2e4'
R_ = 5.6 / 27          # 每节台阶的高
T = 0.1463             # 每节台阶的进深
XS, XE = 2.65, 6.60
EASTCUT = 11.0
def z(v): return -v    # 画板 y 向下，这里把高度翻过来

b.text(W / 2, 62, '图二　剖面图：站在院子里朝北看', size=46, anchor='middle', weight='bold', px=True, halo=False)
b.text(W / 2, 112, '左手是西，右手是东；地面以下是黄土（非精确比例）', size=27, anchor='middle', fill='#6b5a48', px=True, halo=False)

# ---------- 黄土 ----------
b.rect(-2.2, z(0), 13.2, z(-6.15), fill='url(#soil)')
# ---------- 房子 ----------
b.rect(0.4, z(2.8), 4.0, z(0), fill=ROOM); b.rect(4.3, z(2.8), 8.5, z(0), fill=ROOM); b.rect(8.8, z(2.8), EASTCUT, z(0), fill=ROOM)
for x0, x1 in [(0, 0.4), (4.0, 4.3), (8.5, 8.8)]:
    b.rect(x0, z(2.8), x1, z(0), fill=WALL)
b.rect(-0.35, z(3.5), EASTCUT, z(2.8), fill='url(#tile)', stroke='#5f5043', sw=2)
zz = [(EASTCUT, z(3.6)), (EASTCUT + 0.12, z(3.0)), (EASTCUT - 0.12, z(2.3)), (EASTCUT + 0.12, z(1.6)), (EASTCUT - 0.12, z(0.9)), (EASTCUT + 0.12, z(0.3)), (EASTCUT, z(-0.1))]
b.path(zz, stroke='#8a7a66', sw=2.5)

# ---------- 梯道（在地面以下的那一段）----------
steps = [(XS, z(0))]
for i in range(1, 28):
    steps.append((XS + (i - 1) * T, z(-i * R_)))
    steps.append((XS + i * T, z(-i * R_)))
x_top = XS + (1.9 / R_) * T            # 梯道顶线与地面相交处
void = steps + [(XE, z(-5.6 + 1.85)), (x_top, z(0))]
b.path(void, fill='#fdf9ee', stroke=BLUE, sw=2.2, dash='10 7', close=True)
b.path(steps, stroke=BLUE, sw=3.4, join='miter')
# 第十五节
b.line(XS + 14 * T, z(-15 * R_), XS + 15 * T, z(-15 * R_), stroke=RED, sw=9, cap='butt')

# ---------- 土窖 ----------
b.rect(4.7, z(-3.7), 8.2, z(-5.6), fill='#fdf9ee', stroke=BLUE, sw=3.6)
# 窖北壁上的入口（梯底）
b.rect(6.6, z(-3.8), 7.4, z(-5.6), fill='#e4d9bf', stroke='#8a7a66', sw=2, dash='7 5')
# 梯道在窖后头的那一段（淡虚线）
hid = [p for p in steps if p[0] >= 4.7]
b.path(hid, stroke=BLUE, sw=2.2, dash='5 6', op=0.45, join='miter')

# ---------- 地面线 ----------
b.line(-2.2, z(0), 13.2, z(0), stroke='#3b2c20', sw=5, cap='butt')

# ---------- 西间后墙上的东西 ----------
b.rect(0.55, z(0.9), 1.5, z(0), fill='url(#wood)', stroke='#7a5a2e', sw=2)
b.rect(2.9, z(0.9), 3.9, z(0), fill='url(#wood)', stroke='#7a5a2e', sw=2)
for cx in (1.72, 2.25, 2.72):
    b.rect(cx - 0.2, z(0.2), cx + 0.2, z(0), fill='url(#wood)', stroke='#7a5a2e', sw=2, rx=8)
b.rect(1.75, z(1.9), 2.65, z(0), fill='#dcc79c', stroke='#7a5a2e', sw=2.5, dash='9 6')
b.line(2.65, z(2.0), 2.65, z(0), stroke='#2b2118', sw=3.5)
b.circle(1.58, z(1.3), 9, fill='#b03a2e', stroke='#fff', sw=2)
b.circle(2.82, z(1.3), 9, fill='#b8860b', stroke='#fff', sw=2)

# ---------- 堂屋：爷爷的棺材 ----------
b.rect(5.6, z(0.35), 5.8, z(0), fill='#6b4a2a'); b.rect(7.0, z(0.35), 7.2, z(0), fill='#6b4a2a')
b.rect(5.35, z(1.0), 7.45, z(0.35), fill='#a8733a', stroke='#4a2f14', sw=3, rx=6)
b.rect(5.95, z(0.08), 6.85, z(0), fill='url(#straw)', stroke='#8f7a35', sw=2)
# ---------- 东间：炕 ----------
b.rect(8.95, z(0.6), EASTCUT - 0.15, z(0), fill='#eadcc0', stroke='#a8926b', sw=2)

# ---------- 地下：先人的黑漆棺材 ----------
b.rect(5.3, z(-4.75), 7.5, z(-5.6), fill='#1c1c1c', stroke='#000', sw=3)
b.rect(5.4, z(-4.86), 7.4, z(-5.5), fill='#3b3b3b', rx=6)
b.rect(5.5, z(-5.02), 6.95, z(-5.3), fill='#26221f', stroke='#8a7a66', sw=1.5, rx=10)   # 身子（秦衣）；头在东
b.circle(7.12, z(-5.16), 15, fill='#e8d3b0', stroke='#8a7a66', sw=1.5)                    # 头（东头）
b.circle(7.12, z(-5.07), 3.2, fill='#111')                                               # 睁着的眼
# 视线：从底下那双眼睛直直望到上头
b.line(7.12, z(-4.7), 7.12, z(0.28), stroke='#7a1f1f', sw=2.6, dash='4 8', marker='arK')
# 一丈多厚的土
b.line(7.95, z(-0.08), 7.95, z(-3.62), stroke=INK, sw=2.2, marker='arK')
b.line(7.95, z(-3.62), 7.95, z(-0.08), stroke=INK, sw=2.2, marker='arK')

# ---------- 字 ----------
b.text(2.2, z(2.3), '西间', size=36, anchor='middle', weight='bold')
b.text(6.4, z(2.3), '堂屋（灵堂）', size=36, anchor='middle', weight='bold')
b.text(9.9, z(2.3), '东间', size=36, anchor='middle', weight='bold')
b.text(9.9, z(0.2), '爷爷的炕', size=23, anchor='middle', fill='#6b5a48')
b.text(6.4, z(0.58), '爷爷的柏木棺材', size=25, anchor='middle', fill='#fff', halo=False, weight='bold')
b.text(4.38, z(1.72), '草垫子（在棺材前头）：\n我跪了三天的地方', size=22)
b.path([(5.15, z(1.22)), (5.15, z(0.04)), (5.93, z(0.04))], stroke=INK, sw=1.6)
b.circle(5.93, z(0.04), 4, fill=INK)
b.text(2.2, z(1.05), '暗门', size=26, anchor='middle', weight='bold')
b.text(2.2, z(0.66), '在后墙上', size=20, anchor='middle')
b.text(0.55, z(1.55), '钥匙', size=22, fill='#b03a2e')
b.text(3.0, z(1.55), '铜轮', size=22, fill='#8a6508')
b.text(0.75, z(0.38), '柴垛', size=22, halo=True)
b.text(3.15, z(0.38), '柴垛', size=22, halo=True)
b.text(-2.05, z(0.18), '地面', size=26, weight='bold')
b.text(-1.9, z(-4.6), '黄土', size=40, fill='#b9a57c', weight='bold', halo=False)

b.text(-1.95, z(-1.35), '二十七节土台阶：\n从暗门起，贴着后墙根，\n朝东斜着往下', size=24, fill=BLUE)
b.leader(1.55, z(-1.75), 3.55, z(-1.3), stroke=BLUE)
b.text(0.3, z(-3.35), '第十五节：塌了半边', size=23, fill=RED)
b.leader(2.55, z(-3.28), 4.72, z(-3.1), stroke=RED)
b.text(7.5, z(-4.12), '土窖', size=30, fill=BLUE, weight='bold')
b.text(8.45, z(-4.2), '梯底的入口\n（开在窖的北壁上，\n画成了浅色的一块）', size=22, fill=BLUE)
b.leader(8.42, z(-4.3), 7.3, z(-4.3), stroke=BLUE)
b.text(8.45, z(-5.2), '先人的黑漆棺材（没有盖）：\n他仰面躺着，睁着眼', size=22)
b.leader(8.42, z(-5.25), 7.5, z(-5.25))
b.text(7.0, z(-1.05), '底下这一双眼睛，\n一直望着头顶', size=23, fill='#7a1f1f', anchor='end')
b.text(8.1, z(-1.75), '隔着一丈多\n厚的土', size=23)
b.text(8.45, z(-3.0), '上头一口棺材，底下一口棺材，\n上下正对着', size=23, fill='#6b5a48')

# ---------- 下方说明 ----------
y0 = 1300
b.raw(f'<rect x="40" y="{y0 - 48}" width="{W - 80}" height="215" rx="14" fill="#fff" stroke="#cdbfa5" stroke-width="2"/>')
b.text(70, y0, '怎么看这张图', size=28, weight='bold', px=True, halo=False)
for i, t in enumerate(['· 门在西间的后墙上。推开门，台阶贴着后墙根一路往东、往下，一共二十七节。',
                       '· 走到底，往右（南）一拐就进了土窖，人已经在堂屋（灵堂）的正下方。',
                       '· 所以这三天三夜，我一直就跪在这个地洞的顶上：上头是爷爷，底下是那个睁着眼的人。']):
    b.text(70, y0 + 46 + i * 42, t, size=25, px=True, halo=False)

open(os.path.join(os.path.dirname(__file__), 'out', '图二_老宅与地窖_剖面图.svg'), 'w', encoding='utf-8').write(b.svg())
print('fig2 ok')
