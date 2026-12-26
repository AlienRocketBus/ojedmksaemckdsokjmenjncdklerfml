# 走全书第五拨（走全书_五.json，按卷逐字读），认的；在 合拢刀五.py 之后下
import json,os
H=os.path.dirname(os.path.abspath(__file__))
J={x['who']:x for x in json.load(open(H+'/走全书_五.json'))['all']}
PP=[]
def pp(v,c,o,w): PP.append((v,c,o,w))
for who,n in (('卷一前',5),('卷一后',10),('卷二',10),('卷三',6),('卷四',3),('卷五卷六',5),('卷七卷八',4),('卷九卷十',8)):
    assert len(J[who]['holes'])==n,who
    for k in J[who]['holes']: pp(k['v'],k['ch'],k['original'],k['replacement'])
