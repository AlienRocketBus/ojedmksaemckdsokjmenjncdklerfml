import glob,os,shutil,difflib
S0='/tmp/claude-0/-home-user-ojedmksaemckdsokjmenjncdklerfml/9d500635-a9c5-5d5c-a575-d10b75c8a014/scratchpad'
D=S0+'/书/第一卷'
old=sorted(glob.glob(D+'/*'))
K='癸/审/盲读过的五十一章'; os.makedirs(K,exist_ok=True)
if len(old)==51:
    for f in old: shutil.copyfile(f,K+'/'+os.path.basename(f))
    for f in old: assert open(f).read()==open(K+'/'+os.path.basename(f)).read()
for f in old: os.remove(f)
for i in range(1,55): shutil.copyfile(f'癸/章三/{i:02d}.txt',f'{D}/{i:02d}章.txt')
for i in range(1,55): assert open(f'癸/章三/{i:02d}.txt').read()==open(f'{D}/{i:02d}章.txt').read()
o=open('一卷盲看癸二.js').read(); s=o
a=s.index("const who = ["); b=s.index("const r = await")
new='''const who = [
  ['菜市场卖菜的', '你在菜市场卖了十二年菜，早起上货，后晌没有人的时候就趴在摊子上看小说，盗墓、探险、破案的都看，不好看的看几章就扔，好看的能误了收摊。'],
  ['剧场灯光师', '你在剧场打了十五年灯，戏看得多，坐在灯光间等着换场的工夫就看小说，戏假不假、劲泄没泄，你坐在后头一眼就看得出来。'],
  ['旅行社导游', '你带了九年团，车上一坐就是几个钟头，路上全靠看小说，《鬼吹灯》《盗墓笔记》看过不止一遍，还爱拿书里的故事讲给客人听。'],
  ['桥梁工地施工员', '你在桥梁工地上干了十几年施工员，长年住工棚，晚上没有别的事，就看长篇小说，干活的事书里写得真不真，你心里有数。'],
  ['中药铺抓药的', '你在一家老药铺里抓了二十年药，店里清静，柜台底下总压着一本小说，看得杂，看得细，前头说过的话你都记得。'],
]
'''
s=s[:a]+new+s[b:]
s=s.replace('第一卷，51章','第一卷，54章').replace('再读 03到51章.txt','再读 03到54章.txt')
assert '51' not in s
open('一卷盲看癸三.js','w').write(s)
for x in difflib.unified_diff(o.split('\n'),s.split('\n'),lineterm='',n=0): print(x[:150])
