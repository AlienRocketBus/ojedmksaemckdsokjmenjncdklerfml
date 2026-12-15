# -*- coding: utf-8 -*-
"""图四：地窖里头·俯视图（上北下南），外加棺材里头的放大图。坐标与图一相同。
先人头东脚西（1215 存档前核对所改）：台阶朝东下、土窖在梯底右手，人坐在最后一节台阶上只看得见
窖的东半边——页上他是坐在台阶上看见「鞋印绕到棺材另一头踩成一片」的，那一头又是「靠近那人头顶」的一头，
所以头在东。人站在棺材北侧（那人的右手边），左手在远的那一侧，所以得把上半身探进去。"""
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
from svgkit import Board, INK, RED, BLUE, PAPER

W, H, S, OX, OY = 1700, 2240, 210, -573, 452
b = Board(W, H, S, OX, OY)
b.defs.append('<pattern id="soil" width="22" height="22" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="22" height="22" fill="#ecdfc4"/><line x1="0" y1="0" x2="0" y2="22" stroke="#d9c7a2" stroke-width="3"/></pattern>')
T = 0.1463; XS = 2.65
SKIN = '#e9d5b2'

b.text(W / 2, 62, '图四　地窖里头', size=46, anchor='middle', weight='bold', px=True, halo=False)
b.text(W / 2, 112, '从上往下看（上北下南）；下半张是棺材里头的放大图', size=27, anchor='middle', fill='#6b5a48', px=True, halo=False)

# ---------- 黄土与挖出来的空 ----------
b.rect(3.95, -1.4, 8.65, 4.05, fill='url(#soil)')
void = [(3.95, -0.95), (7.4, -0.95), (7.4, 0.3), (8.2, 0.3), (8.2, 3.8), (4.7, 3.8), (4.7, 0.3), (6.6, 0.3), (6.6, -0.15), (3.95, -0.15)]
b.path(void, fill='#fdf9ee', stroke='none', close=True)
for i in range(1, 28):
    x = XS + i * T
    if x >= 3.95:
        b.line(x, -0.95, x, -0.15, stroke=BLUE, sw=1.6, op=0.8)
x15 = XS + 14 * T
b.rect(x15, -0.55, x15 + T, -0.15, fill=RED, op=0.85)
b.path(void, stroke=BLUE, sw=4)

# ---------- 头顶地面上的东西（灰色虚线，只为对位置）----------
b.rect(5.85, 2.35, 6.95, 2.85, stroke='#9a9488', sw=2.2, dash='8 7')
b.rect(5.95, 3.05, 6.85, 3.6, stroke='#9a9488', sw=2.2, dash='8 7')
b.text(6.4, 2.67, '头顶地面上：供桌', size=20, anchor='middle', fill='#8a8478')
b.text(6.4, 3.28, '头顶地面上：草垫子\n（我跪了三天的地方）', size=17, anchor='middle', fill='#8a8478')

# ---------- 从最后一节台阶上看得见的范围（浅黄；右手边的土墙挡住了西半边）----------
b.path([(6.52, -0.5), (6.6, -0.15), (6.6, 0.3), (6.93, 3.8), (8.2, 3.8), (8.2, 0.3), (7.4, 0.3), (7.4, -0.5)],
       fill='rgba(241,196,15,0.13)', stroke='none', close=True)

# ---------- 爷爷的鞋印：从梯底绕到棺材东头 ----------
track = [(6.98, 0.42), (7.2, 0.72), (7.46, 1.06), (7.66, 1.38)]
b.path(track, stroke='#8a6a3a', sw=2.4, dash='3 9')
def foot(x, y, rot, op=0.8):
    px_, py_ = b.X(x), b.Y(y)
    b.raw(f'<ellipse cx="{px_}" cy="{py_}" rx="13" ry="6.5" fill="#8a6a3a" opacity="{op}" transform="rotate({rot} {px_} {py_})"/>')
