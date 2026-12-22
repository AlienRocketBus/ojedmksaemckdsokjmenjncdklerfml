#!/usr/bin/env python3
"""同步核（1222 作者令「书脑一定要做到及时更新……新弄出来的东西跟书脑不一致，那书脑就废了」·书脑令70）。
书脑里凡在设定之部写着「某一句（第N章）」的，第N章之〔章〕〔录〕（已重写之章连正文）里须真有那一句；没有，就是设定与剧情对不上。
  python3 工具/同步核.py          列出对不上的
  python3 工具/同步核.py --验     与 九鼎镇气/同步核_账.json 比：账外新出一条即红（账只许减）
  python3 工具/同步核.py --记     把此刻对不上的记为账（治了一批之后跑；条数不许比旧账多）
  python3 工具/同步核.py --备     书脑存一份备份：九鼎镇气/书脑备份/书脑_月日.md.xz（一日一份，留近三十份；全史另在 git）
  python3 工具/同步核.py --自测
第二张网（1222 加细；上一张只认「第N章「…」」紧挨着写的，写成「第N章某处怎样怎样，某人说：「…」」的全漏过去了，报绿不等于真落了）：
  一句话前头最近的那个「第N章」当它的章；这句话要是**哪一章都没有**，就是定了没落，列出来。注明 旧／拟／作废／删 的不算。
补丁之关（1222 作者令「修改的过程中又出现新的问题，这是最可怕的事情」·书脑令71）：每一章的章案留一个指纹在 九鼎镇气/补丁账.json；章案改过一个字而没有重新查过那一章，--验 即红。
  python3 工具/同步核.py --补 N 立了=… 搜过=… 凭啥=… 旁人=… 前后=…     改完第 N 章章案、照五问查过以后记
    立了＝新添的话里立了哪几样新的事（谁、什么东西、什么时辰、在哪儿）；搜过＝每一样拿去全书搜，前头说过没有、后头用着没有；
    凭啥＝说这话的人凭什么知道；旁人＝旁边的人、最省事的那条路，堵上没有；前后＝从上一章末走到下一章头又走了一遍，看见了什么。
另：书脑〔改·可回扣之原句〕表里的句子，须逐字在第1、2章正文里（正文改了，表要跟着改）。
只看书脑两处是否一致，与怎么写书无涉。"""
import re, sys, os, json, glob
根 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
脑 = os.path.join(根, '九鼎镇气', '书脑.md')
账档 = os.path.join(根, '九鼎镇气', '同步核_账.json')
补账 = os.path.join(根, '九鼎镇气', '补丁账.json')
五问 = ('立了', '搜过', '凭啥', '旁人', '前后')
略 = ('〔改·', '〔录·', '〔联·', '〔总·', '〔纲·嫁接', '〔纲·胜者', '〔纲·张力', '〔史·前史年表')
略题 = ('待裁', '已结案', '下两章要接的线', '须改者')

def 净(s): return re.sub(r'[，。、；：！？…—“”‘’「」『』\s（）()·*《》〔〕]', '', s)

def 拆(文):
    章, 设, cur, 节 = {}, [], None, ''
    for i, l in enumerate(文.split('\n')):
        m = re.match(r'^#{1,5} .*〔(章|录)·(\d+)〕\s*$', l)
        if m: cur = int(m[2])
        elif re.match(r'^#{1,5} ', l):
            cur = None; q = re.search(r'(〔[^〕]+〕)\s*$', l); 节 = q[1] if q else l.strip('# ')
        if cur: 章.setdefault(cur, []).append(l)
        else: 设.append((i + 1, 节, l))
    return {k: 净('\n'.join(v)) for k, v in 章.items()}, 设

def 核(文, 正文=None):
    章, 设 = 拆(文)
    for n, t in (正文 or {}).items(): 章[n] = 章.get(n, '') + 净(t)
    出, 见 = [], set()
    for ln, 节, l in 设:
        if any(x in 节 for x in 略) or any(x in 节 for x in 略题) or re.search(r'〔卷·[^〕]+·(裁|嵌合)〕', 节): continue
        for m in re.finditer(r'「([^「」]{5,40})」', l):
            q = 净(m[1])
            if len(q) < 5: continue
            a = re.match(r'\s*[（(]\s*第?(\d{1,3})(?:[—、](\d{1,3}))?章', l[m.end():m.end() + 14]) or \
                re.search(r'第(\d{1,3})(?:[—、](\d{1,3}))?章[^。；「」]{0,8}$', l[max(0, m.start() - 16):m.start()])
            if not a: continue
            c, d = int(a[1]), int(a[2] or a[1])
            if c not in 章: continue
            域 = range(c, d + 1) if c <= d < c + 31 else [c]
            片 = [q[j:j + 5] for j in range(max(1, len(q) - 4))]
            if max(sum(x in 章.get(k, '') for x in 片) / len(片) for k in 域) >= 0.34: continue
            k = '%d|%s' % (c, q[:12])
            if k in 见: continue
            见.add(k); 出.append((k, ln, 节, m[1]))
    return 出

