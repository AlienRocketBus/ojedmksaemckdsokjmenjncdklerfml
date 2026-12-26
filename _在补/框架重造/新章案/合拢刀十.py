# 走全书第九拨（走全书_九.json，八个问倒），认的；在 合拢刀九.py 之后下。这一拨没有要命的
import json,os
H=os.path.dirname(os.path.abspath(__file__))
PP=[]
for x in json.load(open(H+'/走全书_九.json'))['all']:
    for k in x['holes']: PP.append((k['v'],k['ch'],k['original'],k['replacement']))