for (x, y) in [(7.0, 0.52), (7.14, 0.6), (7.17, 0.8), (7.32, 0.86), (7.36, 1.06), (7.5, 1.1), (7.53, 1.28), (7.66, 1.3)]:
    foot(x, y, 55)
for (x, y, r) in [(7.66, 1.5, 0), (7.77, 1.58, 12), (7.64, 1.67, -8), (7.78, 1.75, 20), (7.66, 1.84, 5), (7.76, 1.93, -4), (7.64, 2.0, 15)]:
    foot(x, y, r, 0.9)

# ---------- 黑漆棺材（没有盖）与里头的人（简画，细处看下半张）；头在东 ----------
b.rect(5.3, 1.45, 7.5, 2.15, fill='#151515', stroke='#000', sw=2.5)
b.rect(5.37, 1.52, 7.43, 2.08, fill='#3a332d')
b.rect(5.5, 1.64, 7.02, 1.96, fill='#211e1b', stroke='#6b5a48', sw=1.5, rx=14)      # 身子
b.rect(6.06, 1.69, 6.82, 1.91, fill='#7b5836', stroke='#3e2a15', sw=1.5)            # 皮图
b.circle(7.3, 1.8, 9, fill='#111'); b.circle(7.18, 1.8, 21, fill=SKIN, stroke='#8a7a66', sw=1.5)   # 发髻、脸
b.circle(7.15, 1.765, 2.6, fill='#111'); b.circle(7.15, 1.835, 2.6, fill='#111')    # 睁着的眼
b.circle(6.54, 1.715, 8, fill=SKIN, stroke='#8a7a66', sw=1)                          # 右手（北侧，按在皮图上）
b.circle(6.2, 2.015, 8, fill=SKIN, stroke='#8a7a66', sw=1); b.circle(6.2, 2.015, 4, fill='#27483d')   # 左手（南侧，手心里半块玉）
for i in range(12):                       # 东头棺材沿上的刻痕
    yy = 1.58 + i * 0.04
    b.line(7.44, yy, 7.49, yy, stroke='#d8d0c0', sw=1.6, cap='butt')

# ---------- 记号 ----------
b.num(6.5, -0.55, 'A', r=21)
b.num(6.72, 1.2, 'B', r=21)
b.num(6.15, 0.52, 'C', r=21)
b.num(8.0, 1.72, 'D', r=21)
b.num(6.08, 1.25, 'E', r=21)
# 手电筒
px_, py_ = b.X(6.32), b.Y(1.3)
b.raw(f'<rect x="{px_ - 20}" y="{py_ - 7}" width="40" height="14" rx="4" fill="#7f8c8d" stroke="#2b2118" stroke-width="1.5" transform="rotate(-25 {px_} {py_})"/>')

# ---------- 字 ----------
b.text(4.05, -1.08, '台阶：从西间的暗门下来，一直朝东、往下（红块是塌了半边的第十五节）', size=23, fill=BLUE)
b.raw(f'<line x1="{b.X(4.1)}" y1="{b.Y(-0.55)}" x2="{b.X(6.15)}" y2="{b.Y(-0.55)}" stroke="{BLUE}" stroke-width="4" marker-end="url(#arB)"/>')
b.text(7.5, -0.5, '梯底：往右（南）\n一拐，进土窖', size=22, fill=BLUE)
b.text(4.82, 0.62, '土窖', size=34, fill=BLUE, weight='bold')
b.text(5.24, 1.87, '脚（西头）', size=21, weight='bold', anchor='end')
b.text(7.5, 2.33, '头（东头）', size=21, weight='bold')
b.text(6.3, 2.31, '黑漆棺材，没有盖；正上方就是爷爷的棺材', size=21, anchor='middle')
b.text(7.42, 2.68, '爷爷的鞋印：\n绕到棺材东头，\n踩成一片；\n刻痕也在这一头', size=20, fill='#6b4a2a')
b.text(7.02, 3.5, '浅黄的一片：坐在最后\n一节台阶上看得见的地方', size=18, fill='#8a6508')
b.text(8.32, 0.72, '这间土窖：', size=26, weight='bold')
b.text(8.32, 0.96, '比一间屋子还小\n四面是夯实的土\n顶上全是镢头印子\n没有灯台，没有蜡烛\n很暖，很静\n一股蜡烛烧到底的味', size=23)
# 指北
cx, cy = 1575, 235
b.raw(f'<circle cx="{cx}" cy="{cy}" r="46" fill="#fff" stroke="{INK}" stroke-width="2.5"/>'
      f'<path d="M{cx},{cy - 40} L{cx + 12},{cy + 6} L{cx},{cy - 3} L{cx - 12},{cy + 6} Z" fill="{RED}"/>')
