import re,subprocess
o=[]
for n in range(1,53):
    L=[l for l in open('章六/%02d.txt'%n).read().split('\n') if l.strip()]
    o.append('# '+L[0]); o.append('*'+L[1]+'*')
    for l in L[2:]: o.append(r'\* \* \*' if l.strip()=='---' else l.replace('*','\\*'))
open('t_六.md','w').write('\n\n'.join(o)+'\n')
subprocess.run(['pandoc','t_六.md','-o','第一卷_剧情稿.docx'],check=True)
