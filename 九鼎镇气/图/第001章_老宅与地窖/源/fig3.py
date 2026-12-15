# -*- coding: utf-8 -*-
"""图三：西间后墙·暗门正面图（人面朝北，站在墙跟前看）。x 向东（右），z 向上。"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from svgkit import Board, INK, RED, BLUE, PAPER

W, H, S, OX, OY = 1700, 1560, 300, 190, 1010
b = Board(W, H, S, OX, OY)
b.defs.append('<pattern id="brick" width="60" height="30" patternUnits="userSpaceOnUse"><rect width="60" height="30" fill="#b7b1a3"/><path d="M0,0 H60 M0,15 H60 M0,0 V15 M30,15 V30" stroke="#9a9486" stroke-width="2" fill="none"/></pattern>'
              '<pattern id="mud" width="40" height="40" patternUnits="userSpaceOnUse"><rect width="40" height="40" fill="#dcc697"/><circle cx="9" cy="12" r="1.6" fill="#c7b07f"/><circle cx="29" cy="30" r="1.6" fill="#c7b07f"/><circle cx="31" cy="8" r="1.2" fill="#cbb585"/></pattern>')
def z(v): return -v
WALL = '#5a4534'

b.text(W / 2, 62, '图三　西间后墙上的暗门', size=46, anchor='middle', weight='bold', px=True, halo=False)
b.text(W / 2, 112, '我面朝北，站在柴垛缺口前头，看到的这面墙', size=27, anchor='middle', fill='#6b5a48', px=True, halo=False)

# ---------- 墙、地 ----------
b.rect(0.4, z(2.55), 4.0, z(0), fill='url(#mud)', stroke='#a58f5f', sw=2)
b.rect(0.22, z(2.55), 0.4, z(-0.22), fill=WALL)
b.rect(4.0, z(2.55), 4.18, z(-0.22), fill=WALL)
b.rect(0.4, z(0), 4.0, z(-0.22), fill='url(#brick)')
b.line(0.4, z(0), 4.0, z(0), stroke='#3b2c20', sw=4, cap='butt')

# 齐胸口的高度线
b.line(0.5, z(1.3), 3.9, z(1.3), stroke='#8a7a66', sw=1.6, dash='4 9')

# ---------- 门（藏在泥皮底下）----------
b.rect(1.75, z(1.9), 2.65, z(0), fill='rgba(160,125,70,0.20)', stroke='#7a5a2e', sw=3, dash='14 9')
# 门轴（左）
for zz in (0.25, 1.65):
    b.rect(1.71, z(zz + 0.08), 1.79, z(zz - 0.08), fill='#4a3a2a')
# 门缝（右边那道线），从比头顶还高处一直到脚面
b.line(2.65, z(2.02), 2.65, z(0), stroke='#1e1712', sw=6, cap='butt')
# 往外渗的颜色
for i, (dx, top) in enumerate([(0.10, 2.35), (0.22, 2.2), (-0.08, 2.42), (0.16, 1.75), (0.3, 1.5)]):
    x0, z0 = 2.65, top - 0.75
    b.raw(f'<path d="M{b.X(x0)},{b.Y(z(z0))} C{b.X(x0 + dx * 1.6)},{b.Y(z(z0 + 0.25))} {b.X(x0 - dx)},{b.Y(z(z0 + 0.5))} {b.X(x0 + dx)},{b.Y(z(top))}" fill="none" stroke="#5f7f86" stroke-width="5" stroke-linecap="round" opacity="0.45"/>')

# ---------- 左：钥匙（旧泥补丁，干的，裂了口子，露着红绳头）----------
kx, kz = 1.5, 1.3
b.raw(f'<ellipse cx="{b.X(kx)}" cy="{b.Y(z(kz))}" rx="46" ry="40" fill="#ecdcb4" stroke="#a58f5f" stroke-width="2.5"/>')
b.path([(kx - 0.1, z(kz + 0.08)), (kx - 0.02, z(kz + 0.01)), (kx + 0.03, z(kz - 0.02)), (kx + 0.11, z(kz - 0.09))], stroke='#5a4534', sw=3.5)
b.raw(f'<path d="M{b.X(kx)},{b.Y(z(kz))} q10,26 -6,40 q-14,10 2,22" fill="none" stroke="#c0392b" stroke-width="5" stroke-linecap="round"/>')
b.circle(kx, z(kz), 7, fill='#b8860b', stroke='#6b4a05', sw=2)

# ---------- 右：铜轮（潮泥，抠开露出半圈铜）----------
wx, wz = 2.9, 1.3
b.raw(f'<ellipse cx="{b.X(wx)}" cy="{b.Y(z(wz))}" rx="50" ry="44" fill="#8c7650" stroke="#6b5a3a" stroke-width="2.5"/>')
b.raw(f'<path d="M{b.X(wx) - 30},{b.Y(z(wz)) + 6} A30,30 0 0 1 {b.X(wx) + 30},{b.Y(z(wz)) + 6}" fill="none" stroke="#c9952b" stroke-width="9" stroke-linecap="round"/>')

# ---------- 柴垛（半人高，正当中缺了一个口子）----------
b.rect(0.5, z(0.9), 1.38, z(0), fill='url(#wood)', stroke='#7a5a2e', sw=2.5)
b.rect(3.05, z(0.9), 3.95, z(0), fill='url(#wood)', stroke='#7a5a2e', sw=2.5)
for (cx, rot, w) in [(1.62, -8, 0.5), (2.78, 12, 0.5)]:
    x, y = b.X(cx), b.Y(z(0.1))
    b.raw(f'<rect x="{x - w * S / 2}" y="{y - 26}" width="{w * S}" height="52" rx="12" fill="url(#wood)" stroke="#7a5a2e" stroke-width="2.5" transform="rotate({rot} {x} {y})"/>')

# ---------- 人影（比个大小）----------
px_, pz = 3.52, 0
b.raw(f'<g opacity="0.28" fill="#2b2118"><circle cx="{b.X(px_)}" cy="{b.Y(z(1.58))}" r="33"/>'
      f'<path d="M{b.X(px_ - 0.2)},{b.Y(z(1.42))} Q{b.X(px_)},{b.Y(z(1.5))} {b.X(px_ + 0.2)},{b.Y(z(1.42))} L{b.X(px_ + 0.23)},{b.Y(z(0.75))} L{b.X(px_ + 0.13)},{b.Y(z(0.75))} L{b.X(px_ + 0.12)},{b.Y(z(0))} L{b.X(px_ - 0.12)},{b.Y(z(0))} L{b.X(px_ - 0.13)},{b.Y(z(0.75))} L{b.X(px_ - 0.23)},{b.Y(z(0.75))} Z"/></g>')
b.text(3.52, z(1.9), '（灰影只为比大小：\n一个人这么高）', size=20, anchor='middle', fill='#6b5a48')

# ---------- 开门的方向 ----------
b.raw(f'<path d="M{b.X(2.5)},{b.Y(z(0.42))} q40,-34 0,-70" fill="none" stroke="{RED}" stroke-width="4" marker-end="url(#arR)"/>')

# ---------- 带圈数字 ----------
b.num(2.9, z(1.62), '1', r=22)
b.num(2.65, z(2.16), '2', r=22)
b.num(1.5, z(1.6), '3', r=22)
b.num(1.2, z(1.3), '4', r=22)
b.num(2.2, z(1.05), '5', r=22)

# ---------- 字 ----------
b.text(0.45, z(2.72), '← 左手边是西', size=30, weight='bold')
b.text(3.95, z(2.72), '右手边是东（墙那边就是灵堂）→', size=30, anchor='end', weight='bold')
b.text(2.2, z(1.52), '门', size=44, anchor='middle', weight='bold', fill='#5a4534')
b.text(2.2, z(0.72), '一人多高、一人来宽\n外头糊着黄泥\n不抠开看不出来', size=22, anchor='middle')
b.text(0.52, z(1.34), '齐胸口高', size=20, fill='#6b5a48')
b.text(1.5, z(1.0), '钥匙', size=28, anchor='middle', weight='bold', fill='#a93226')
b.text(2.98, z(0.98), '铜轮', size=28, anchor='middle', weight='bold', fill='#8a6508')
b.text(0.6, z(0.42), '柴垛', size=26, weight='bold')
b.text(3.2, z(0.42), '柴垛', size=26, weight='bold')
b.text(2.2, z(-0.14), '青砖地 · 扒下来的柴横在地上', size=21, anchor='middle')
b.text(2.74, z(2.36), '门缝：一道发暗的细线，\n从头顶上头一直到脚面，\n往外渗颜色、渗蜡烛味', size=22, fill='#3d5f66')
b.text(1.72, z(1.78), '门轴在左', size=21, anchor='end', fill='#4a3a2a')
b.text(2.42, z(0.22), '右边往里开', size=21, anchor='end', fill=RED)

# ---------- 下方：发现与开门的次序 ----------
y0 = 1200
b.raw(f'<rect x="40" y="{y0 - 48}" width="{W - 80}" height="372" rx="14" fill="#fff" stroke="#cdbfa5" stroke-width="2"/>')
b.text(70, y0, '我是怎么发现、怎么打开的（照图上的数字）', size=28, weight='bold', px=True, halo=False)
for i, t in enumerate(['① 右手边：巴掌大的一块泥，颜色比四周深，是软的、潮的。抠开，里头是半圈铜。',
                       '② 紧挨着这块泥的左边：墙上一道笔直的细线，正往外渗颜色。这是门缝。',
                       '③ 左手边，隔着一扇门那么宽：一块干的旧泥裂了口子，露着红绳头，一拉，带出钥匙柄。',
                       '④ 拧钥匙：墙里一根大门闩从右往左抽开，拧到头，“咔哒”一声。',
                       '⑤ 用肩膀顶门：胸口的玉贴近门缝，里头顶着的东西才松开。门左边不动，右边往里转。',
                       '门后头：一步远就是土墙，墙上一枚空钉；台阶从脚底下贴着后墙根，朝右手边（东）斜着往下。']):
    b.text(70, y0 + 48 + i * 46, t, size=25, px=True, halo=False)

open(os.path.join(os.path.dirname(__file__), 'out', '图三_西间后墙_暗门正面图.svg'), 'w', encoding='utf-8').write(b.svg())
print('fig3 ok')
