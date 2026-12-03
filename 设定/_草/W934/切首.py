#!/usr/bin/env python3
"""W934 切首：第1章之首约二千字（段界切·净同 读料.py：去章题、书名、＊、亮点）——S1 一摞之选之样。
出 首样.json：{乙修, A1, 原稿, 平铺}。用：python3 设定/_草/W934/切首.py｜--自测"""
import sys, os, re, json, importlib.util
根 = os.path.dirname(os.path.abspath(__file__)); 草 = os.path.join(根, '..'); 仓 = os.path.abspath(os.path.join(草, '..', '..'))
s = importlib.util.spec_from_file_location('读料', os.path.join(草, 'W930', '读料.py')); 读料 = importlib.util.module_from_spec(s); s.loader.exec_module(读料)
下, 上 = 1800, 2400
def 切(行们):
    出, 数 = [], 0
    for l in 行们:
        if 数 >= 2000 or (数 >= 下 and 数 + len(l) > 上): break
        出.append(l); 数 += len(l)
    return 出
def 首章(p):
    t = open(p, encoding='utf-8').read()
    段 = re.split(r'(?m)^# 第', t)
    return 段[1] if len(段) > 1 else t
def 诸样():
    平 = json.load(open(os.path.join(草, 'W930', '量具_结果.json'), encoding='utf-8'))['平铺文']['ch1']
    源 = {'乙修': open(os.path.join(仓, '二稿', '镇冢秘术_第一章_地窖.md'), encoding='utf-8').read(),
          'A1': '# 第' + 首章(os.path.join(草, 'W932', '稿', 'A1.md')),
          '原稿': open(os.path.join(仓, '正文', '镇冢秘术_第一章_地窖.md'), encoding='utf-8').read(),
          '平铺': 平}
    return {k: '\n'.join(切(读料.净(v))) for k, v in 源.items()}
if __name__ == '__main__':
    样 = 诸样()
    数 = {k: len(v.replace('\n', '')) for k, v in 样.items()}
    if sys.argv[1:] == ['--自测']:
        assert all(1500 <= n <= 上 for n in 数.values()), 数
        assert all('第一章' not in v and '《' not in v[:10] for v in 样.values())
        print('切首·自测 1/1（四样俱在 1500—%d 字、去章题书名）%s' % (上, 数)); sys.exit()
    json.dump(样, open(os.path.join(根, '首样.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('✓ 首样.json', 数)
