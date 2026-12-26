# 旧章号（含新添的 301—392）→ 新章号。次序照 加戏/出/卷NN.md；并掉的归到它前头那一章
import re,os
H=os.path.dirname(os.path.abspath(__file__))
# 减法六并掉的章，归到真去了的那一章
并={48:47,57:58,61:62,72:71,81:80,83:332,97:96,105:99,351:131,352:135,138:139,144:142,190:191,382:209,229:230,245:391,250:392,268:270,283:284,309:308}
def 表():
    od=[1,2]
    for v in range(1,11):
        od+=[int(x) for x in re.findall(r'^#### 第0*(\d+)章',open(f'{H}/../加戏/出/卷{v:02d}.md',encoding='utf8').read(),re.M)]
    assert len(od)==len(set(od))
    M={o:i+1 for i,o in enumerate(od)}
    for o in range(1,289):
        if o not in M:
            p=o
            while p not in M or p==263: p-=1
            M[o]=M[p]
    for k,v in 并.items():
        if k not in od: M[k]=M[v]
    return M,od
