# 用法：python3 造.py 1        照「刀_卷NN.py」里的刀，从书脑现文造出这一卷的新章案，写到 卷NN.md；书脑一个字不动
import re,sys,json,importlib.util,os
R='/home/user/ojedmksaemckdsokjmenjncdklerfml'
H=os.path.dirname(os.path.abspath(__file__))
v=int(sys.argv[1]); V=[(3,30),(31,58),(59,94),(95,124),(125,136),(137,162),(163,194),(195,224),(225,256),(257,288)]
a,z=V[v-1]
t=open(R+'/九鼎镇气/书脑.md',encoding='utf8').read()
ch={}
for c in range(a,z+1):
    m=re.search(r'^#### 第0*%d章[^\n]*〔章·%03d〕.*?(?=^#{2,4} |\Z)'%(c,c),t,re.M|re.S); ch[c]=m.group(0)
import glob
for f in sorted(glob.glob(H+'/整_卷%02d_*.md'%v)):   # 整章重写的，先换上，再下刀
    for m in re.finditer(r'^#### 第0*(\d+)章.*?(?=^#### |\Z)',open(f,encoding='utf8').read(),re.M|re.S): ch[int(m.group(1))]=m.group(0).rstrip('\n')+'\n\n\n'
s=importlib.util.spec_from_file_location('刀',H+'/刀_卷%02d.py'%v); d=importlib.util.module_from_spec(s); s.loader.exec_module(d)
bad=0; n=0
for c,o,w in d.P:
    if isinstance(o,tuple):
        i=ch[c].find(o[0]); j=ch[c].find(o[1],i+len(o[0]))
        if ch[c].count(o[0])!=1 or i<0 or j<0: print('✗ 第%d章 段首%d：%s'%(c,ch[c].count(o[0]),o[0][:50])); bad+=1; continue
        o=ch[c][i:j+len(o[1])]
    k=ch[c].count(o)
    if k!=1: print('✗ 第%d章 命中%d：%s'%(c,k,o[:60])); bad+=1; continue
    ch[c]=ch[c].replace(o,w); n+=1
for rx,rep,chs in getattr(d,'G',[]):   # 一个说法全卷换掉
    for c in chs:
        if c in ch: ch[c]=re.sub(rx,rep,ch[c])
for c in getattr(d,'DEL',[]): ch.pop(c)
# 全书合拢的刀，在一卷的刀都下完以后再下（合拢刀.py 里 PP=[(卷,章,原句,换成)]）
for F2 in ('合拢刀.py','合拢刀二.py','合拢刀三.py','合拢刀四.py','合拢刀五.py','合拢刀六.py','合拢刀七.py','合拢刀八.py','合拢刀九.py','合拢刀十.py','合拢刀十一.py'):
    if not os.path.exists(H+'/'+F2): continue
    s=importlib.util.spec_from_file_location('合',H+'/'+F2); e=importlib.util.module_from_spec(s); s.loader.exec_module(e)
    pn=0
    for vv,c,o,w in e.PP:
        if vv!=v: continue
        k=ch[c].count(o) if c in ch else -1
        if k!=1: print('✗合 第%s章 命中%d：%s'%(c,k,o[:70])); bad+=1; continue
        ch[c]=ch[c].replace(o,w); pn+=1
    print(F2,pn)
print('下了',n,'刀，没对上',bad)
od=list(ch)
for c,b in getattr(d,'ORDER_AFTER',{}).items(): od.remove(c); od.insert(od.index(b)+1,c)
open(H+'/卷%02d.md'%v,'w',encoding='utf8').write('\n'.join(ch[c] for c in od))
for w in getattr(d,'BAN',[]):
    for c,x in ch.items():
        for m in re.finditer(w,x): print('还有旧话',c,w,'｜',x[max(0,m.start()-25):m.end()+25].replace('\n','/'))
