import glob,os,shutil,difflib,re
S0='/tmp/claude-0/-home-user-ojedmksaemckdsokjmenjncdklerfml/9d500635-a9c5-5d5c-a575-d10b75c8a014/scratchpad'
D=S0+'/书/第一卷'; N=48
old=sorted(glob.glob(D+'/*'))
K='癸/审/盲读过的四十八章_章七'; os.makedirs(K,exist_ok=True)
for f in old: shutil.copyfile(f,K+'/'+os.path.basename(f))
for f in old: assert open(f).read()==open(K+'/'+os.path.basename(f)).read()
print('旧本存下',len(old))
for f in old: os.remove(f)
for i in range(1,N+1): shutil.copyfile(f'癸/章八/{i:02d}.txt',f'{D}/{i:02d}章.txt')
for i in range(1,N+1):
    t=open(f'{D}/{i:02d}章.txt').read(); assert t==open(f'癸/章八/{i:02d}.txt').read() and t.startswith(f'第{i}章'),i
print('新本',len(glob.glob(D+'/*')))
o=open('一卷盲看癸七.js').read()
a=o.index("const who = ["); b=o.index("const r = await")
new='''const who = [
  ['刻碑的石匠', '你刻了二十四年石碑，一锤子一锤子的活，坐得住，也晓得字该往哪儿落。收了工就看长篇小说，盗墓、探险、悬疑看得最多，写墓、写石头写得真不真，你心里有数。'],
  ['江上打鱼的', '你在江上打了十九年鱼，夜里守网，船上就一盏灯一本书，探险的、惊悚的看得最多，好看的那本能叫你忘了起网。'],
  ['超市夜班理货员', '你在超市上了六年夜班，后半夜货码完了就蹲在库房里拿手机追长篇小说，盗墓、探险、悬疑都追，拖拖拉拉的看几章就换。'],
  ['隧道养护工', '你养护了十三年铁路隧道，天天夜里打着灯在洞子里走，滴水、裂缝、回声都听得出来。歇班就看小说，盗墓、探险的看了几百本。'],
  ['婚纱摄影师', '你拍了十年婚纱照，看人的脸、看光、看哪一下最动人是你的本事。路上、等新娘化妆的工夫都在看长篇小说，悬疑、探险看得最多。'],
]
'''
s=(o[:a]+new+o[b:])
assert s.count('48章')==2 and '52' not in s
open('一卷盲看癸八.js','w').write(s)
for x in difflib.unified_diff(o.split('\n'),s.split('\n'),lineterm='',n=0): print(x[:110])
print('漏底的字：',[ (f[-8:],m) for f in glob.glob(D+'/*') for m in re.findall(r'盲看|满分|8[78]\.6|剧情稿|TODO|改单|令\d+',open(f).read())])
print('用过的人里有没有重：',[n for n in ['石匠','刻碑','打鱼','理货','隧道养护','婚纱'] for f in glob.glob('*.js') if f!='一卷盲看癸八.js' and n in open(f).read()])
