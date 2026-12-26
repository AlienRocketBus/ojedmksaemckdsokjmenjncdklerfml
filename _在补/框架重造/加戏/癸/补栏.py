# 填栏以后主坐补的几条：改 填栏_交稿 之后并栏用
import json
R=json.load(open('填栏_交稿.json',encoding='utf-8')); C={c['ch']:c for x in R for c in x['chapters']}
def 换(n,k,a,b):
    L=C[n][k]; h=[i for i,y in enumerate(L) if a in y]
    if len(h)<1: print('没有',n,k,a[:30]); return
    for i in h: L[i]=L[i].replace(a,b)
for n in (1,503,522,523,544):
    for i,y in enumerate(C[n]['wu']):
        if '钥匙' in y and '末一处（跨卷86' in y: C[n]['wu'][i]=y.replace('末一处（跨卷86','末一处（跨卷259')
if not any('〔伏·547·01〕' in y for y in C[547]['mai']):
    C[547]['mai']+=['〔伏·547·01〕「小伙子，」「几点咧？」→跨卷31','〔伏·547·02〕左手一凉一凉→跨卷64、跨卷96','〔伏·547·03〕夜班那张格子，留在苏衍手里→跨卷31']
if not any('洇开了一片' in y for y in C[522]['mai']): C[522]['mai'].append('〔伏·522·%02d〕皮子上「极西那一点边上，颜色洇开了一片」→跨卷53'%(len(C[522]['mai'])+1))
if not any('背面' in y for y in C[539]['mai']): C[539]['mai'].append('〔伏·539·%02d〕寻人启事背面，「把六个号也抄在了背面」→跨卷355'%(len(C[539]['mai'])+1))
if not any('签字那一格是空的' in y for y in C[540]['dui']): C[540]['dui'].append('〔兑·540·%02d〕陈队没有签的那张表（526）→夹在本子里，「签字那一格是空的」'%(len(C[540]['dui'])+1))
json.dump(R,open('填栏_交稿.json','w'),ensure_ascii=False,indent=1)
R=json.load(open('填栏_交稿.json',encoding='utf-8')); C={c['ch']:c for x in R for c in x['chapters']}
换(1,'wu','末一处（跨卷277，送回先人手心）','跨卷277（搁进先人手心里）→末一处（跨卷305，背朝上躺在座跟前，没有拾）')
换(1,'wu','末一处（跨卷279）','末一处（跨卷305，留在骊山底下）')
for n in (1,2): 换(n,'wu','末一处（跨卷31，改记水账）','跨卷31（改记水账）→末一处（跨卷288）') if n==1 else 换(n,'wu','末一处（跨卷31）','末一处（跨卷288）')
换(2,'wu','末一处（第一卷末在老头手里）','末一处（跨卷306，搁在老头手底下）')
json.dump(R,open('填栏_交稿.json','w'),ensure_ascii=False,indent=1)
