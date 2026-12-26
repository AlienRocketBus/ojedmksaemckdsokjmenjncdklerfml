import glob,re,difflib
L=[]
for p in sorted(glob.glob('章/*.txt')):
    n=int(p[-6:-4])
    for x in re.split(r'(?<=[。！？])|\n',open(p,encoding='utf-8').read()):
        x=x.strip()
        if len(x)>=14: L.append((n,x))
print(len(L))
out=[]
for i in range(len(L)):
    a=set(L[i][1])
    for j in range(i+1,len(L)):
        b=L[j][1]
        if abs(len(b)-len(L[i][1]))>10: continue
        if len(a&set(b))<0.7*len(a): continue
        r=difflib.SequenceMatcher(None,L[i][1],b,autojunk=False).ratio()
        if r>=0.72: out.append((r,L[i],L[j]))
out.sort(reverse=True)
open('重句.txt','w',encoding='utf-8').write('\n'.join(f'{r:.2f} {a[0]}｜{a[1]}\n     {b[0]}｜{b[1]}' for r,a,b in out))
print(len(out),'对')