def 细核(文, 正文=None):
    """第二张网：设定里某一句前头最近的「第N章」管着它，而全书没有一章有这一句。"""
    章, 设 = 拆(文)
    for n, t in (正文 or {}).items(): 章[n] = 章.get(n, '') + 净(t)
    全 = ''.join(章.values()); 出, 见 = [], set()
    for ln, 节, l in 设:
        if '〔' not in 节 or any(x in 节 for x in 略) or any(x in 节 for x in 略题) or re.search(r'〔卷·[^〕]+·(裁|嵌合|写法)〕', 节): continue
        空 = re.sub(r'「[^「」]*」', lambda m: '「' + '□' * (len(m[0]) - 2) + '」', l)
        for m in re.finditer(r'「([^「」]{5,60})」', l):
            q = 净(m[1]); 前 = 空[max(0, m.start() - 160):m.start()]
            if len(q) < 5: continue
            a = list(re.finditer(r'第(\d{1,3})(?:[—、](\d{1,3}))?章', 前))
            if not a: continue
            a = a[-1]; 间 = 前[a.end():]
            if re.search(r'[；。\n|]', 间) or re.search(r'拟|旧|作废|删|不写|不出|律名|见〔', 间): continue
            片 = [q[j:j + 5] for j in range(max(1, len(q) - 4))]
            if sum(x in 全 for x in 片) / len(片) >= 0.5: continue
            k = '%d|%s' % (int(a[1]), q[:12])
            if k in 见: continue
            见.add(k); 出.append((k, ln, 节, m[1]))
    return 出

def 读正文():
    出 = {}
    for n in range(1, 289):
        f = os.path.join(根, '九鼎镇气', '正文', '_脑', '第%03d章_逻辑核查.md' % n)
        if os.path.exists(f) and '主坐' in open(f, encoding='utf8').read(900):
            g = glob.glob(os.path.join(根, '九鼎镇气', '正文', '第%03d章*.md' % n))
            if g: 出[n] = open(g[0], encoding='utf8').read()
    return 出

def 核原句(文, 取=None):
    """〔改·可回扣之原句〕表里每一句，须逐字在那一章的正文里。"""
    m = re.search(r'^#{2,6} [^\n]*〔改·可回扣之原句〕\s*$', 文, re.M); 坏 = []
    if not m: return 坏
    段 = 文[m.end():]; e = re.search(r'^#{1,6} ', 段, re.M); 段 = 段[:e.start()] if e else 段
    for l in 段.split('\n'):
        a = re.match(r'\| (\d+) \| (.+?) \|', l)
        if not a: continue
        n = int(a[1])
        if 取: t = 取(n)
        else:
            g = glob.glob(os.path.join(根, '九鼎镇气', '正文', '第%03d章*.md' % n)); t = open(g[0], encoding='utf8').read() if g else ''
        for q in re.findall(r'「([^「」]+)」', a[2]):
            if 净(q) not in 净(t): 坏.append((n, q))
    return 坏

def 章指纹(文):
    import hashlib
    出 = {}
    for m in re.finditer(r'^#### [^\n]*〔章·(\d+)〕[^\n]*$', 文, re.M):
        e = re.search(r'^#{1,4} ', 文[m.end():], re.M)
        出[str(int(m[1]))] = hashlib.sha256((文[m.start():m.end() + e.start()] if e else 文[m.start():]).strip().encode()).hexdigest()[:12]
    return 出

def 核补(文, 账):
    """章案的指纹跟账上的不同（改过没重查）、或五问缺一问的，列出来。"""
    出 = []
    for n, f in 章指纹(文).items():
        a = 账.get(n)
        if not a or a['指纹'] != f: 出.append((n, '章案改过，没有照五问重查'))
        elif a['验'] != '基线' and any(len(净(a['验'].get(q, ''))) < 4 for q in 五问): 出.append((n, '五问缺：' + '、'.join(q for q in 五问 if len(净(a['验'].get(q, ''))) < 4)))
    return 出

def 记补(a):
    import datetime
    文 = open(脑, encoding='utf8').read(); 指 = 章指纹(文)
    账 = json.load(open(补账, encoding='utf8')) if os.path.exists(补账) else {n: {'指纹': f, '日': '1222', '验': '基线'} for n, f in 指.items()}
    i = a.index('--补'); n = a[i + 1]; 验 = dict(x.split('=', 1) for x in a[i + 2:] if '=' in x)
    if n not in 指: print('✗ 没有第%s章' % n); return 1
    缺 = [q for q in 五问 if len(净(验.get(q, ''))) < 4]
    if 缺: print('✗ 五问没有答全：' + '、'.join(缺)); return 1
    账[n] = {'指纹': 指[n], '日': datetime.datetime.now().strftime('%m%d'), '验': {q: 验[q] for q in 五问}}
    json.dump(dict(sorted(账.items(), key=lambda x: int(x[0]))), open(补账, 'w', encoding='utf8'), ensure_ascii=False, indent=1); print('记 第%s章' % n); return 0

