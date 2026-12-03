#!/usr/bin/env python3
"""约单之写席本（後续总法 环0·甲·「写席本只列⛔触之物与词，⛔写谜底」；W932 独立设计 wf_995f6f0f-96c 之议）：
取 `书脑.py 约 起 止` 之出，只留 一 守锚、二（甲）後揭之词、三 称谓之独、四 年月之锚、五 地理之距、六 物之形、七 护／锁／留，
与「附 canon 之禁」中 ch1 权威诸条（F001—F006、F024、F048）；删 二（乙）（丙）、八、九、十、十一 与 附 之余（俱涉後文之事）。
末附总编辑之裁（W932 判据0：殡在年头上）。负测：出文中「玄微」「霍钧暗线」「终局」「师父临终」0 见。
用：python3 设定/_草/W932/写席本.py 起 止 > 出.md｜--自测"""
import sys, re, subprocess, os
仓 = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
留节 = ('一', '二', '三', '四', '五', '六', '七')
留canon = re.compile(r'^\s*F0(0[1-6]|24|48)_')
文风之禁 = ('F007', 'F008', 'F010', 'F011', 'F013')   # 1203 作者令：禁字、禁式、禁描述之规俱破——写席本⛔列
禁 = ['玄微', '霍钧暗线', '终局', '师父临终']
def 出(起, 止):
    t = subprocess.run([sys.executable, '工具/书脑.py', '约', str(起), str(止)], cwd=仓, capture_output=True, text=True).stdout
    行们, 今节, 二之段 = [], None, None
    for l in t.split('\n'):
        m = re.match(r'^\s*── (\S+) ', l)
        if m:
            今节 = m.group(1); 二之段 = None
            if 今节 in 留节 or 今节 == '附':
                行们.append(l)
            continue
        if l.startswith('════'):
            行们.append('════ 约单·写席本（第 %s—%s 章·只列⛔触之物与词·⛔谜底）════' % (起, 止)); continue
        if 今节 == '二':
            m2 = re.match(r'^\s*（([甲乙丙])）', l)
            if m2: 二之段 = m2.group(1)
            if 二之段 == '甲': 行们.append(l)
        elif 今节 in 留节:
            行们.append(re.sub(r'（剧情庭[^）]*）', '', l))   # 来源之名（如「终局庭_510」）⛔入写席本
        elif 今节 == '附' and 留canon.search(l) and not any(f in l for f in 文风之禁):
            行们.append(l)
    行们 += ['', '  ── 总编辑之裁 ──', '    年月之锚：爷爷之死与殡在「年头上」（103:328、12:173、圣经:2185）——⛔书殡时为腊月、年根；往年之腊月（电话之忆）不涉。',
             '    称谓：「衍娃子」唯爷爷（及来人学爷爷之口）；「衍娃」⛔用（59:45 首现）。地名：⛔直书，只作「那个地名」（13 章方写出）。']
    s = '\n'.join(行们)
    残 = [w for w in 禁 if w in s]
    if 残: raise SystemExit('✗ 写席本泄底：%s' % 残)
    return s
if __name__ == '__main__':
    if sys.argv[1:] == ['--自测']:
        s = 出(1, 3)
        assert '── 一 ' in s and '── 七 ' in s and 'F001_' in s and '（乙）' not in s and '── 十一' not in s, s[:500]
        print('写席本·自测 1/1（留一至七、二甲、ch1 canon；删二乙丙、八至十一、附余；禁串 0）'); sys.exit()
    print(出(int(sys.argv[1]), int(sys.argv[2])))
