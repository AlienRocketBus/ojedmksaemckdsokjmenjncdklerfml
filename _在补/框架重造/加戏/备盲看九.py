import glob,os,shutil,difflib,re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
S0='/tmp/claude-0/-home-user-ojedmksaemckdsokjmenjncdklerfml/9d500635-a9c5-5d5c-a575-d10b75c8a014/scratchpad'
D=S0+'/书/第一卷'; N=45
old=sorted(glob.glob(D+'/*'))
K='癸/审/盲读过的四十八章_章八'; os.makedirs(K,exist_ok=True)
for f in old: shutil.copyfile(f,K+'/'+os.path.basename(f))
for f in old: assert open(f).read()==open(K+'/'+os.path.basename(f)).read()
print('旧本存下',len(old))
for f in old: os.remove(f)
for i in range(1,N+1): shutil.copyfile(f'癸/章九/{i:02d}.txt',f'{D}/{i:02d}章.txt')
for i in range(1,N+1):
    t=open(f'{D}/{i:02d}章.txt').read(); assert t==open(f'癸/章九/{i:02d}.txt').read() and t.startswith(f'第{i}章'),i
print('新本',len(glob.glob(D+'/*')))
shutil.rmtree(S0+'/通读',ignore_errors=True)
o=open('一卷盲看癸八.js').read()
a=o.index("const who = ["); b=o.index("const r = await")
new='''const who = [
  ['殡仪馆入殓师', '你做了十一年入殓师，给人擦脸、穿衣裳，见惯了生死，不怕鬼，就烦人家把死写假了。下了班爱看长篇小说，探险、悬疑、惊悚的看得最多。'],
  ['瓷窑烧窑工', '你在瓷窑上烧了二十一年窑，守火要守一整夜，手边总搁着一本小说，盗墓、探险的翻得最多，看到不好看的就去添柴。'],
  ['眼镜店验光师', '你在眼镜店验了九年光，做事细，看书也细，前头说过的话后头对不上，你一眼就看见。没有客人的时候就在柜台后头看长篇小说，悬疑、探险都看。'],
  ['粮库保管员', '你在粮库管了十六年仓，夜里要起来查几回温，睡不踏实，就看小说，探险的、盗墓的、武侠的都看，看过的少说也有三四百本。'],
  ['滑雪场救援员', '你在滑雪场干了七年救援，背过伤号，也挖过雪里埋住的人。闲的时候在值班室拿手机追长篇小说，探险、悬疑追得最多，节奏一拖就弃。'],
]
'''
s=(o[:a]+new+o[b:]).replace('48章','45章')
assert s.count('45章')==2 and '48' not in s
open('一卷盲看癸九.js','w').write(s)
for x in difflib.unified_diff(o.split('\n'),s.split('\n'),lineterm='',n=0): print(x[:110])
print('漏底的字：',[ (f[-8:],m) for f in glob.glob(D+'/*') for m in re.findall(r'盲看|满分|8[78]\.\d|剧情稿|TODO|改单|令\d+',open(f).read())])
print('用过的人里有没有重：',[n for n in ['入殓','殡仪','烧窑','验光','粮库','滑雪'] for f in glob.glob('*.js') if f!='一卷盲看癸九.js' and n in open(f).read()])
print('备好了',os.path.abspath('一卷盲看癸九.js'))
