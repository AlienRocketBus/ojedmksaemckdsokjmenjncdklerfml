# 旧章号 → 新章号。order 照 卷NN.md 里的次序；并掉的归到它前头那一章
import re,os
H=os.path.dirname(os.path.abspath(__file__))
def 表():
    od=[1,2]
    for v in range(1,11):
        od+=[int(x) for x in re.findall(r'^#### 第(\d+)章',open(f'{H}/../新章案/卷{v:02d}.md',encoding='utf8').read(),re.M)]
    M={o:i+1 for i,o in enumerate(od)}
    for o in range(1,289):
        if o not in M:
            p=o
            while p not in M or p==263: p-=1
            M[o]=M[p]
    return M,od