b.text(cx, cy - 56, '北', size=28, anchor='middle', weight='bold', px=True)

# ---------- 记号说明 ----------
y0 = 1378
b.raw(f'<rect x="40" y="{y0 - 46}" width="{W - 80}" height="262" rx="14" fill="#fff" stroke="#cdbfa5" stroke-width="2"/>')
for i, t in enumerate(['A　最后一节台阶：我腿一软坐在这儿。从这儿照得见黑色的棺材沿，也看得见绕到棺材东头的那一片鞋印。',
                       'B　棺材北边：我站在这儿，把光抬过棺材沿，看见了那双睁着的眼睛；后来也是从这儿探身进去比玉。',
                       'C　北墙：我吓得退到这儿，后背撞在墙上，土灌了一脖子。',
                       'D　棺材东头（他头的那一头）：爷爷年年站的地方，鞋印踩成一片，棺材沿上几十道刻痕。',
                       'E　手电筒掉在这儿，镜片朝下扣进土里，灭了。']):
    b.text(70, y0 + i * 46, t, size=24, px=True, halo=False)

# =====================================================================
# 下半张：棺材里头放大图（头在东，脚在西；上边是北）
# 人是照「头在西」画好之后整个转了半圈（rotate 180），左右手不会画反。
# =====================================================================
K = 430
Y0 = 1810
def IX(x): return round(330 + (x - 5.3) * K, 1)
def IY(y): return round(Y0 + (y - 1.45) * K, 1)
b.text(W / 2, 1650, '放大看：棺材里头（头在东，脚在西；上边是北，也就是我站的那一边）', size=28, anchor='middle', weight='bold', px=True, halo=False)
r = b.raw
r(f'<rect x="{IX(5.3)}" y="{IY(1.45)}" width="{2.2 * K}" height="{0.7 * K}" rx="8" fill="#141414" stroke="#000" stroke-width="3"/>')
r(f'<rect x="{IX(5.37)}" y="{IY(1.52)}" width="{2.06 * K}" height="{0.56 * K}" fill="#3a332d"/>')
r(f'<g transform="rotate(180 {IX(6.4)} {IY(1.8)})">')
# 刻痕（转过去之后在东头棺材沿上）
for i in range(34):
    yy = 1.54 + i * 0.0152
    last = (i == 33)
    r(f'<line x1="{IX(5.308)}" y1="{IY(yy)}" x2="{IX(5.36 if not last else 5.345)}" y2="{IY(yy)}" stroke="{"#ffffff" if last else "#8f887a"}" stroke-width="{3 if last else 2}"/>')
