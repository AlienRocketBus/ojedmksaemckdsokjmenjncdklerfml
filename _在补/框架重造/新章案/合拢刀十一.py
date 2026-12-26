# 走全书第十拨（走全书_十.json，按卷逐字读第三遍），认的；在 合拢刀十.py 之后下。连着两拨（九、十）没有要命的，合拢到此为止
import json,os
H=os.path.dirname(os.path.abspath(__file__))
PP=[]
for x in json.load(open(H+'/走全书_十.json'))['all']:
    for k in x['holes']: PP.append((k['v'],k['ch'],k['original'],k['replacement']))
PP.append((3,94,'她半个身子塞在缝里喊那一下','她喊那一下'))
PP.append((3,92,'那时候他把脸转向了墙。',''))
