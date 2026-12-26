# 走全书第七拨（走全书_七.json，按卷再逐字读），认的；在 合拢刀七.py 之后下。这一拨没有要命的
import json,os
H=os.path.dirname(os.path.abspath(__file__))
PP=[]
for x in json.load(open(H+'/走全书_七.json'))['all']:
    for k in x['holes']:
        w=k['replacement']
        if k['ch']==194: w=w.replace('满县城的灯灭了','满巷子的灯灭了')
        PP.append((k['v'],k['ch'],k['original'],w))
