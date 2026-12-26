# 从漏洞单、总账里取现成的刀：漏(卷,[下标…]) 总(章起,章止,跳过的id)
import re,json
R='/home/user/ojedmksaemckdsokjmenjncdklerfml/_在补/'
def 漏(v,idx):
    it=re.split(r'\n(?=## )',open(R+'漏洞单/卷%02d.md'%v).read())[1:]; out=[]
    for k in idx:
        i=it[k]; c=int(re.search(r'【第(\d+)章】',i).group(1))
        m=re.search(r'- 要改的原句：(.*?)\n- 复核人的改法（只供参考）：(.*?)\n- 复核人自查',i,re.S)
        out.append((c,m.group(1).strip(),m.group(2).strip()))
    return out
def 总(a,z,skip=()):
    out=[]
    for x in json.load(open(R+'总账/该怎么定.json'))['rulings']:
        if not x.get('real',True) or set(x['ids'])&set(skip): continue
        out+=[(e['ch'],e['original'],e['replacement']) for e in x.get('edits',[]) if a<=e.get('ch',0)<=z]
    return out
