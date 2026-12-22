# -*- coding: utf-8 -*-
"""图三：西间后墙·暗门正面图（人面朝北，站在墙跟前看）。x 向东（右），z 向上。"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from svgkit import Board, INK, RED, BLUE, PAPER
from 坐标 import *

W, H, S, OX, OY = 1700, 1650, 340, 190, 1090
b = Board(W, H, S, OX, OY)
b.defs.append('<pattern id="brick" width="60" height="30" patternUnits="userSpaceOnUse"><rect width="60" height="30" fill="#b7b1a3"/><path d="M0,0 H60 M0,15 H60 M0,0 V15 M30,15 V30" stroke="#9a9486" stroke-width="2" fill="none"/></pattern>'
              '<pattern id="mud" width="40" height="40" patternUnits="userSpaceOnUse"><rect width="40" height="40" fill="#dcc697"/><circle cx="9" cy="12" r="1.6" fill="#c7b07f"/><circle cx="29" cy="30" r="1.6" fill="#c7b07f"/><circle cx="31" cy="8" r="1.2" fill="#cbb585"/></pattern>')
def z(v): return -v
WALL = '#5a4534'

b.text(W / 2, 62, '图三　西间后墙上的暗门', size=46, anchor='middle', weight='bold', px=True, halo=False)
b.text(W / 2, 112, '我面朝北，站在柴垛缺口前头，看到的这面墙', size=27, anchor='middle', fill='#6b5a48', px=True, halo=False)

# ---------- 墙、地 ----------
RX = 3.75      # 只画到这儿；再往东还有大半间才到隔墙
b.rect(0.4, z(2.55), RX, z(0), fill='url(#mud)', stroke='#a58f5f', sw=2)
b.rect(0.22, z(2.55), 0.4, z(-0.22), fill=WALL)
b.rect(0.4, z(0), RX, z(-0.22), fill='url(#brick)')
b.line(0.4, z(0), RX, z(0), stroke='#3b2c20', sw=4, cap='butt')
b.path([(RX, z(2.62)), (RX + 0.05, z(2.1)), (RX - 0.05, z(1.5)), (RX + 0.05, z(0.9)), (RX - 0.05, z(0.3)), (RX, z(-0.28))], stroke='#8a7a66', sw=3)

# 齐胸口的高度线
b.line(0.5, z(1.3), RX - 0.1, z(1.3), stroke='#8a7a66', sw=1.6, dash='4 9')

# ---------- 门（藏在泥皮底下）----------
b.rect(DOOR[0], z(DOOR_H), DOOR[1], z(0), fill='rgba(160,125,70,0.20)', stroke='#7a5a2e', sw=3, dash='14 9')
# 门轴（左）
for zz in (0.25, 1.65):
    b.rect(DOOR[0] - 0.04, z(zz + 0.08), DOOR[0] + 0.04, z(zz - 0.08), fill='#4a3a2a')
# 门缝（右边那道线），从门头（比头顶还高）一直到脚面
b.line(DOOR[1], z(DOOR_H), DOOR[1], z(0), stroke='#1e1712', sw=6, cap='butt')
# 往外渗的颜色
for i, (dx, top) in enumerate([(0.10, 2.35), (0.22, 2.2), (-0.08, 2.42), (0.16, 1.75), (0.3, 1.5)]):
    x0, z0 = DOOR[1], min(top - 0.75, DOOR_H - 0.1)
    b.raw(f'<path d="M{b.X(x0)},{b.Y(z(z0))} C{b.X(x0 + dx * 1.6)},{b.Y(z(z0 + 0.25))} {b.X(x0 - dx)},{b.Y(z(z0 + 0.5))} {b.X(x0 + dx)},{b.Y(z(top))}" fill="none" stroke="#5f7f86" stroke-width="5" stroke-linecap="round" opacity="0.45"/>')

# ---------- 左：钥匙（旧泥补丁，干的，裂了口子，露着红绳头）----------
kx, kz = KEY
b.raw(f'<ellipse cx="{b.X(kx)}" cy="{b.Y(z(kz))}" rx="46" ry="40" fill="#ecdcb4" stroke="#a58f5f" stroke-width="2.5"/>')
b.path([(kx - 0.1, z(kz + 0.08)), (kx - 0.02, z(kz + 0.01)), (kx + 0.03, z(kz - 0.02)), (kx + 0.11, z(kz - 0.09))], stroke='#5a4534', sw=3.5)
b.raw(f'<path d="M{b.X(kx)},{b.Y(z(kz))} q10,26 -6,40 q-14,10 2,22" fill="none" stroke="#c0392b" stroke-width="5" stroke-linecap="round"/>')
b.circle(kx, z(kz), 7, fill='#b8860b', stroke='#6b4a05', sw=2)

# ---------- 右：铜轮（潮泥，抠开露出半圈铜）----------
wx, wz = WHEEL[0] + 0.02, WHEEL[1]
b.raw(f'<ellipse cx="{b.X(wx)}" cy="{b.Y(z(wz))}" rx="50" ry="44" fill="#8c7650" stroke="#6b5a3a" stroke-width="2.5"/>')
b.raw(f'<path d="M{b.X(wx) - 30},{b.Y(z(wz)) + 6} A30,30 0 0 1 {b.X(wx) + 30},{b.Y(z(wz)) + 6}" fill="none" stroke="#c9952b" stroke-width="9" stroke-linecap="round"/>')

# ---------- 柴垛（半人高，正当中缺了一个口子）----------
b.rect(PILE[0], z(PILE_H), GAP[0], z(0), fill='url(#wood)', stroke='#7a5a2e', sw=2.5)
b.rect(GAP[1], z(PILE_H), PILE[1], z(0), fill='url(#wood)', stroke='#7a5a2e', sw=2.5)
for (cx, _, rot) in LOGS:             # 三捆，横在缺口外头的砖地上（人这一侧，不压门脚）
    x, y = b.X(cx), b.Y(z(-0.115))
    b.raw(f'<rect x="{x - 72}" y="{y - 17}" width="144" height="34" rx="10" fill="url(#wood)" stroke="#7a5a2e" stroke-width="2.5" transform="rotate({rot / 6:.0f} {x} {y})"/>')

# ---------- 人影（比个大小）----------
px_, pz = 3.2, 0
b.raw(f'<g opacity="0.28" fill="#2b2118"><circle cx="{b.X(px_)}" cy="{b.Y(z(1.58))}" r="33"/>'
      f'<path d="M{b.X(px_ - 0.2)},{b.Y(z(1.42))} Q{b.X(px_)},{b.Y(z(1.5))} {b.X(px_ + 0.2)},{b.Y(z(1.42))} L{b.X(px_ + 0.23)},{b.Y(z(0.75))} L{b.X(px_ + 0.13)},{b.Y(z(0.75))} L{b.X(px_ + 0.12)},{b.Y(z(0))} L{b.X(px_ - 0.12)},{b.Y(z(0))} L{b.X(px_ - 0.13)},{b.Y(z(0.75))} L{b.X(px_ - 0.23)},{b.Y(z(0.75))} Z"/></g>')
b.text(3.2, z(1.9), '（灰影只为比大小：\n一个人这么高）', size=20, anchor='middle', fill='#6b5a48')

# ---------- 开门的方向 ----------
b.raw(f'<path d="M{b.X(1.86)},{b.Y(z(0.42))} q40,-34 0,-70" fill="none" stroke="{RED}" stroke-width="4" marker-end="url(#arR)"/>')

# ---------- 带圈数字 ----------
b.num(DOOR[1], z(2.05), '1', r=22)
b.num(2.3, z(1.6), '2', r=22)
b.num(KEY[0], z(1.6), '3', r=22)
b.num(0.74, z(1.3), '4', r=22)
b.num(1.6, z(1.05), '5', r=22)

# ---------- 字 ----------
b.text(0.45, z(2.72), '← 左手边是西', size=30, weight='bold')
b.text(RX, z(2.72), '右手边是东（隔墙那边就是灵堂）→', size=30, anchor='end', weight='bold')
b.text(1.6, z(1.45), '门', size=44, anchor='middle', weight='bold', fill='#5a4534')
b.text(1.6, z(0.74), '一人多高、一人来宽\n外头糊着黄泥\n不抠开看不出来', size=22, anchor='middle')
b.text(2.62, z(1.33), '齐胸口高', size=20, fill='#6b5a48')
b.text(KEY[0] - 0.02, z(1.03), '钥匙', size=28, anchor='middle', weight='bold', fill='#a93226')
b.text(2.24, z(1.03), '铜轮', size=28, anchor='middle', weight='bold', fill='#8a6508')
b.text(0.7, z(0.5), '柴\n垛', size=26, weight='bold', anchor='middle')
b.text(2.5, z(0.5), '柴\n垛', size=26, weight='bold', anchor='middle')
b.text(2.62, z(-0.14), '青砖地上横着扒下来的柴', size=21)
b.text(2.3, z(2.4), '门缝：一道颜色发深的细线，\n从比头顶还高处一直到脚面，\n往外渗颜色、渗蜡烛味', size=22, fill='#3d5f66')
b.text(1.14, z(1.8), '门轴在左', size=21, anchor='end', fill='#4a3a2a')
b.text(1.84, z(0.24), '右边往里开', size=21, anchor='end', fill=RED)

# ---------- 下方：发现与开门的次序 ----------
y0 = 1285
b.raw(f'<rect x="40" y="{y0 - 48}" width="{W - 80}" height="372" rx="14" fill="#fff" stroke="#cdbfa5" stroke-width="2"/>')
b.text(70, y0, '我是怎么发现、怎么打开的（照图上的数字）', size=28, weight='bold', px=True, halo=False)
for i, t in enumerate(['① 墙上一道笔直的细线，正一丝一丝往外渗颜色，蜡烛味也从这儿出来。这是门缝。',
                       '② 紧挨着这道线，右手边，齐胸口高：巴掌大的一块泥，又软又潮。抠开，里头是半圈铜。',
                       '③ 左手边，离那道线差不多一扇门那么宽：一块干的旧泥裂了口子，露着红绳头，一拉，带出钥匙柄。',
                       '④ 拧钥匙：墙里一根很粗的门闩从右往左抽，拧到头，“咔哒”一声。',
                       '⑤ 先用手推，陷进去一指就不动了；再用肩膀靠上去，胸口的玉贴在门缝上，里头顶着的东西才松开。左边不动，右边往里转。',
                       '门后头：一步远就是土墙，墙上一枚空钉；台阶从脚底下贴着后墙根，朝右手边（东）斜着往下。']):
    b.text(70, y0 + 48 + i * 46, t, size=24, px=True, halo=False)

open(os.path.join(os.path.dirname(__file__), 'out', '图三_西间后墙_暗门正面图.svg'), 'w', encoding='utf-8').write(b.svg())
print('fig3 ok')
