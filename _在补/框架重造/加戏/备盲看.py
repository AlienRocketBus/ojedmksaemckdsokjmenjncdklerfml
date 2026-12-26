import difflib,glob,os
S0='/tmp/claude-0/-home-user-ojedmksaemckdsokjmenjncdklerfml/9d500635-a9c5-5d5c-a575-d10b75c8a014/scratchpad'
o=open('一卷盲看壬二.js',encoding='utf-8').read(); s=o
a=s.index("const who = ["); b=s.index("const r = await")
new='''const who = [
  ['公交车司机', '你在城里开了十四年公交，场站等发车的空当就捧着手机看小说，探险、悬疑、玄幻都看过不少，不好看的看两章就换。'],
  ['动物园饲养员', '你在动物园喂了九年大象和河马，活儿干完了守夜，一守就是一宿，长篇看得多，看得慢，记得住人。'],
  ['小学体育老师', '你教了八年小学体育，没课的时候坐在操场边上看小说，《鬼吹灯》从头到尾看过两遍，看书看到兴头上会跟同事讲。'],
  ['修电梯的', '你修了十一年电梯，天天在井道里上上下下，下了班躺着看小说，最看重前后对不对得上，哪儿不合理一眼就看出来。'],
  ['小公司会计', '你在一家小公司当会计，账做完了就看小说，一年看几十本，追过不少连载，烂尾的、拖戏的弃得很快。'],
]
'''
s=s[:a]+new+s[b:]
s=s.replace('46章','47章')
assert '46' not in s
open('一卷盲看癸.js','w',encoding='utf-8').write(s)
for x in difflib.unified_diff(o.split('\n'),s.split('\n'),lineterm='',n=0): print(x[:200])
n=sorted(glob.glob(S0+'/书/第一卷/*')); print(len(n),os.path.basename(n[0]),os.path.basename(n[-1]))
for i in range(1,48):
    assert open(f'癸/章/{i:02d}.txt',encoding='utf-8').read()==open(f'{S0}/书/第一卷/{i:02d}章.txt',encoding='utf-8').read()
print('书跟稿一字不差，齐了')
