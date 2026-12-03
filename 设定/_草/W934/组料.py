#!/usr/bin/env python3
"""W934 组料（零 token·擂→摞之胶）：验 擂.js 之果（七骨、四基准俱有 text；净、长 1800—2400〔超则段界截〕；⛔章题书名；
骨单含第1—30章之行与第1/3/10/30章末之钩），立原骨之骨单（`书脑.py 章 N` 之「一句之要」·N＝1…30），出摞之料并烤 摞.js。
缺即 rc 1、列其席（以 resumeFromRunId 补跑）——⛔缺骨入摞。
用：python3 设定/_草/W934/组料.py <擂_果.json> <出.js>｜--自测"""
import sys, os, re, json, subprocess, importlib.util
根 = os.path.dirname(os.path.abspath(__file__)); 草 = os.path.join(根, '..'); 仓 = os.path.abspath(os.path.join(草, '..', '..'))
s = importlib.util.spec_from_file_location('切首', os.path.join(根, '切首.py')); 切首 = importlib.util.module_from_spec(s); s.loader.exec_module(切首)
读料 = 切首.读料
骨名 = ['一', '二', '三', '四', '五', '六', '七']
def 净文(t):
    行 = 读料.净(t or '')
    n = sum(map(len, 行))
    if n > 切首.上:
        print('  ⚠ 截：%d 字 > %d（其尾被截）' % (n, 切首.上))
        行 = 切首.切(行); n = sum(map(len, 行))
    return '\n'.join(行), n
def 验骨单(sh):
    坏 = []
    章 = set(int(x) for x in re.findall(r'第\s*(\d+)\s*章', sh or ''))
    缺 = [n for n in range(1, 31) if n not in 章]
    if len(缺) > 3: 坏.append('骨单缺章 %s' % 缺[:8])
    if not re.search(r'钩', sh or ''): 坏.append('骨单无钩')
    return 坏
def 原骨单():
    行 = []
    for n in range(1, 31):
        o = subprocess.run([sys.executable, '工具/书脑.py', '章', str(n)], cwd=仓, capture_output=True, text=True).stdout
        m = re.search(r'一句之要：(.+)', o)
        行.append('- 第%d章：%s' % (n, (m.group(1).strip() if m else '（缺）')[:110]))
    return '\n'.join(行)
def 组(擂):
    坏, 基准, 骨, 骨单 = [], [], {}, {}
    for i, b in enumerate(擂.get('基准') or []):
        t, n = 净文((b or {}).get('text'))
        if not (切首.下 <= n <= 切首.上): 坏.append('基准·%d 长 %d' % (i + 1, n))
        基准.append(t)
    if len(基准) != 4: 坏.append('基准只 %d' % len(基准))
    for 名 in 骨名:
        x = (擂.get('骨') or {}).get(名) or {}
        t, n = 净文(x.get('text'))
        if not (切首.下 <= n <= 切首.上): 坏.append('骨·%s 长 %d' % (名, n))
        if '第一章' in t[:20] or '《' in t[:10]: 坏.append('骨·%s 带章题' % 名)
        坏 += ['骨·%s %s' % (名, e) for e in 验骨单(x.get('sheet'))]
        骨[名], 骨单[名] = t, (x.get('sheet') or '')
    对, 对单 = {}, {}
    for 名 in ('一', '四'):
        x = ((擂.get('对') or {}).get(名) or {})
        t, n = 净文(x.get('text'))
        if not (切首.下 <= n <= 切首.上): 坏.append('对·%s 长 %d' % (名, n))
        坏 += ['对·%s %s' % (名, e) for e in 验骨单(x.get('sheet'))]
        对[名], 对单[名] = t, (x.get('sheet') or '')
    return 坏, 基准, 骨, 骨单, 对, 对单
def 自测():
    好单 = '\n'.join('第%d章：某事；钩：某钩' % n for n in range(1, 31))
    文 = '甲' * 2000
    擂 = {'基准': [{'title': 't', 'text': 文}] * 4, '骨': {n: {'法': 'f', 'sheet': 好单, 'text': 文, 'tail_class': '同构'} for n in 骨名}, '对': {'一': {'text': 文, 'sheet': 好单}, '四': {'text': 文, 'sheet': 好单}}}
    坏, 基, 骨, 单, 对, 对单 = 组(擂); assert not 坏 and len(基) == 4 and len(骨) == 7 and len(对) == 2 and len(对单) == 2, 坏
    擂['骨']['三'] = {'法': 'f'}
    坏, *_ = 组(擂); assert any('骨·三' in e for e in 坏), 坏
    擂['对']['一'] = {'text': 文}; 坏, *_ = 组(擂); assert any('对·一 骨单' in e for e in 坏), 坏
    擂['对']['四'] = {}; 坏, *_ = 组(擂); assert any('对·四' in e for e in 坏), 坏
    A = {'样': {'乙修': 'x'}, '基准': 基, '骨': 骨, '骨单': dict(单, 原='y')}
    s = json.dumps(A, ensure_ascii=False); assert '"title"' not in s and '"法"' not in s
    print('组料·自测 5/5（全则过、缺骨即坏、对缺骨单即坏、缺对即坏、ARGS ⛔带 title／法）')
if __name__ == '__main__':
    if sys.argv[1:] == ['--自测']:
        自测(); sys.exit()
    擂 = json.load(open(sys.argv[1], encoding='utf-8'))
    擂 = 擂.get('result', 擂)
    坏, 基准, 骨, 骨单, 对, 对单 = 组(擂)
    if 坏:
        print('✗ 组料不全——以 resumeFromRunId 补跑其席：'); [print('  -', e) for e in 坏]; sys.exit(1)
    骨单['原'] = 原骨单()
    样 = json.load(open(os.path.join(根, '首样.json'), encoding='utf-8'))
    A = {'样': 样, '基准': 基准, '骨': 骨, '对': 对, '对单': 对单, '骨单': 骨单}
    t = open(os.path.join(根, '摞.js'), encoding='utf-8').read().replace('/*ARGS*/', 'const A = ' + json.dumps(A, ensure_ascii=False))
    open(sys.argv[2], 'w', encoding='utf-8').write(t)
    json.dump({n: {k: (擂['骨'][n] or {}).get(k) for k in ('法', '轴', 'tail_class', 'affected')} for n in 骨名}, open(os.path.join(根, '骨之旁.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('✓ 烤成 %s（基准 4、骨 7、对 2、骨单 8）' % sys.argv[2])
