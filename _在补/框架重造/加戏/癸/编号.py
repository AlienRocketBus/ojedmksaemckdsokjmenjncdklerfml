import re,os,shutil,glob
ORD=[f'{i:02d}' for i in range(1,36)]+['35b']+[f'{i:02d}' for i in range(36,48)]+['47b','48','49','50']
shutil.rmtree('章五定',ignore_errors=True); os.mkdir('章五定')
tot=0
for k,n in enumerate(ORD,1):
    s=open(f'章五/{n}.txt').read(); s=re.sub(r'^第\d+章',f'第{k}章',s); open(f'章五定/{k:02d}.txt','w').write(s)
    c=len(re.sub(r'\s','',s)); tot+=c
print(k,'章',tot)
