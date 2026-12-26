import json,re,sys
D='工/'
J=json.load(open('../五手改.json'))
W={'悬':J[0],'墓':J[1],'打':J[2],'笑':J[3],'局':J[4]}
def rd(c): return open(f'{D}{c:02d}.txt').read()
def wr(c,t): open(f'{D}{c:02d}.txt','w').write(t)
def conv(x):
    L=[]
    for l in x.replace('\r','').split('\n'):
        l=l.strip()
        if not l: continue
        L.append('== 〇' if l=='---' else l)
    return '\n'.join(L)
bad=0
def ap(k,i,text=None,start=None,end=None,mode=None):
    global bad
    x=W[k]['rewrites'][i]; c=x['ch']; t=rd(c)
    s=start or x['start']; e=end or x['end']; m=mode or x['mode']; new=conv(text if text is not None else x['text'])
    s=s.strip(); e=e.strip()
    if t.count(s)<1: print('✗头',k,i,c,s[:60]); bad+=1; return
    a=t.index(s)
    b0=t.find(e,a)
    if b0<0: print('✗尾',k,i,c,e[:60]); bad+=1; return
    b=b0+len(e)
    if m=='换': t=t[:a]+new+t[b:]
    elif m=='删': 
        t=t[:a]+t[b:]
        t=re.sub('\n\n+','\n',t)
    else: t=t[:b]+'\n'+new+t[b:]
    wr(c,t); 
def r(c,ps):
    global bad
    t=rd(c)
    for a,b in ps:
        if t.count(a)!=1: print('✗改',c,t.count(a),a[:60]); bad+=1; continue
        t=t.replace(a,b)
    wr(c,t)
# ---- 悬念
ap('悬',0); 
# 16：廿二晌午沈鸢说实话，夜里草帘子鼓；先插夜里的，再插晌午的（都接在馍后头，后插的排在前）
x=W['悬']['rewrites'][1]['text'].replace('廿二那天，我们一步都没有出窑。\n\n','')
ap('悬',1,text=x)
ap('笑',4)
ap('悬',2); ap('悬',3); ap('悬',4); ap('悬',5); ap('悬',6); ap('悬',7); ap('悬',8); ap('悬',9)
ap('悬',10); ap('悬',11); ap('悬',12); ap('悬',13)
# ---- 下墓
ap('墓',0)
for i in (1,2,3,4,5,6): ap('墓',i)
ap('墓',7); ap('墓',8)
# ---- 打斗（36、40 另合）
for i in (0,1,2,3,4,5,6,7,8): ap('打',i)
# 36：等雪 + 撒馍渣
a=W['打']['rewrites'][9]['text'].split('\n\n')[0]
b=W['笑']['rewrites'][5]['text']
ap('笑',5,text=a+'\n\n'+b)
ap('笑',6)
ap('打',10)
# ---- 写人
ap('笑',1); ap('笑',2); ap('笑',3); ap('笑',7); ap('笑',9)
ap('笑',10,text='后来我才知道，她是打后头一个一个递上来的，末一个才轮着我。',mode='换')
ap('笑',11)
# ---- 布局
for i in (5,6,7,8,9,10,11,12,13,14,15,16,17,18,19): ap('局',i)
print('坏',bad)