# 小腿与脚
r(f'<rect x="{IX(6.98)}" y="{IY(1.69)}" width="{0.34 * K}" height="{0.22 * K}" rx="18" fill="#2b2623" stroke="#6b5a48" stroke-width="1.5"/>')
# 身子：宽袖秦衣
r(f'<path d="M{IX(5.84)},{IY(1.63)} L{IX(7.02)},{IY(1.6)} L{IX(7.02)},{IY(2.0)} L{IX(5.84)},{IY(1.97)} Z" fill="#1f1c1a" stroke="#6b5a48" stroke-width="2" stroke-linejoin="round"/>')
# 左袖与右袖
r(f'<path d="M{IX(5.9)},{IY(1.63)} L{IX(6.5)},{IY(1.545)} L{IX(6.52)},{IY(1.62)} L{IX(5.95)},{IY(1.7)} Z" fill="#262220" stroke="#6b5a48" stroke-width="1.5"/>')
r(f'<path d="M{IX(5.9)},{IY(1.97)} L{IX(6.2)},{IY(2.05)} L{IX(6.3)},{IY(1.99)} L{IX(6.22)},{IY(1.93)} L{IX(5.96)},{IY(1.9)} Z" fill="#262220" stroke="#6b5a48" stroke-width="1.5"/>')
# 交领
r(f'<path d="M{IX(5.85)},{IY(1.71)} L{IX(6.0)},{IY(1.83)} M{IX(5.85)},{IY(1.89)} L{IX(5.97)},{IY(1.79)}" stroke="#9a8a72" stroke-width="4" fill="none" stroke-linecap="round"/>')
# 皮图
r(f'<rect x="{IX(6.0)}" y="{IY(1.665)}" width="{0.76 * K}" height="{0.27 * K}" fill="#7b5836" stroke="#3e2a15" stroke-width="2.5"/>')
pts = [(6.07, 1.72), (6.2, 1.76), (6.33, 1.71), (6.45, 1.79), (6.56, 1.73), (6.66, 1.8), (6.6, 1.89), (6.42, 1.88)]
ninth = (6.27, 1.885)
chain = pts[:6] + [pts[6], pts[7], ninth]
r('<path d="M' + ' L'.join(f'{IX(x)},{IY(y)}' for x, y in chain) + '" fill="none" stroke="#1a120a" stroke-width="2"/>')
for i, (x, y) in enumerate(pts):
    r(f'<circle cx="{IX(x)}" cy="{IY(y)}" r="{6 + (i % 3)}" fill="#6e1410" opacity="{0.55 + 0.15 * (i % 3)}"/>')
r(f'<circle cx="{IX(ninth[0])}" cy="{IY(ninth[1])}" r="20" fill="#7a0f0b" opacity="0.55"/>')
# 右手：拇指、食指并着，按住第九个点
r(f'<circle cx="{IX(6.27)}" cy="{IY(1.955)}" r="19" fill="{SKIN}" stroke="#8a7a66" stroke-width="1.5"/>')
r(f'<path d="M{IX(6.255)},{IY(1.94)} L{IX(6.258)},{IY(1.888)} M{IX(6.285)},{IY(1.94)} L{IX(6.282)},{IY(1.888)}" stroke="{SKIN}" stroke-width="9" stroke-linecap="round"/>')
# 左手：手心朝上，少一块皮，卧着半块玉
lx, ly = 6.585, 1.58
r(f'<circle cx="{IX(lx)}" cy="{IY(ly)}" r="27" fill="{SKIN}" stroke="#8a7a66" stroke-width="1.5"/>')
for k, dy in enumerate((-0.03, -0.012, 0.008, 0.026)):
    r(f'<line x1="{IX(lx + 0.04)}" y1="{IY(ly + dy)}" x2="{IX(lx + 0.095)}" y2="{IY(ly + dy * 1.2 + 0.006)}" stroke="{SKIN}" stroke-width="8" stroke-linecap="round"/>')