def 自测():
    文 = '#### 甲 〔律·甲〕\n「山崩钟应你听见了」（第2章）\n「水后头是我不是水」（第1章）\n#### 第1章 子 〔章·001〕\n「水后头是我，不是水。」\n#### 第2章 丑 〔章·002〕\n无\n'
    r = 核(文); 好 = [x[0] for x in r] == ['2|山崩钟应你听见了']
    好 = 好 and not 核(文.replace('\n无\n', '\n山崩，钟应，你听见了\n'))
    细 = '#### 甲 〔律·甲〕\n读者之惊：第2章老汉蹲在泉边看人接水，说了一句：「这一回不算大漫过半个村」；第1章另有一句：「水后头是我不是水」。\n第2章旧稿里有一句：「这一句早就不要它了」\n#### 第1章 子 〔章·001〕\n「水后头是我，不是水。」\n#### 第2章 丑 〔章·002〕\n无\n'
    好 = 好 and [x[0] for x in 细核(细)] == ['2|这一回不算大漫过半个村'] and not 细核(细.replace('\n无\n', '\n这一回不算大，漫过半个村\n'))
    表 = '##### 附 〔改·可回扣之原句〕\n| 章 | 原句 | 扣 |\n|---|---|---|\n| 1 | 「水后头是我」「不是水」 | 2 |\n##### 下\n'
    好 = 好 and not 核原句(表, lambda n: '水，后头是我。不是水。') and 核原句(表, lambda n: '水后头是你') == [(1, '水后头是我'), (1, '不是水')]
    指 = 章指纹(文); 满 = {q: '查过了没有事' for q in 五问}
    账 = {'1': {'指纹': 指['1'], '验': '基线'}, '2': {'指纹': 指['2'], '验': 满}}
    好 = 好 and not 核补(文, 账) and [x[0] for x in 核补(文.replace('\n无\n', '\n有\n'), 账)] == ['2'] and [x[0] for x in 核补(文, {**账, '2': {'指纹': 指['2'], '验': {**满, '旁人': ''}}})] == ['2'] and [x[0] for x in 核补(文, {'1': 账['1']})] == ['2']
    print('自测', '✓' if 好 else '✗'); return 0 if 好 else 1

def 备():
    import lzma, datetime
    夹 = os.path.join(根, '九鼎镇气', '书脑备份'); os.makedirs(夹, exist_ok=True)
    料 = open(脑, 'rb').read(); 名 = os.path.join(夹, '书脑_%s.md.xz' % datetime.datetime.now().strftime('%Y%m%d'))
    open(名, 'wb').write(lzma.compress(料, preset=6))
    assert lzma.decompress(open(名, 'rb').read()) == 料
    for 旧 in sorted(glob.glob(os.path.join(夹, '书脑_*.md.xz')))[:-30]: os.remove(旧)
    print('备份', os.path.relpath(名, 根), os.path.getsize(名)); return 0

def main(a):
    if '--备' in a: return 备()
    if '--自测' in a: return 自测()
    if '--补' in a: return 记补(a)
    文 = open(脑, encoding='utf8').read(); 正 = 读正文(); r = 核(文, 正)
    有 = {x[0] for x in r}; r += [x for x in 细核(文, 正) if x[0] not in 有]
    坏 = 核原句(文)
    for n, q in 坏: print('✗ 回扣之原句，第%d章正文里没有：「%s」' % (n, q))
    旧 = json.load(open(账档, encoding='utf8')) if os.path.exists(账档) else None
    if '--记' in a:
        if 旧 is not None and len(r) > len(旧): print('✗ 比旧账多：%d＞%d，先治' % (len(r), len(旧))); return 1
        json.dump(sorted(x[0] for x in r), open(账档, 'w', encoding='utf8'), ensure_ascii=False, indent=0); print('记', len(r)); return 0
    if '--验' in a:
        新 = [x for x in r if x[0] not in set(旧 or [])]
        for k, ln, 节, q in 新: print('✗ 设定写了、那一章没有：第%s章「%s」（书脑:%d %s）' % (k.split('|')[0], q, ln, 节))
        补 = 核补(文, json.load(open(补账, encoding='utf8')) if os.path.exists(补账) else {})
        for n, 话 in 补: print('✗ 第%s章：%s（python3 工具/同步核.py --补 %s 立了=… 搜过=… 凭啥=… 旁人=… 前后=…）' % (n, 话, n))
        print('✓ 同步核：设定与章案相合（账上待落 %d 条）；章案改过的都照五问重查过' % len(r) if not 新 and not 补 else '✗ 同步核：账外 %d 条，没有重查的章 %d 章' % (len(新), len(补))); return 1 if 新 or 坏 or 补 else 0
    for k, ln, 节, q in r: print('第%s章「%s」｜书脑:%d %s' % (k.split('|')[0], q, ln, 节))
    print('共', len(r)); return 0
if __name__ == '__main__': sys.exit(main(sys.argv[1:]))
