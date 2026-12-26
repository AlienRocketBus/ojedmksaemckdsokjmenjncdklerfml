# 减法六并掉的章：指着它们的号一把换过来（只动引用，不动章头）
import re,glob,os
H=os.path.dirname(os.path.abspath(__file__))
M={48:47,57:58,61:62,72:71,81:80,83:332,97:96,105:99,351:131,352:135,138:139,144:142,190:191,382:209,229:230,245:391,250:392,268:270,283:284,309:308}
c=0
for f in sorted(glob.glob(H+'/../稿/卷*.md')):
    L=open(f,encoding='utf8').read().split('\n')
    for i,l in enumerate(L):
        if l.startswith('#### '): continue
        def 组(m):
            s=re.sub(r'\d+',lambda k:str(M.get(int(k[0]),int(k[0]))),m[0])
            return re.sub(r'(?<!\d)(\d+)(?:、\1(?!\d))+',r'\1',s)
        if re.match(r'^  \d+\. |^- \*\*(开篇|钩|日期|只记)',l):
            n=re.sub(r'第\d+(?:、\d+)*章',组,l)
        else:
            n=re.sub(r'(?:第)?\d+(?:[、/—]\d+)*章',组,l)
            n=re.sub(r'（\d+(?:[、—]\d+)*(?=[）；，→：])',组,n); n=re.sub(r'(?<=跨卷)\d+(?:、\d+)*',组,n); n=re.sub(r'(?<=→)\d+(?:、\d+)*(?=章|（|$|；|：)',组,n); n=re.sub(r'(?<=、)\d+(?=（|）)',组,n)
        if n!=l: c+=1; L[i]=n
    open(f,'w',encoding='utf8').write('\n'.join(L))
print('改了',c,'行')
left=[]
for f in glob.glob(H+'/../稿/卷*.md'):
    for l in open(f,encoding='utf8'):
        for g in M:
            for m in re.finditer(r'(?<!\d)%d(?!\d)'%g,l):
                a=l[max(0,m.start()-10):m.end()+6]
                if not re.search(r'·0*%d·'%g,a) and re.search('章|跨卷|→|（|）',a): left.append((g,a.strip()))
print('剩',len(left)); print(left[:40])
