# 用法：python3 换号.py   把新章案、主梁、十卷里的旧章号一次换成新章号，写到 新号/
import re,os,sys
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
import 号
M,od=号.表()
不=re.compile(r'(约\s*|「|红漆|水位|海拔|编号|粤|[A-Za-z]|\d[-:.])$')
def 换(s,log=None):
    def f(m):
        n=int(m.group(1)); a=s[max(0,m.start()-4):m.start()]; b=s[m.end():m.end()+3]
        if not 84<=n<=288: return m.group(0)
        if re.search(r'约\s*$',a) or b.startswith('字') or n==175 and ('「' in a or '」' in b) or re.match(r'\s*(米|个|张|块|斤|里|升|天|年|人|户|秒)',b):
            if log is not None: log.append(s[max(0,m.start()-12):m.end()+8].replace('\n','⏎'))
            return m.group(0)
        w=str(M[n]); return w.zfill(len(m.group(1))) if m.group(1).startswith('0') else w
    return re.sub(r'(?<![\d.])(0?\d{2,3})(?!\d)',f,s)
if __name__=='__main__':
    os.makedirs(H+'/新号',exist_ok=True); log=[]
    for n in ['主梁','十卷']: 
        s=open(f'{H}/../{n}.md',encoding='utf8').read(); open(f'{H}/新号/{n}.md','w',encoding='utf8').write(换(s,log))
    for v in range(1,11):
        s=open(f'{H}/../新章案/卷{v:02d}.md',encoding='utf8').read(); open(f'{H}/新号/卷{v:02d}.md','w',encoding='utf8').write(换(s,log))
    print('没有换的（不是章号）',len(log)); print('\n'.join(log))
