import glob,os,shutil,difflib,re
S0='/tmp/claude-0/-home-user-ojedmksaemckdsokjmenjncdklerfml/9d500635-a9c5-5d5c-a575-d10b75c8a014/scratchpad'
D=S0+'/书/第一卷'; N=48
old=sorted(glob.glob(D+'/*'))
K='癸/审/盲读过的五十二章_章六'; os.makedirs(K,exist_ok=True)
for f in old: shutil.copyfile(f,K+'/'+os.path.basename(f))
for f in old: assert open(f).read()==open(K+'/'+os.path.basename(f)).read()
print('旧本存下',len(old))
for f in old: os.remove(f)
for i in range(1,N+1): shutil.copyfile(f'癸/章七/{i:02d}.txt',f'{D}/{i:02d}章.txt')
for i in range(1,N+1):
    t=open(f'{D}/{i:02d}章.txt').read(); assert t==open(f'癸/章七/{i:02d}.txt').read() and t.startswith(f'第{i}章'),i
print('新本',len(glob.glob(D+'/*')))
o=open('一卷盲看癸六.js').read()
a=o.index("const who = ["); b=o.index("const r = await")
new='''const who = [
  ['修钟表的', '你在街口修了二十二年钟表，坐得住，眼睛尖，一个齿不对你就听得出来。没有活的时候就看长篇小说，盗墓、探险、悬疑看得最多。'],
  ['塔吊司机', '你开了九年塔吊，一个人在天上坐一整天，等料的工夫就拿手机看小说，盗墓、探险、悬疑都追，不好看的当天就删。'],
  ['驾校教练', '你当了十四年驾校教练，坐副驾驶上，等学员的时候就看小说，探险、盗墓、破案的看得最多，性子急，拖的地方直接往后翻。'],
  ['面包房师傅', '你半夜两点起来和面，烤了十五年面包，等面发起来的那几个钟头都在看书，长篇探险、惊悚看了几百本，好看的那本能把面看过了头。'],
  ['测绘队员', '你跑野外测绘跑了十二年，山沟、河滩、荒地都走过，晚上住帐篷、住老乡家，靠看小说打发时间，盗墓、探险的看得最多，地形写得对不对你一眼就晓得。'],
]
'''
s=(o[:a]+new+o[b:]).replace('的第一卷，52章。','的第一卷，48章。').replace('再读 03到52章.txt','再读 03到48章.txt')
assert '52' not in s, [m for m in re.findall(r'.{10}52.{5}',s)]
open('一卷盲看癸七.js','w').write(s)
for x in difflib.unified_diff(o.split('\n'),s.split('\n'),lineterm='',n=0): print(x[:110])
print('漏底的字：',[ (f[-8:],m) for f in glob.glob(D+'/*') for m in re.findall(r'盲看|满分|8[78]\.6|剧情稿|TODO|改单|令\d+',open(f).read())])
print('用过的人里有没有重：',[n for n in ['钟表','塔吊','驾校','面包','测绘'] for f in glob.glob('*.js') if f!='一卷盲看癸七.js' and n in open(f).read()])
