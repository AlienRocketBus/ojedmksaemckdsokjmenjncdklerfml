import re,subprocess,docx
from docx.shared import RGBColor
o=[]
for n in range(1,49):
    L=[l for l in open('章八/%02d.txt'%n).read().split('\n') if l.strip()]
    o.append('# '+L[0]); o.append('*'+L[1]+'*')
    for l in L[2:]: o.append(r'\* \* \*' if l.strip()=='---' else l.replace('*','\\*'))
open('t_八.md','w').write('\n\n'.join(o)+'\n')
subprocess.run(['pandoc','-f','markdown-smart','t_八.md','-o','第一卷_剧情稿.docx'],check=True)
# 这一回改过、新写的段落标蓝
d=docx.Document('第一卷_剧情稿.docx'); z=lambda s: re.sub(r'\s','',s)
old={n:{z(l) for l in open('章七/%02d.txt'%n)} for n in range(1,49)}; n=0; k=0; C={}
for p in d.paragraphs:
    if p.style.name.startswith('Heading'):
        n+=1; continue
    t=z(p.text)
    if n and t and t!='***' and t not in old[n]:
        k+=1; C[n]=C.get(n,0)+1
        for r in p.runs: r.font.color.rgb=RGBColor(0x1F,0x4E,0xD8)
d.save('第一卷_剧情稿.docx'); print('章',n,'标蓝',k,C)
