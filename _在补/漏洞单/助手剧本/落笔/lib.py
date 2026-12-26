import re
P='/home/user/ojedmksaemckdsokjmenjncdklerfml/九鼎镇气/书脑.md'
class B:
    def __init__(s): s.t=open(P,encoding='utf8').read()
    def rng(s,c):
        m=re.search(r'^#### 第0*%d章[^\n]*〔章·%03d〕[^\n]*\n'%(c,c),s.t,re.M); assert m,c
        e=[x for x in (s.t.find('\n#### ',m.end()),s.t.find('\n### ',m.end()),s.t.find('\n## ',m.end()),len(s.t)) if x>0]
        return m.start(),min(e)
    def ch(s,c): a,b=s.rng(c); return s.t[a:b]
    def setch(s,c,x): a,b=s.rng(c); s.t=s.t[:a]+x+s.t[b:]
    def sub(s,c,a,b):
        x=s.ch(c); assert x.count(a)==1,(c,x.count(a),a[:30]); s.setch(c,x.replace(a,b))
    def scene(s,c,k,txt):
        """在第k场行末添"""
        x=s.ch(c); ls=x.split('\n'); i=[j for j,l in enumerate(ls) if re.match(r'\s+%s[\.．、]'%k,l)]
        i0=[j for j,l in enumerate(ls) if l.startswith('- **场次**')][0]
        i=[j for j in i if j>i0]; assert i,(c,k); ls[i[0]]+=txt; s.setch(c,'\n'.join(ls))
    def newscene(s,c,k,txt):
        """在第k场之後插一行"""
        x=s.ch(c); ls=x.split('\n'); i0=[j for j,l in enumerate(ls) if l.startswith('- **场次**')][0]
        i=[j for j,l in enumerate(ls) if j>i0 and re.match(r'\s+%s[\.．、]'%k,l)]; assert i,(c,k)
        j=i[0]+1
        while j<len(ls) and ls[j].startswith('  ') and not re.match(r'\s+\d+[\.．、]',ls[j]) and ls[j].strip(): j+=1
        ls.insert(j,'  '+txt); s.setch(c,'\n'.join(ls))
    def fu(s,c,txt):
        """添一条伏，自续号"""
        x=s.ch(c); n=max([int(v) for v in re.findall(r'〔伏·%03d·(\d+)〕'%c,x)]+[0])+1; tag='〔伏·%03d·%02d〕'%(c,n)
        ls=x.split('\n'); i=[j for j,l in enumerate(ls) if l.startswith('- **埋**')]; assert i,c; i=i[0]
        if re.match(r'- \*\*埋\*\*[：:]\s*$',ls[i]):
            j=i
            while j+1<len(ls) and ls[j+1].startswith('  - '): j+=1
            ls.insert(j+1,'  - %s%s'%(tag,txt))
        else: ls[i]=ls[i].rstrip().rstrip('。')+'；%s%s。'%(tag,txt)
        s.setch(c,'\n'.join(ls)); return tag
    def dui(s,c,txt):
        x=s.ch(c); ls=x.split('\n'); i=[j for j,l in enumerate(ls) if l.startswith('- **兑**')]; assert i,c; i=i[0]
        if re.match(r'- \*\*兑\*\*[：:]\s*$',ls[i]):
            n=max([int(v) for v in re.findall(r'〔兑·%03d·(\d+)〕'%c,x)]+[0])+1
            j=i
            while j+1<len(ls) and ls[j+1].startswith('  - '): j+=1
            ls.insert(j+1,'  - 〔兑·%03d·%02d〕%s'%(c,n,txt))
        else: ls[i]=ls[i].rstrip().rstrip('。')+'；'+txt+'。'
        s.setch(c,'\n'.join(ls))
    def rep(s,a,b):
        assert s.t.count(a)==1,(s.t.count(a),a[:40]); s.t=s.t.replace(a,b)
    def save(s): open(P,'w',encoding='utf8').write(s.t)
