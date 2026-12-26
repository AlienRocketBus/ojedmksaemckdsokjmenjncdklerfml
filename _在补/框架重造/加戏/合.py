# 用法：python3 合.py   定本/卷NN.md（247章那一版，旧号）＋ 加_卷NN.md（换整章、添新章）＋ 刀 → 出/卷NN.md（仍是旧号，新添的用 3xx）
# 加_卷NN.md 里：#### 第N章 … 已有的号＝整章换掉；3xx＝新添，头一行写 <!-- 接在N后 -->
import re,os,glob,sys,importlib.util
def 载(p):
    s=importlib.util.spec_from_file_location('刀',p); d=importlib.util.module_from_spec(s); s.loader.exec_module(d); return d
H=os.path.dirname(os.path.abspath(__file__)); os.makedirs(H+'/出',exist_ok=True); 全=0
for v in range(1,11):
    base=open(f'{H}/定本/卷{v:02d}.md',encoding='utf8').read()
    ch={int(m.group(1)):m.group(0) for m in re.finditer(r'^#### 第0*(\d+)章.*?(?=^#### |\Z)',base,re.M|re.S)}; od=list(ch)
    换=添=0
    for f in sorted(glob.glob(f'{H}/加_卷{v:02d}*.md')):
        t=open(f,encoding='utf8').read()
        for m in re.finditer(r'(?:^<!-- 接在(\d+)后 -->\n)?^#### 第0*(\d+)章.*?(?=^<!-- 接在|^#### |\Z)',t,re.M|re.S):
            n=int(m.group(2)); x=re.sub(r'^<!--.*?-->\n','',m.group(0)).rstrip('\n')+'\n\n\n'
            if n in ch and not m.group(1): ch[n]=x; 换+=1
            else:
                assert m.group(1),(v,n,'没有写接在哪一章后'); ch[n]=x; od.insert(0 if m.group(1)=='0' else od.index(int(m.group(1)))+1,n); 添+=1
    p=f'{H}/刀_卷{v:02d}.py'; bad=0; k=0
    # 刀之后，再照次序套 补_*.py（跨卷，只套在本卷的章上）
    for q in ([p] if os.path.exists(p) else [])+sorted(glob.glob(H+'/补_*.py')):
        d=载(q)
        for c,n,新 in getattr(d,'S',[]):      # 整场换：场号后头的整行
            if c not in ch: continue
            m=re.findall(r'^  '+re.escape(n)+r'\. .*$',ch[c],re.M)
            if len(m)!=1: print('✗场',v,c,n,len(m)); bad+=1; continue
            ch[c]=ch[c].replace(m[0],f'  {n}. {新}'); k+=1
        for c,a,b,新 in getattr(d,'R',[]):    # 从 a 起到 b 止（连头带尾）换成 新
            if c not in ch: continue
            i=ch[c].find(a); j=ch[c].find(b,i+len(a)) if i>=0 else -1
            if ch[c].count(a)!=1 or j<0: print('✗段',v,c,ch[c].count(a),j,a[:40]); bad+=1; continue
            ch[c]=ch[c][:i]+新+ch[c][j+len(b):]; k+=1
        for c,o,w in getattr(d,'P',[]):
            if q!=p and c not in ch: continue
            if ch.get(c,'').count(o)!=1: print('✗',v,c,ch.get(c,'').count(o),o[:60]); bad+=1; continue
            ch[c]=ch[c].replace(o,w); k+=1
    open(f'{H}/出/卷{v:02d}.md','w',encoding='utf8').write('\n'.join(ch[c].rstrip('\n')+'\n\n\n' for c in od)); 全+=len(od)
    print(f'卷{v} 章{len(od)} 换{换} 添{添} 刀{k} ✗{bad}')
print('全书',全+2)
