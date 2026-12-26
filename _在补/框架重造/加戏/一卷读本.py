# 稿/卷01.md + 正文新 → 一卷一章一个文件（给盲看的人）：一卷读本.py 目标目录
import re,os,sys
def 合(L):   # 开篇接头一场、末一场接钩，不断开；场与场之间才断
    return L[0]+'\n\n'+'\n\n---\n\n'.join(L[1:-1])+'\n\n'+L[-1]
D=sys.argv[1]; os.makedirs(D,exist_ok=True)
for n,f in ((1,'../正文新/第001章_不死药.md'),(2,'../正文新/第002章_提灯人.md')):
    open(f'{D}/{n:02d}章.txt','w').write(open(f,encoding='utf8').read())
t=open('稿/卷01.md',encoding='utf8').read(); n=2; tot=0
for m in re.finditer(r'^#### 第0*(\d+)章 (.*?) *〔.*?\n(.*?)(?=^#### |\Z)',t,re.M|re.S):
    n+=1; x=m.group(3); 段=[]
    段.append(re.search(r'^- \*\*开篇\*\*：(.*)$',x,re.M).group(1))
    k=re.search(r'^- \*\*场次\*\*：.*?\n(.*?)(?=^- \*\*)',x,re.M|re.S).group(1)
    for l in k.split('\n'):
        l=l.strip()
        if l: 段.append(re.sub(r'^\d+\. [^：「」]{0,30}（约[^）]*字）：','',l))
    段.append(re.search(r'^- \*\*钩\*\*：(.*?)(?=^- \*\*|\Z)',x,re.M|re.S).group(1).strip())
    s=合(段).replace('¶','\n\n'); assert '（约' not in s,n
    s=f'第{n}章 {m.group(2).strip()}\n\n{s}\n'; tot+=len(s)
    open(f'{D}/{n:02d}章.txt','w',encoding='utf8').write(s)
print(n,tot)
