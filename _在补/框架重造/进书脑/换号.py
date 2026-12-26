# 用法：python3 换号.py   把 加戏/出、主梁、十卷 里的旧章号一次换成新章号，写到 新号/
import re,os,sys
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
import 号
M,od=号.表()
# 两位数（13—83）只在下头这些样子里才算章号
样=[r'第\s*0?\d+(?:\s*[、—，和起至到/]\s*0?\d+)*\s*章',r'(?<![\d.])0?\d+(?:\s*[、—和]\s*0?\d+)*\s*章',r'^  - 〔.*$',r'^- \*\*(?:埋|兑)\*\*：.*$',r'〔(?:伏|兑|章)·\d{3}(?:·(?:\d+|\*))?〕',
    r'（\s*(?:第)?\d+(?:\s*[、—，]\s*\d+)*(?:\s*(?:起|章|，全书)[^（）]{0,14})?）',r'(?:跨卷|→)\s*\d+(?:\s*[、—，；]\s*\d+)*',r'(?<=[、（])\d+(?=[^\d（）]{0,16}）)']
样=[re.compile(x,re.M) for x in 样]
def 换(s,log=None):
    ok=set()
    for p in 样:
        for m in p.finditer(s):
            for d in re.finditer(r'\d+',m.group(0)): ok.add(m.start()+d.start())
    def f(m):
        n=int(m.group(1)); a=s[max(0,m.start()-4):m.start()]; b=s[m.end():m.end()+3]
        if n<=12 or n not in M: return m.group(0)
        if re.search(r'约\s*$',a) or b.startswith('字') or n==175 and ('「' in a or '」' in b) or re.match(r'\s*(米|个|张|块|斤|里|升|天|年|人|户|秒|度|余字)',b):
            if log is not None: log.append('留 '+s[max(0,m.start()-12):m.end()+8].replace('\n','⏎'))
            return m.group(0)
        if n<84 and m.start(1) not in ok:
            if log is not None: log.append('小 '+s[max(0,m.start()-14):m.end()+8].replace('\n','⏎'))
            return m.group(0)
        w=str(M[n]); return w.zfill(len(m.group(1))) if m.group(1).startswith('0') else (w.zfill(3) if re.search(r'〔(伏|兑|章)·$',s[max(0,m.start()-3):m.start()]) else w)
    return re.sub(r'(?<![\d.])(0?\d{2,3})(?!\d)',f,s)
if __name__=='__main__':
    os.makedirs(H+'/新号',exist_ok=True); log=[]
    for n in ['主梁','十卷']:
        s=open(f'{H}/../{n}.md',encoding='utf8').read(); open(f'{H}/新号/{n}.md','w',encoding='utf8').write(换(s,log))
    for v in range(1,11):
        s=open(f'{H}/../加戏/出/卷{v:02d}.md',encoding='utf8').read(); open(f'{H}/新号/卷{v:02d}.md','w',encoding='utf8').write(换(s,log))
    print('没有换的',len(log)); print('\n'.join(log))
