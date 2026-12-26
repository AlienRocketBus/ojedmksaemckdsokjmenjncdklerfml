# 用法：python3 比.py 2   写出 卷NN_改了哪儿.md（书脑现文 对 新章案）
import difflib,re,sys,os
H=os.path.dirname(os.path.abspath(__file__)); v=int(sys.argv[1])
def split(x): return {int(m.group(1)):m.group(0) for m in re.finditer(r'^#### 第0*(\d+)章[^\n]*〔章·\d+〕.*?(?=^#{2,4} |\Z)',x,re.M|re.S)}
o=split(open('/home/user/ojedmksaemckdsokjmenjncdklerfml/九鼎镇气/书脑.md',encoding='utf8').read()); n=split(open(H+'/卷%02d.md'%v,encoding='utf8').read()); out=[]
for c in sorted(n):
    A,B=o.get(c,'').split('\n'),n[c].split('\n')
    for tag,i1,i2,j1,j2 in difflib.SequenceMatcher(None,A,B,autojunk=False).get_opcodes():
        if tag=='equal': continue
        a='\n'.join(A[i1:i2]); b='\n'.join(B[j1:j2]); g=[]
        for t,x1,x2,y1,y2 in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
            if t=='equal': continue
            if g and y1-g[-1][3]<25: g[-1][1]=x2; g[-1][3]=y2
            else: g.append([x1,x2,y1,y2])
        for x1,x2,y1,y2 in g: out.append(f"第{c}章｜旧：「{a[max(0,x1-10):x2+10]}」\n　　　　→ 新：「{b[max(0,y1-10):y2+10]}」")
open(H+'/卷%02d_改了哪儿.md'%v,'w').write(f'# 第{v}卷改过的地方（{len(out)}处）\n\n'+'\n\n'.join(out)); print(len(out),sum(map(len,out)))
