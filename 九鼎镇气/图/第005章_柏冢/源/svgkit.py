# -*- coding: utf-8 -*-
"""小画板：把米换成像素，画矩形、线、字、带圈数字。只给本回三张布局图用。"""
import math
FONT = "'WenQuanYi Zen Hei','Noto Sans CJK SC','Microsoft YaHei',sans-serif"
INK = '#2b2118'
PAPER = '#fbf8f1'
RED = '#c0392b'
BLUE = '#1f5fa8'

def esc(t):
    return t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')

class Board:
    def __init__(self, w, h, scale, ox, oy):
        self.w, self.h, self.s, self.ox, self.oy = w, h, scale, ox, oy
        self.defs = []
        self.e = [f'<rect width="{w}" height="{h}" fill="{PAPER}"/>']
    # 米→像素
    def X(self, x): return round(self.ox + x * self.s, 1)
    def Y(self, y): return round(self.oy + y * self.s, 1)
    def raw(self, s): self.e.append(s)
    def rect(self, x0, y0, x1, y1, fill='none', stroke='none', sw=2, dash=None, rx=0, op=None):
        x, y = self.X(min(x0, x1)), self.Y(min(y0, y1))
        w, h = abs(x1 - x0) * self.s, abs(y1 - y0) * self.s
        a = f'<rect x="{x}" y="{y}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"'
        if dash: a += f' stroke-dasharray="{dash}"'
        if rx: a += f' rx="{rx}"'
        if op is not None: a += f' opacity="{op}"'
        self.e.append(a + '/>')
    def line(self, x0, y0, x1, y1, stroke=INK, sw=2, dash=None, cap='round', op=None, marker=None):
        a = f'<line x1="{self.X(x0)}" y1="{self.Y(y0)}" x2="{self.X(x1)}" y2="{self.Y(y1)}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="{cap}"'
        if dash: a += f' stroke-dasharray="{dash}"'
        if op is not None: a += f' opacity="{op}"'
        if marker: a += f' marker-end="url(#{marker})"'
        self.e.append(a + '/>')
    def path(self, pts, fill='none', stroke=INK, sw=2, dash=None, close=False, op=None, marker=None, join='round'):
        d = 'M' + ' L'.join(f'{self.X(x)},{self.Y(y)}' for x, y in pts) + (' Z' if close else '')
        a = f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="{join}" stroke-linecap="round"'
        if dash: a += f' stroke-dasharray="{dash}"'
        if op is not None: a += f' opacity="{op}"'
        if marker: a += f' marker-end="url(#{marker})"'
        self.e.append(a + '/>')
    def circle(self, x, y, r_px, fill='none', stroke='none', sw=2, op=None):
        a = f'<circle cx="{self.X(x)}" cy="{self.Y(y)}" r="{r_px}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"'
        if op is not None: a += f' opacity="{op}"'
        self.e.append(a + '/>')
    def text(self, x, y, t, size=26, fill=INK, anchor='start', weight='normal', halo=True, px=False, rot=None):
        cx, cy = (x, y) if px else (self.X(x), self.Y(y))
        lines = t.split('\n')
        out = []
        for i, ln in enumerate(lines):
            yy = cy + i * size * 1.32
            a = f'<text x="{cx}" y="{yy:.1f}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}"'
            if halo: a += f' paint-order="stroke" stroke="{PAPER}" stroke-width="{max(4, size // 4)}" stroke-linejoin="round"'
            if rot is not None: a += f' transform="rotate({rot} {cx} {cy})"'
            out.append(a + f'>{esc(ln)}</text>')
        self.e.append(''.join(out))
    def num(self, x, y, n, r=19, fill=RED):
        cx, cy = self.X(x), self.Y(y)
        self.e.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="#fff" stroke-width="3"/>'
                      f'<text x="{cx}" y="{cy + r * 0.38:.1f}" font-size="{int(r * 1.15)}" fill="#fff" text-anchor="middle" font-weight="bold">{n}</text>')
    def leader(self, x0, y0, x1, y1, stroke=INK, sw=1.6, dot=True):
        self.line(x0, y0, x1, y1, stroke=stroke, sw=sw)
        if dot: self.circle(x1, y1, 4, fill=stroke)
    def svg(self):
        defs = '''<defs>
<marker id="arR" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="%s"/></marker>
<marker id="arB" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="%s"/></marker>
<marker id="arK" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="%s"/></marker>
<pattern id="earth" width="14" height="14" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="14" height="14" fill="#e6d6b8"/><line x1="0" y1="0" x2="0" y2="14" stroke="#c8b48e" stroke-width="3"/></pattern>
<pattern id="wood" width="10" height="10" patternUnits="userSpaceOnUse"><rect width="10" height="10" fill="#d2ad72"/><line x1="0" y1="5" x2="10" y2="5" stroke="#9c7a45" stroke-width="2"/></pattern>
<pattern id="straw" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(30)"><rect width="8" height="8" fill="#e3cf86"/><line x1="0" y1="0" x2="0" y2="8" stroke="#b79c4a" stroke-width="2"/></pattern>
%s</defs>''' % (RED, BLUE, INK, ''.join(self.defs))
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" viewBox="0 0 {self.w} {self.h}" font-family="{FONT}">'
                + defs + ''.join(self.e) + '</svg>')
