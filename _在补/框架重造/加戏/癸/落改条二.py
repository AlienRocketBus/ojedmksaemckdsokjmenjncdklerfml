import json,re,sys,os,glob,shutil
R=json.load(open('对定夺_交稿.json',encoding='utf-8')) if os.path.exists('对定夺_交稿.json') else None
if R is None:
    r=json.load(open('/tmp/claude-0/-home-user-ojedmksaemckdsokjmenjncdklerfml/9d500635-a9c5-5d5c-a575-d10b75c8a014/tasks/wjrrt73ob.output')); R=r['result']
    if isinstance(R,str): R=json.loads(R)
    json.dump(R,open('对定夺_交稿.json','w'),ensure_ascii=False,indent=1)
K='../稿/'; C='../../进书脑/册本/'
def path(f):
    f=os.path.basename(f); return K+f if f.startswith('卷') else C+f
book=''.join(open(p,encoding='utf-8').read() for p in sorted(glob.glob('章_末稿/*.txt'))).replace('“','「').replace('”','」')
flat=re.sub(r'\s','',book)
写='--写' in sys.argv
if 写:
    os.makedirs('对定夺前备份',exist_ok=True)
T={}; 坏=[]; 好=0; 引=[]
for x in R:
    for e in x['edits']:
        p=path(e['file'])
        if p not in T:
            T[p]=open(p,encoding='utf-8').read()
            if 写: shutil.copy(p,'对定夺前备份/')
        c=T[p].count(e['old'])
        if c!=1: 坏.append((x['k'],e['file'],c,e['old'][:60])); continue
        T[p]=T[p].replace(e['old'],e['new']); 好+=1
        for q in re.findall(r'「([^「」]{6,})」',e['new']):
            if q in e['old']: continue
            q2=re.sub(r'\s','',q)
            if q2 not in flat and re.sub(r'[。！？，]$','',q2) not in flat and re.search(r'5[0-4]\d',e['new']): 引.append((x['k'],e['file'],q[:50]))
for x in R: print(x['k'],'改',len(x['edits']),'拿不准',len(x['unsure']))
print('好',好,'坏',len(坏)); [print(b) for b in 坏[:40]]
print('引文对不上',len(引)); [print(b) for b in 引[:60]]
if 写:
    for p,s in T.items(): open(p,'w',encoding='utf-8').write(s)
    print('写了',len(T))
