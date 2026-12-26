import os,re,glob
D='工/'
def rd(n): return open(D+n+'.txt').read().strip()+'\n'
def body(t): return '\n'.join(t.split('\n')[2:]).strip()
# 24 拆
t=rd('24'); i=t.index('井底是一条河，'); head=t[:i].rstrip(); head=re.sub(r'\n== [^\n]*$','',head)
def cut(t,mark,sep,ti1,ti2,da2):
    """在 mark 后头那道 sep 处断开；后半自成一章，头一段作开篇"""
    i=t.index(mark)+len(mark); j=t.index(sep,i); assert j-i<200,(ti2,t[i:j])
    h=t[:j].rstrip()+'\n'; h=re.sub('^题：[^\n]*','题：'+ti1,h,count=1)
    r=t[j+len(sep):].strip().split('\n')
    return h, f'题：{ti2}\n日期：{da2}\n== 开篇\n{r[0]}\n== 〇\n'+'\n'.join(r[1:])+'\n'
head=head.replace('日期：正月廿六，后半夜·余九股（东北股，烫）','日期：正月廿五夜至廿六，后半夜·余九股（东北股，烫）',1)+'\n'
sheep,faces=cut(head,'「他得描上好几年。」','== 〇\n','头羊','今夜以后，无','正月廿六，后半夜·余九股（东北股，烫）')
river='题：一河的钱\n日期：正月廿六，天亮以前·余九股（东北股，烫）\n== 开篇\n'+t[i:]
m15=rd('15').rstrip()+'\n== 〇\n'+body(rd('16')).replace('== 开篇\n','',1)+'\n'
m15=m15.replace('日期：正月廿一夜·余九股','日期：正月廿一夜至廿三晌午·余九股',1)
m18=rd('18').replace('题：二百六','题：柜子',1).rstrip()+'\n== 〇\n'+body(rd('19')).replace('== 开篇\n','',1)+'\n'
m18=re.sub('日期：[^\n]*','日期：正月廿三夜至廿四，天擦黑·余九股',m18,count=1)
out=[]
for n in range(3,15): out.append(rd(f'{n:02d}'))
out+= [m15,rd('17'),m18,rd('20'),rd('21'),rd('22'),rd('23'),sheep,faces,river]
a31,b31=cut(rd('31'),'他往回抽手，没有抽动。','== 一个院子\n','三十五年','不急','正月廿七，后晌四点二十·余九股（东北股，烫）')
a33,b33=cut(rd('33'),'等着给他。','== 六顶\n','当面','六顶','正月廿七，后晌·余八股')
a36,b36=cut(rd('36'),'雪上没有一点声音。','== 朝里\n','剪你的','朝外的','正月廿九夜·余八股')
SP={31:[a31,b31],33:[a33,b33],36:[a36,b36]}
for n in range(25,40): out+=SP.get(n,None) or [rd(str(n))]
out+=[rd('40a'),rd('40b'),rd('41'),rd('42')]
os.makedirs('章三',exist_ok=True)
for f in glob.glob('章三/*'): os.remove(f)
for k,t in enumerate(out,3):
    # 钩并进上一场：同一章当中的“== 钩”后头还有场的，改成普通场
    p=t.split('\n== ')
    t2=p[0]
    for q in range(1,len(p)):
        s=p[q]
        if s.startswith('钩\n') and q<len(p)-1: s='〇钩\n'+s[2:]
        t2+='\n== '+s
    open(f'章三/{k:02d}.txt','w').write(t2)
    print(k,t2.split('\n')[0][2:],len(t2),end='｜')
