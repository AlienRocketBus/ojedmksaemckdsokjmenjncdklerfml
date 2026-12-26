import glob,os,shutil,difflib,re,time
S0='/tmp/claude-0/-home-user-ojedmksaemckdsokjmenjncdklerfml/9d500635-a9c5-5d5c-a575-d10b75c8a014/scratchpad'
D=S0+'/书/第一卷'
old=sorted(glob.glob(D+'/*'))
K='癸/审/盲读过的五十四章'; os.makedirs(K,exist_ok=True)
for f in old: shutil.copyfile(f,K+'/'+os.path.basename(f))
for f in old: assert open(f).read()==open(K+'/'+os.path.basename(f)).read()
print('旧本存下',len(old))
for f in old: os.remove(f)
for i in range(1,51): shutil.copyfile(f'癸/章四/{i:02d}.txt',f'{D}/{i:02d}章.txt')
for i in range(1,51): assert open(f'癸/章四/{i:02d}.txt').read()==open(f'{D}/{i:02d}章.txt').read()
print('新本',len(glob.glob(D+'/*')))
o=open('一卷盲看癸三.js').read(); s=o
a=s.index("const who = ["); b=s.index("const r = await")
new='''const who = [
  ['养蜂的', '你养了十八年蜂，开春拉着蜂箱满世界赶花，一年里大半年住帐篷，黑里没有事就点着灯看小说，盗墓、探险、惊悚的看了几箱子，好看的能看到蜂都醒了。'],
  ['裁缝铺老板', '你开了二十年裁缝铺，踩缝纫机的时候耳朵里听书，歇手的时候眼睛看书，长篇小说看得多，针脚粗细你一眼就看得出来，书也一样。'],
  ['夜间电台主持人', '你在电台做了十年夜里的节目，天天半夜对着话筒说话，等着上节目的工夫就看小说，悬疑、探险看得最多，一句话有没有劲，你一念就知道。'],
  ['码头装卸工', '你在码头上扛了十五年货，歇班就躺在集装箱后头看手机上的小说，《鬼吹灯》从头到尾看过三遍，不爱看绕的，好看就熬夜，不好看就划走。'],
  ['茶馆老板', '你开着一间老茶馆，请过说书的，自己也爱看书，盗墓、江湖、破案的都看，客人听书听到哪儿走神、听到哪儿忘了续水，你在柜台后头看了半辈子。'],
]
'''
s=s[:a]+new+s[b:]
s=s.replace('第一卷，54章','第一卷，50章').replace('再读 03到54章.txt','再读 03到50章.txt')
assert '54' not in s
open('一卷盲看癸四.js','w').write(s)
for x in difflib.unified_diff(o.split('\n'),s.split('\n'),lineterm='',n=0): print(x[:120])
print('全本里有没有漏底的字：',[ (f[-8:],m) for f in glob.glob(D+'/*') for m in re.findall(r'盲看|满分|88\.2|剧情稿|TODO|改单|令\d+',open(f).read())])
