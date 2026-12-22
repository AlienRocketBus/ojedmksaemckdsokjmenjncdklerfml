# 用法：python3 洞.py V 3,7,19       打出第V卷真漏洞里这几条的全文；不写号码就全打
import re,sys,os
t=open(os.path.dirname(os.path.abspath(__file__))+'/卷%s_真漏洞.md'%sys.argv[1],encoding='utf8').read()
w={int(x) for x in re.findall(r'\d+',sys.argv[2])} if len(sys.argv)>2 else None
for m in re.finditer(r'^## (\d+)\..*?(?=^## \d+\.|\Z)',t,re.M|re.S):
    if w is None or int(m[1]) in w: print(m.group(0))
