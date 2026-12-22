# 用法：python3 章.py 64-68        打出这几章的完整剧情案；加「场」只打场次等要紧几栏：python3 章.py 64-68 场
import re,sys,os
t=open(os.path.dirname(os.path.abspath(__file__))+'/书脑快照.md',encoding='utf8').read()
a,*z=[int(x) for x in re.findall(r'\d+',sys.argv[1])]; z=z[0] if z else a; lean=len(sys.argv)>2
for c in range(a,z+1):
    m=re.search(r'^#### 第0*%d章[^\n]*〔章·%03d〕.*?(?=^#{2,4} |\Z)'%(c,c),t,re.M|re.S)
    if not m: print('没有第%d章'%c); continue
    x=m.group(0)
    if lean:
        o=[];on=True
        for l in x.split('\n'):
            if l.startswith('#### '): on=True
            elif l.startswith('- **'): on=bool(re.match(r'- \*\*(只记一件|日期|在场|望气之验|开篇|场次|揭示|钩)',l))
            if on: o.append(l)
        x='\n'.join(o)
    print(x)
