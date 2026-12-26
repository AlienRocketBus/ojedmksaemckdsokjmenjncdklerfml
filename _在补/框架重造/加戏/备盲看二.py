import glob,os,shutil,difflib
S0='/tmp/claude-0/-home-user-ojedmksaemckdsokjmenjncdklerfml/9d500635-a9c5-5d5c-a575-d10b75c8a014/scratchpad'
D=S0+'/书/第一卷'
# 旧读本先认清楚：跟 章_末稿 一样的才换
K='癸/审/上回盲读的本子'
os.makedirs(K,exist_ok=True)
old=sorted(glob.glob(D+'/*'))
if len(old)==47:
    for f in old: shutil.copyfile(f,K+'/'+os.path.basename(f))
    for f in old: assert open(f).read()==open(K+'/'+os.path.basename(f)).read()
for f in old: os.remove(f)
for i in range(1,52): shutil.copyfile(f'癸/章二/{i:02d}.txt',f'{D}/{i:02d}章.txt')
for i in range(1,52): assert open(f'癸/章二/{i:02d}.txt').read()==open(f'{D}/{i:02d}章.txt').read()
o=open('一卷盲看癸末.js').read(); s=o
a=s.index("const who = ["); b=s.index("const r = await")
new='''const who = [
  ['宠物医院兽医', '你在一家宠物医院当兽医，夜里常要守着住院的猫狗，守夜的工夫就看小说，盗墓、探险、悬疑看过上百本，看不下去的半道就关了。'],
  ['乡镇邮递员', '你在乡镇上送了十三年信跟包裹，一天跑几十里路，晌午歇脚跟晚上睡前看小说，《鬼吹灯》《盗墓笔记》都追过，人情世故上不对劲的地方你一眼就觉出来。'],
  ['程序员', '你写了十年代码，看小说是你唯一的消遣，网文、实体书都看，前后对不上的地方你会自己往回翻，套路看得多了，一般的翻转蒙不住你。'],
  ['房产中介', '你在门店做了七年房产中介，等客户的时候就看小说，什么火看什么，三章抓不住你就换一本，好看的会推给一个店的同事。'],
  ['气象站观测员', '你在山上的气象站守了九年，一年到头没有几个人上来，长篇小说一部接一部地看，看得慢，看得细，记性好。'],
]
'''
s=s[:a]+new+s[b:]
s=s.replace('第一卷，47章','第一卷，51章').replace('再读 03到47章.txt','再读 03到51章.txt').replace('正文写出来会比它长三四倍，景、动静','正文写出来会比它更长更细，景、动静')
assert '47' not in s
open('一卷盲看癸二.js','w').write(s)
for x in difflib.unified_diff(o.split('\n'),s.split('\n'),lineterm='',n=0): print(x[:260])
