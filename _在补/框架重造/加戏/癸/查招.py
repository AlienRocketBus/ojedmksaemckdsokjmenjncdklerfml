#!/usr/bin/env python3
"""六十个读者嫌过的那些重复招数，拿数看：哪一章使了、全卷使了几章几回。
用法 python3 查招.py [章目录]（默认 章_末稿）。只报数，不替人判好坏。"""
import re,sys,glob,os
D=sys.argv[1] if len(sys.argv)>1 else '章_末稿'
os.chdir(os.path.dirname(os.path.abspath(__file__)))
T={}
for p in sorted(glob.glob(f'{D}/*.txt')):
    T[int(os.path.basename(p)[:2])]=open(p,encoding='utf-8').read()
招={
 '手心写字':r'手心里[^。]{0,8}(写|划|画|戳)|在[^。]{0,8}手(心|上)[^。]{0,6}(写|乱戳)',
 '捂嘴':r'捂(住|上|严|得死|在)[^。]{0,6}(嘴|口鼻)|连鼻子带嘴|嘴[^。]{0,3}捂',
 '憋气写身子':r'憋(住|不住|着)|胸口[^。]{0,10}(烧|顶|锁|拱|胀)|肋(骨|巴)[^。]{0,6}(往里|勒)|冒白点|冒金星',
 '后领子一把拎':r'后领子',
 '须子摸脸':r'(眉毛|鼻梁)[^。]{0,14}(嘴唇|鼻)',
 '往回提':r'(十[七八九]|廿[一二三四五六七]|那)(那)?(天|日)(夜里|早起|前晌|后晌|晌午|黑里)?[，,]?|那天|我认得(它|那)|这句话我听过|这一句我听过',
 '手绢':r'手绢','笔帽':r'笔帽','擦皮鞋':r'皮鞋','冷不冷':r'冷不冷|天冷','看表':r'看(了看)?表|手腕[^。]{0,4}看',
 '哪几个字':r'哪几个字|叫啥',
 '折成钱':r'一个院子|一条街|一间瓦房|停车场',
 '那一层缩':r'那一层[^。]{0,14}缩|缩了(进去|一截)',
 '没往心里去':r'没有(往心里去|细看|顾上(听|想)|当回事|在意)',
 '像跟一样':r'(跟|像)[^。，]{1,16}(一样|似的)|像是',
 '一下一下':r'一下，一下|一寸一寸|一截一截|一圈一圈|一根一根',
 '没有不字句':r'他没有[^。]{1,14}，他',
}
print('章目录',D,'章数',len(T),'字',sum(len(t) for t in T.values()))
for k,r in 招.items():
    c={n:len(re.findall(r,t)) for n,t in T.items()}
    c={n:v for n,v in c.items() if v}
    print(f'{k:　<8} {len(c):>2}章 {sum(c.values()):>3}回 ',' '.join(f'{n}:{v}' for n,v in c.items()))
print('—章末一句（字数）')
短=0
for n,t in T.items():
    L=[x for x in t.strip().split('\n') if x.strip()]
    e=L[-1]
    s=len(e)
    if s<=16: 短+=1
    print(f'{n:02d}[{s}]{e[-40:]}')
print('末段不满十七字的章：',短)
节=0;短节=0
for n,t in T.items():
    for b in t.split('---'):
        L=[x for x in b.strip().split('\n') if x.strip()]
        if L:
            节+=1; 短节+= len(L[-1])<=16
print('小节',节,'短句收的',短节)
