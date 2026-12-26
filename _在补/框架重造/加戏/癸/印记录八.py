import json,subprocess,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
r=json.load(open('../一卷盲看_癸八稿.json'))
import glob
names={}
for i in range(1,49):
    for l in open('章八/%02d.txt'%i):
        if l.strip(): names[i]=l.strip().split(' ',1)[1] if ' ' in l.strip() else l.strip(); break
P=lambda s:'\n\n'.join(x.strip() for x in s.split('\n') if x.strip())
o=[]
o.append('读的是四十八章那一本，重写了第28、34、36、46章开头、补过第45章的稿（2026年12月24日发给作者、改过的地方标蓝的那一本）。五个读者都是 AI 扮的，不是真人；从没读过这本书，各读各的，读完四十八章才打分。底下的话一字没有改。\n')
o.append('尺子：50 是网上随手翻到的一般小说；70 是能出版的；85 是《鬼吹灯》《盗墓笔记》里最好的那几卷；95 以上是这辈子读过的最好的探险小说。\n')
o.append('# 总分\n\n| 读者 | 分 |\n|---|---|')
for x in r: o.append('| %s | %d |'%(x['who'],x['score']))
o.append('| **平均** | **%.1f** |\n'%(sum(x['score'] for x in r)/5))
o.append('# 每一章五个人各打几分（十分满）\n\n| 章 | '+' | '.join(x['who'] for x in r)+' | 平均 |\n|------------------|'+'--------|'*6)
T=[{c['ch']:c['t'] for c in x['tension']} for x in r]
for i in range(1,49):
    v=[t[i] for t in T]
    o.append('| %d %s | '%(i,names[i])+' | '.join(('%g'%a) for a in v)+' | %.1f |'%(sum(v)/5))
o.append('')
for x in r:
    o.append('# %s：%d 分\n'%(x['who'],x['score']))
    for k,h in (('score_why','为什么是这个分'),('read_through','读下来怎么样'),('next','会不会接着看，会不会掏钱'),('versus','跟《鬼吹灯》《盗墓笔记》开头比'),('people','喜欢谁、烦谁、怕谁')):
        o.append('## %s\n\n%s\n'%(h,P(x[k])))
    o.append('## 想放下的地方\n')
    for c in x['put_down']: o.append('**第%d章。** %s\n\n*换成怎么写就放不下了：*%s\n'%(c['ch'],P(c['why']),P(c['would'])))
    o.append('## 停不下来的地方\n')
    for c in x['cannot_stop']: o.append('- 第%d章：%s'%(c['ch'],c['why']))
    o.append('\n## 没看明白的\n')
    for c in x['confused']: o.append('- 第%d章「%s」：%s'%(c['ch'],c['quote'],c['what']))
    o.append('\n## 不信的\n')
    for c in x['not_believed']: o.append('- 第%d章「%s」：%s'%(c['ch'],c['quote'],c['why']))
    o.append('\n## 看腻的\n')
    for c in x['repeats']: o.append('- '+c)
    o.append('\n## 每一章看的时候什么感觉\n')
    for c in x['tension']: o.append('- 第%d章（%g分）：%s'%(c['ch'],c['t'],c['note']))
    o.append('')
open('t_记录八.md','w').write('\n'.join(o).replace('[','\\['))
subprocess.run(['pandoc','--columns=20','t_记录八.md','-o','第一卷_打分记录.docx'],check=True)
