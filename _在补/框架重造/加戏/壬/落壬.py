import glob,os,sys,re
B='/home/user/ojedmksaemckdsokjmenjncdklerfml/_在补/框架重造/'
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
for f in glob.glob(out+'/*.txt'): os.remove(f)
tot=0
for n,p in ((1,'正文新/第001章_不死药.md'),(2,'正文新/第002章_提灯人.md')):
    t=open(B+p).read(); t=re.sub(r'^# *','',t); open(f'{out}/{n:02d}章.txt','w').write(t); tot+=len(t)
for f in sorted(glob.glob(B+'加戏/壬/章三/*.txt')):
    n=int(os.path.basename(f)[:2]); L=open(f).read().strip().split('\n')
    ti=L[0].split('：',1)[1]; da=L[1].split('：',1)[1]
    secs=[];cur=None
    for l in L[2:]:
        if l.startswith('== '): cur=[l[3:],[]]; secs.append(cur)
        elif l.strip(): cur[1].append(l)
    blocks=[]
    for i,(h,b) in enumerate(secs):
        if h in ('钩','〇钩') or i==1: blocks[-1]+=b
        else: blocks.append(list(b))
    s=f'第{n}章 {ti}\n\n{da}\n\n'+'\n\n---\n\n'.join('\n\n'.join(b) for b in blocks)+'\n'
    s=s.replace('『','‘').replace('』','’').replace('「','“').replace('」','”')  # 统一引号，跟头两章一样
    open(f'{out}/{n:02d}章.txt','w').write(s); tot+=len(s)
print(len(glob.glob(out+'/*.txt')),tot)