r(f'<path d="M{IX(lx) - 13},{IY(ly) - 6} q8,-10 18,-4 q10,6 6,14 q-10,10 -20,4 z" fill="#6b2a22" opacity="0.9"/>')
r(f'<path d="M{IX(lx) - 14},{IY(ly) + 4} A14,14 0 0 1 {IX(lx) + 14},{IY(ly) + 4} Z" fill="#27483d" stroke="#7a0f0b" stroke-width="2.5"/>')
# 头：发髻、木簪、睁着的眼、胡子
hx, hy = 5.64, 1.8
r(f'<ellipse cx="{IX(5.535)}" cy="{IY(hy)}" rx="30" ry="40" fill="#0f0f0f"/>')
r(f'<circle cx="{IX(5.455)}" cy="{IY(hy)}" r="19" fill="#0f0f0f"/>')
r(f'<line x1="{IX(5.455)}" y1="{IY(hy - 0.09)}" x2="{IX(5.455)}" y2="{IY(hy + 0.09)}" stroke="#8a5a2b" stroke-width="6" stroke-linecap="round"/>')
r(f'<circle cx="{IX(hx)}" cy="{IY(hy)}" r="44" fill="{SKIN}" stroke="#8a7a66" stroke-width="2"/>')
for dy in (-0.04, 0.04):
    r(f'<ellipse cx="{IX(hx - 0.01)}" cy="{IY(hy + dy)}" rx="7" ry="10" fill="#fff" stroke="#333" stroke-width="1.5"/>'
      f'<circle cx="{IX(hx - 0.01)}" cy="{IY(hy + dy)}" r="5" fill="#111"/><circle cx="{IX(hx - 0.014)}" cy="{IY(hy + dy) - 2}" r="1.6" fill="#fff"/>')
    r(f'<line x1="{IX(hx - 0.04)}" y1="{IY(hy + dy * 1.5)}" x2="{IX(hx - 0.04)}" y2="{IY(hy + dy * 0.55)}" stroke="#111" stroke-width="3" stroke-linecap="round"/>')
r(f'<ellipse cx="{IX(hx + 0.085)}" cy="{IY(hy)}" rx="16" ry="22" fill="#111"/>')
r('</g>')
# 皮图上淡淡的河与山（不跟着转；山就画在两根手指头按住的那个点旁边）
r(f'<path d="M{IX(6.08)},{IY(1.775)} q30,-18 60,-4 t60,4 t70,-8 t60,6" fill="none" stroke="#5c4226" stroke-width="2" opacity="0.7"/>')
r(f'<path d="M{IX(6.575)},{IY(1.722)} l13,-10 l12,11 l12,-9 l12,10" fill="none" stroke="#5c4226" stroke-width="2" opacity="0.8"/>')

# 放大图的字与引线（px）
def lab(tx, ty, text, x, y, anchor='start', fill=INK):
    b.text(tx, ty, text, size=22, px=True, anchor=anchor, fill=fill)
    lx_ = tx + (-8 if anchor == 'start' else 8)
    b.raw(f'<line x1="{lx_}" y1="{ty - 8}" x2="{IX(x)}" y2="{IY(y)}" stroke="{fill}" stroke-width="1.6"/><circle cx="{IX(x)}" cy="{IY(y)}" r="4" fill="{fill}"/>')
b.text(430, 1700, '↑ 北：我站的这一边（他的右手边）', size=22, anchor='middle', px=True, fill=RED)
lab(880, 1738, '右手（靠我这一侧）：拇指、食指并着，\n死死按住第九个点（那座山）', 6.53, 1.69)
lab(300, 1880, '交领、宽袖的衣裳，\n下摆过了膝盖', 5.9, 1.62, anchor='end')
lab(560, 2152, '皮图：摊在胸口到肚子上，\n线上看得见八个点', 6.15, 1.92, anchor='end')
lab(790, 2152, '左手（远的那一侧）：手心朝上，\n少一块皮，卧着半块玉', 6.2, 2.03)
lab(1160, 2152, '睁着眼，直直望着上头', 7.17, 1.84)
lab(1300, 1850, '棺材沿上的刻痕：\n几十道，最末一道\n浅，口子是白的', 7.465, 1.57)
lab(1300, 1990, '发髻，横插\n一根木簪', 7.345, 1.85)

open(os.path.join(os.path.dirname(__file__), 'out', '图四_地窖里头.svg'), 'w', encoding='utf-8').write(b.svg())
print('fig4 ok')
