from 七 import *
cut(28,'坡底下，上来了一根白须子。\n','寻那个大的去了。\n','')
c=lambda s: len(re.sub(r'\s','',s))
import difflib
M={**{i:[i] for i in range(1,13)},13:[13,14],**{i:[i+1] for i in range(14,34)},34:[35,36],35:[37],36:[38,39],37:[40],38:[41],39:[42],40:[43],41:[44,45],42:[46],43:[47],44:[48],45:[49],46:[50],47:[51],48:[52]}
D=I=0
A=''.join(re.sub(r'\s','',l) for i in range(1,53) for l in six(i)[2:]); 
SA=[re.sub(r'\s','',l) for i in range(1,53) for l in six(i)[2:]]; SB=[re.sub(r'\s','',l) for i in range(1,49) for l in rd(i).split('\n')[2:]]
sm=difflib.SequenceMatcher(None,SA,SB,autojunk=False)
for t,a,b,x,y in sm.get_opcodes():
    if t!='equal': D+=sum(map(len,SA[a:b])); I+=sum(map(len,SB[x:y]))
print('删改掉',D,'新写',I, '总',sum(map(len,SB)))
print(c(rd(28)))
