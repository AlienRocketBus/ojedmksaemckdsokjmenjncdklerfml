# 稿里指着已并掉的章的号，改成它前头那一章：（12、14）这样的括号组，和「…、14章」这样的串
import re,glob,os
H=os.path.dirname(os.path.abspath(__file__)); F=sorted(glob.glob(H+'/../稿/卷*.md'))
od=[1,2]
for f in F: od+=[int(x) for x in re.findall(r'^#### 第0*(\d+)章',open(f,encoding='utf8').read(),re.M)]
have=set(od)
def M(n):
    if n in have or n>288 or n<1: return n
    while n not in have: n-=1
    return n
def 串(m):
    s=m[0]; out=re.sub(r'\d+',lambda k:str(M(int(k[0]))),s)
    out=re.sub(r'(?<!\d)(\d+)(?:、\1(?!\d))+',r'\1',out); return out
c=0
for f in F:
    L=open(f,encoding='utf8').read().split('\n')
    for i,l in enumerate(L):
        if re.match(r'^  \d+\. |^- \*\*(开篇|钩|日期|只记)',l): 
            n=re.sub(r'（第\d+(?:、\d+)*章',串,l)
        else:
            n=re.sub(r'(?:第)?\d+(?:[、/—]\d+)*章',串,l); n=re.sub(r'（\d+(?:[、—]\d+)*(?=[）；，→])',串,n); n=re.sub(r'(?<=跨卷)\d+(?:、\d+)*',串,n); n=re.sub(r'(?<=→)\d+(?:、\d+)*(?=章|（|$)',串,n)
        if n!=l: c+=1; L[i]=n
    open(f,'w',encoding='utf8').write('\n'.join(L))
print('改了',c,'行；没有的旧号：',[n for n in range(3,289) if n not in have][:60])
