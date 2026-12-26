import glob,os,shutil,difflib,re
S0='/tmp/claude-0/-home-user-ojedmksaemckdsokjmenjncdklerfml/9d500635-a9c5-5d5c-a575-d10b75c8a014/scratchpad'
D=S0+'/书/第一卷'; N=52
old=sorted(glob.glob(D+'/*'))
K='癸/审/盲读过的五十章'; os.makedirs(K,exist_ok=True)
for f in old: shutil.copyfile(f,K+'/'+os.path.basename(f))
for f in old: assert open(f).read()==open(K+'/'+os.path.basename(f)).read()
print('旧本存下',len(old))
for f in old: os.remove(f)
for i in range(1,N+1): shutil.copyfile(f'癸/章五定/{i:02d}.txt',f'{D}/{i:02d}章.txt')
for i in range(1,N+1):
    t=open(f'{D}/{i:02d}章.txt').read(); assert t==open(f'癸/章五定/{i:02d}.txt').read() and (i<3 or t.startswith(f'第{i}章')),i
print('新本',len(glob.glob(D+'/*')))
o=open('一卷盲看癸四.js').read()
a=o.index("const who = ["); b=o.index("const r = await")
new='''const who = [
  ['种苹果的', '你在塬上种了二十多年苹果，冬天地里没有活，就窝在炕上看小说，盗墓、探险、破案的一箱一箱地看，看到要紧处饭都忘了吃，不好看的拿去垫桌腿。'],
  ['婚庆司仪', '你干了十二年婚礼司仪，天天站在台上看底下几百号人的脸，哪一句话大家抬头、哪一句话大家低头夹菜，你一眼就晓得。没有活的日子在家看长篇小说，探险悬疑看得最多。'],
  ['开锁匠', '你开了十六年锁，夜里等电话的工夫就看小说，盗墓的看得最多，机关门道写得对不对、一环扣不扣得上一环，你心里有数。'],
  ['护林员', '你在山里看了十四年林子，一个人住一间小屋，晚上没有信号，就看书，探险的、惊悚的翻来覆去地看，好看不好看，黑夜里最试得出来。'],
  ['古籍修复员', '你在图书馆后头的小屋里补了十五年旧书，手慢，眼尖，下了班爱看闲书，历史、考古、探险的长篇看了不知道多少部，写得扎实还是糊弄，你翻几页就晓得。'],
]
'''
s=o[:a]+new+o[b:]
s=s.replace('第一卷，50章','第一卷，52章').replace('再读 03到50章.txt','再读 03到52章.txt')
assert '50章' not in s
open('一卷盲看癸五.js','w').write(s)
for x in difflib.unified_diff(o.split('\n'),s.split('\n'),lineterm='',n=0): print(x[:110])
print('漏底的字：',[ (f[-8:],m) for f in glob.glob(D+'/*') for m in re.findall(r'盲看|满分|87\.6|剧情稿|TODO|改单|令\d+',open(f).read())])
print('用过的人里有没有重：',[n for n in ['种苹果','婚庆司仪','开锁','护林员','古籍修复'] for f in glob.glob('*.js') if f!='一卷盲看癸五.js' and n in open(f).read()])
