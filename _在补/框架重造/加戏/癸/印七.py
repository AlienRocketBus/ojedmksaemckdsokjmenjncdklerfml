import re,subprocess
o=[]
for n in range(1,49):
    L=[l for l in open('章七/%02d.txt'%n).read().split('\n') if l.strip()]
    o.append('# '+L[0]); o.append('*'+L[1]+'*')
    for l in L[2:]: o.append(r'\* \* \*' if l.strip()=='---' else l.replace('*','\\*'))
open('t_七.md','w').write('\n\n'.join(o)+'\n')
subprocess.run(['pandoc','t_七.md','-o','第一卷_剧情稿.docx'],check=True)
