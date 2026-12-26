import re,glob
D='章四/'
def rd(n): return re.sub(r'\n+','\n',open(D+f'{n:02d}.txt').read()).strip()
def wr(n,s): open(D+f'{n:02d}.txt','w').write(re.sub(r'\n+','\n',s.strip()).replace('\n','\n\n')+'\n')
def e(n,a,b):
    s=rd(n); assert s.count(a)==1,(n,s.count(a),a[:30]); wr(n,s.replace(a,b))
e(47,'这半个月，我听见有人喊谁的名字，都是扑上去捂人家的嘴。','这些天，我听见有人喊谁的名字，都是扑上去捂人家的嘴。')
e(47,'“你哥来了。”我说，“在砖窑里等着你。你那张钱，他给你收着哩。”','“你哥来了，在砖窑。”我说，“你那张钱，他给你收着哩。”')
# 哭了两章，这儿得让人笑一口：论斤那一段收短了放回来
e(45,'他走两步，把我往上掂一掂。\n“我自己走。”我说。\n“嫑动。”他说。','''他一边走一边掂，跟老头说：“毛重一百零八，棉袄六斤，鞋带泥三斤，去了皮，九十九。废铁价，一斤三毛，二十九块七。”
“人家出十万。”沈鸢在后头说。
钱满站住了，算了半天。
“一斤一千零一十。”他说，“鞋上那三斤泥，方才不该扣。”
他背上一下子就稳了，再迈步，先拿脚尖试一试，背的是一筐鸡蛋。
“我自己走。”我说。
“嫑动！磕掉一块，算谁的？”''')
fs=sorted(glob.glob(D+'*.txt'))
for f in fs:
    for l in open(f).read().split('\n'):
        if l.count('“')!=l.count('”'): print('引号',f[-6:],l[:50])
print(sum(len(re.sub(r'\s','',open(f).read())) for f in fs))
md=['---','title: 九鼎镇气 · 第一卷（剧情稿）','---','']
for f in fs:
    p=re.sub(r'\n+','\n',open(f).read()).strip().split('\n'); md+=['# '+p[0],'','*'+p[1]+'*','']
    for x in p[2:]: md+=(['','\\* \\* \\*',''] if x=='---' else [x.replace('*','\\*'),''])
open('t.md','w').write('\n'.join(md))
