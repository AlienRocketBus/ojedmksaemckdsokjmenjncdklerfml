import re
R='/home/user/ojedmksaemckdsokjmenjncdklerfml/'
E=[('印着红章的告示贴满了塬。','印着红章的告示贴满了塬：当场兑现，领赏请排队。'),
('请他去按石门：不逼，得他自己愿意。','请他去按石门：灯替他点着，大衣替他披上，热水替他晾着，不逼，得他自己愿意。'),
('苏衍把手举起来：「这一处，是按你们那道石门按的。」「……拇指一处。」「也是。」「指甲，掉了两个。」「在你们那间锁着的屋里，掉的。」','苏衍把手举起来：「这一处，是叫你们那口鼎咬的。」「……拇指一处。」「也是。」「指甲，掉了两个。」「刨你们塌下来的土，刨掉的。底下还埋着人。」'),
('听着那头吱扭，吱扭，往下放了三个人。','听着那头吱扭，吱扭，往下放了三个人。头一个，帽子上写着一六，嫌人家催命，鞋还没有提上。')]
for p in ('骨架一.txt',R+'九鼎镇气/书脑.md'):
    s=open(p,encoding='utf-8').read()
    for a,b in E:
        assert s.count(a)==1,(p,s.count(a),a[:24]); s=s.replace(a,b)
    open(p,'w',encoding='utf-8').write(s)
src=open('改三.py',encoding='utf-8').read()
i=src.index("oldl=set("); j=src.index("p=R+'九鼎镇气/书脑.md'")
import docx
from docx.shared import Pt,RGBColor,Cm
from docx.oxml.ns import qn
old=open('骨架一_二稿.txt',encoding='utf-8').read(); t=open('骨架一.txt',encoding='utf-8').read()
exec(src[i:j])
