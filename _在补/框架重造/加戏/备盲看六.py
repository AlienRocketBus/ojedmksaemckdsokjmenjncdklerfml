import glob,os,shutil,difflib,re
S0='/tmp/claude-0/-home-user-ojedmksaemckdsokjmenjncdklerfml/9d500635-a9c5-5d5c-a575-d10b75c8a014/scratchpad'
D=S0+'/书/第一卷'; N=52
old=sorted(glob.glob(D+'/*'))
K='癸/审/盲读过的五十二章'; os.makedirs(K,exist_ok=True)
for f in old: shutil.copyfile(f,K+'/'+os.path.basename(f))
for f in old: assert open(f).read()==open(K+'/'+os.path.basename(f)).read()
print('旧本存下',len(old))
for f in old: os.remove(f)
for i in range(1,N+1): shutil.copyfile(f'癸/章六/{i:02d}.txt',f'{D}/{i:02d}章.txt')
for i in range(1,N+1):
    t=open(f'{D}/{i:02d}章.txt').read(); assert t==open(f'癸/章六/{i:02d}.txt').read() and t.startswith(f'第{i}章'),i
print('新本',len(glob.glob(D+'/*')))
# 上一回读者自己拼的旧文本，清掉，免得新人翻着
for p in glob.glob(S0+'/sy_*.txt')+[S0+'/rd_sy.py',S0+'/读者tmp_guo/r.py']:
    if os.path.exists(p): print('清',os.path.basename(p),os.path.getsize(p)); os.remove(p)
o=open('一卷盲看癸五.js').read()
a=o.index("const who = ["); b=o.index("const r = await")
new='''const who = [
  ['急救车司机', '你开了十一年急救车，半夜等活的时候就在驾驶座上看小说，盗墓、探险、悬疑都看，警报一响就得撂下，好看的那本，你跑完一趟回来还惦记着翻到哪一页。'],
  ['钢琴调音师', '你给人家调了十八年钢琴，耳朵灵，坐得住。路上来回都是书，长篇探险、悬疑看了几百本，哪儿拖了一拍、哪儿赶了一拍，你听得出来。'],
  ['典当行掌柜', '你在典当行坐了二十年柜台，真货假货过手看一眼，讲价钱的人心里想啥你也看得出来。柜台上没有客的时候就看长篇，盗墓、鉴宝、江湖的看得最多。'],
  ['水库巡坝员', '你在水库上巡了十三年坝，一天走两趟，夜里值班就你一个人一盏灯，看书解闷，探险的、惊悚的看得最多，写水写山写黑夜写得真不真，你心里有数。'],
  ['奶茶店店员', '你二十二岁，在奶茶店上班，下了班躺在床上拿手机追长篇小说，盗墓、探险、悬疑追得最多，三章不好看就换一本，好看的能追到天亮。'],
]
'''
s=o[:a]+new+o[b:]
open('一卷盲看癸六.js','w').write(s)
for x in difflib.unified_diff(o.split('\n'),s.split('\n'),lineterm='',n=0): print(x[:110])
print('漏底的字：',[ (f[-8:],m) for f in glob.glob(D+'/*') for m in re.findall(r'盲看|满分|8[78]\.6|剧情稿|TODO|改单|令\d+',open(f).read())])
print('用过的人里有没有重：',[n for n in ['急救车','调音','典当','当铺','巡坝','奶茶'] for f in glob.glob('*.js') if f!='一卷盲看癸六.js' and n in open(f).read()])
