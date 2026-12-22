# -*- coding: utf-8 -*-
"""图五：九处方位图（上北下南）。位置照 方位.py 里的经纬度。"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import Board, INK, RED, BLUE, PAPER
from 方位 import P, G, go, name, li
W, H = 1900, 1860
K = 52; LON0, LAT0, C = 88.0, 42.6, math.cos(math.radians(34))
b = Board(W, H, 1, 0, 0)
def XY(lon, lat): return 90 + (lon - LON0) * K * C * 1.06, 190 + (LAT0 - lat) * K * 1.06
def at(n): return XY(P[n][0], P[n][1])
b.text(W / 2, 62, '图五　九处方位图', size=46, anchor='middle', weight='bold', px=True, halo=False)
b.text(W / 2, 112, '上北下南；位置照经纬度，虚名的地方照书里写的大致所在取一点', size=26, anchor='middle', fill='#6b5a48', px=True, halo=False)
# 经纬网
for lon in range(90, 122, 5):
    x, y0 = XY(lon, 42.4); _, y1 = XY(lon, 25.6)
    b.raw(f'<line x1="{x:.0f}" y1="{y0:.0f}" x2="{x:.0f}" y2="{y1:.0f}" stroke="#e6dcc6" stroke-width="1.5"/>')
    b.text(x, y1 + 26, f'东经{lon}°', size=17, anchor='middle', fill='#a59680', px=True, halo=False)
for lat in range(26, 43, 4):
    x0, y = XY(88.2, lat); x1, _ = XY(121.5, lat)
    b.raw(f'<line x1="{x0:.0f}" y1="{y:.0f}" x2="{x1:.0f}" y2="{y:.0f}" stroke="#e6dcc6" stroke-width="1.5"/>')
    b.text(x0 - 8, y + 6, f'{lat}°', size=17, anchor='end', fill='#a59680', px=True, halo=False)
def river(pts, nm, tx, ty, sw=5, col='#9cc3df'):
    d = 'M' + ' L'.join('%.0f,%.0f' % XY(*p) for p in pts)
    b.raw(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round" opacity="0.8"/>')
    x, y = XY(tx, ty); b.text(x, y, nm, size=20, fill='#4d86ab', px=True, anchor='middle')
river([(100.2, 35.9), (101.8, 36.0), (103.8, 36.1), (105.2, 37.5), (106.3, 38.4), (106.8, 39.6), (108.0, 40.8), (110.2, 40.5), (111.2, 39.9), (110.6, 38.2), (110.4, 36.2), (110.3, 34.65), (112.0, 34.85), (113.7, 34.9), (115.2, 35.25), (116.8, 36.5), (118.8, 37.7)], '黄河', 112.5, 40.4)
river([(104.0, 35.0), (105.8, 34.6), (107.2, 34.35), (108.9, 34.4), (109.6, 34.55), (110.25, 34.62)], '渭河', 106.2, 34.05, sw=3.5)
river([(98.8, 27.4), (101.8, 26.1), (103.6, 28.0), (105.4, 28.8), (106.6, 29.6), (107.4, 29.72), (109.5, 31.0), (111.3, 30.7), (113.0, 29.5), (114.3, 30.6), (116.0, 29.8), (117.8, 31.2), (118.7, 32.1), (120.8, 31.9)], '长江', 112.0, 29.35)
# 海
sx = [XY(*p) for p in [(119.2, 35.2), (119.5, 34.7), (120.3, 34.1), (121.0, 32.6), (121.6, 32.0), (121.6, 35.8), (120.2, 36.0)]]
b.raw('<path d="M' + ' L'.join('%.0f,%.0f' % p for p in sx) + ' Z" fill="#cfe2ee" stroke="none" opacity="0.8"/>')
x, y = XY(120.9, 34.9); b.text(x, y, '海', size=26, fill='#4d86ab', px=True, anchor='middle')
# 从老宅看过去的九股
hx, hy = at('老宅')
for i, (g, p, d) in enumerate(G):
    x, y = at(p)
    b.raw(f'<line x1="{hx:.0f}" y1="{hy:.0f}" x2="{x:.0f}" y2="{y:.0f}" stroke="{RED}" stroke-width="2.4" stroke-dasharray="3 8" stroke-linecap="round" opacity="0.75"/>')
# 走的路（卷一至卷十）
way = [('老宅', '柏冢'), ('柏冢', '楼兰'), ('楼兰', '青溪'), ('青溪', '石梁'), ('石梁', '骊山'), ('老宅', '贺兰山'), ('贺兰山', '罗家'), ('罗家', '海边'), ('海边', '老宅'), ('老宅', '南京'), ('南京', '骊山')]
bend = [0, 60, -70, -30, 60, 40, -55, 25, 70, -60, 95]
for (a, c), k in zip(way, bend):
    (x0, y0), (x1, y1) = at(a), at(c); L = math.hypot(x1 - x0, y1 - y0) or 1
    mx, my = (x0 + x1) / 2 - (y1 - y0) / L * k, (y0 + y1) / 2 + (x1 - x0) / L * k
    b.raw(f'<path d="M{x0:.0f},{y0:.0f} Q{mx:.0f},{my:.0f} {x1:.0f},{y1:.0f}" fill="none" stroke="{BLUE}" stroke-width="3" opacity="0.55" marker-end="url(#arB)"/>')
# 地名
lab = {'楼兰': (0, -26, 'middle'), '青溪': (0, 44, 'middle'), '石梁': (-22, 34, 'end'), '贺兰山': (-20, -16, 'end'), '罗家': (0, -26, 'middle'), '海边': (24, 40, 'start'), '南京': (22, 36, 'start')}
num = {p: i + 1 for i, (_, p, _) in enumerate(G)}
order = {'柏冢': '一', '楼兰': '二', '青溪': '三', '石梁': '四', '贺兰山': '五', '罗家': '六', '海边': '七', '南京': '八', '骊山': '九'}
for n, (dx, dy, an) in lab.items():
    x, y = at(n); g = [z for z in G if z[1] == n][0]
    b.raw(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="13" fill="{RED}" stroke="#fff" stroke-width="3"/><text x="{x:.0f}" y="{y + 6:.0f}" font-size="16" fill="#fff" text-anchor="middle">{order[n]}</text>')
    b.text(x + dx, y + dy, f'{n}（{g[2]}鼎）', size=24, anchor=an, px=True, weight='bold')
# 关中一带放大
ox, oy, ow, oh = 90, 1200, 700, 600
b.raw(f'<rect x="{ox}" y="{oy}" width="{ow}" height="{oh}" rx="14" fill="#fffdf7" stroke="#cdbfa5" stroke-width="2.5"/>')
b.text(ox + 24, oy + 40, '关中这一块放大看', size=26, weight='bold', px=True, halo=False)
def Q(lon, lat): return ox + 70 + (lon - 108.75) * 370 * C, oy + 90 + (35.32 - lat) * 370
def q(n): return Q(P[n][0], P[n][1])
d = 'M' + ' L'.join('%.0f,%.0f' % Q(*p) for p in [(108.70, 34.32), (108.95, 34.42), (109.25, 34.47), (109.55, 34.55), (109.9, 34.62), (110.27, 34.62)])
b.raw(f'<path d="{d}" fill="none" stroke="#9cc3df" stroke-width="9" stroke-linecap="round" stroke-linejoin="round" opacity="0.85"/>')
x, y = Q(109.95, 34.555); b.text(x, y, '渭河（往东流）', size=20, fill='#4d86ab', px=True, anchor='middle')
for a, c in [('老宅', '柏冢'), ('老宅', '骊山'), ('老宅', '省城')]:
    (x0, y0), (x1, y1) = q(a), q(c); br, km = go(a, c)
    b.raw(f'<line x1="{x0:.0f}" y1="{y0:.0f}" x2="{x1:.0f}" y2="{y1:.0f}" stroke="{RED}" stroke-width="2.4" stroke-dasharray="3 8" stroke-linecap="round"/>')
for n, dx, dy, an, t in [('老宅', 20, 34, 'start', '老宅（渭北塬上）'), ('柏冢', -20, -14, 'end', '一　柏冢（雍鼎）'), ('骊山', 22, 22, 'start', '九　骊山（豫鼎；赵阙）'), ('省城', 0, 38, 'middle', '省城')]:
    x, y = q(n); f = BLUE if n in ('老宅', '省城') else RED
    b.raw(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="11" fill="{f}" stroke="#fff" stroke-width="3"/>')
    b.text(x + dx, y + dy, t, size=22, anchor=an, px=True, weight='bold')
b.text(ox + 24, oy + oh - 56, '柏冢在老宅东北，百余里；骊山在老宅西南，过了渭河；', size=20, px=True, halo=False, fill='#6b5a48')
b.text(ox + 24, oy + oh - 26, '省城在老宅西偏南，近二百里；从省城来的汽车，从骊山脚下过。', size=20, px=True, halo=False, fill='#6b5a48')
# 大图上老宅的点
b.raw(f'<circle cx="{hx:.0f}" cy="{hy:.0f}" r="9" fill="{BLUE}" stroke="#fff" stroke-width="3"/>')
b.text(hx - 16, hy - 26, '老宅、柏冢、骊山（见下头放大）', size=21, px=True, anchor='end', fill=BLUE)
# 右下：九股朝向表
tx, ty = 830, 1200
b.raw(f'<rect x="{tx}" y="{ty}" width="980" height="600" rx="14" fill="#fffdf7" stroke="#cdbfa5" stroke-width="2.5"/>')
b.text(tx + 24, ty + 40, '站在老宅，九股朝哪边（红虚线）', size=26, weight='bold', px=True, halo=False)
rows = []
for i, (g, p, dd) in enumerate(G):
    br, km = go('老宅', p)
    rows.append((order[p], g, p, ('斜着朝下，' if g == '根股' else '') + name(br), '直线' + li(km)))
for i, r in enumerate(rows):
    y = ty + 92 + i * 41
    for t, xx in zip(r, (24, 74, 210, 380, 640)): b.text(tx + xx, y, t, size=23, px=True, halo=False)
b.text(tx + 24, ty + 92 + 9 * 41 + 22, '离开老宅，同一股的方向就变：到了楼兰，剩下的全在东边和东南；到了青溪，剩下的全在北边和东北。', size=20, px=True, halo=False, fill='#6b5a48')
b.text(tx + 24, ty + 92 + 9 * 41 + 52, '站在每一处各股朝哪边，见书脑〔地·九处方位〕的表。蓝线是走的次序，不是走的路。', size=20, px=True, halo=False, fill='#6b5a48')
# 指北
cx, cy = 1810, 235
b.raw(f'<circle cx="{cx}" cy="{cy}" r="44" fill="#fff" stroke="{INK}" stroke-width="2.5"/><path d="M{cx},{cy - 38} L{cx + 12},{cy + 6} L{cx},{cy - 3} L{cx - 12},{cy + 6} Z" fill="{RED}"/>')
b.text(cx, cy - 54, '北', size=28, anchor='middle', weight='bold', px=True)
os.makedirs(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out'), exist_ok=True)
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out', '图五_九处方位图.svg'), 'w', encoding='utf-8').write(b.svg())
print('fig5 ok')
