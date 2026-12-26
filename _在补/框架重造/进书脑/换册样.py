import re
样=[re.compile(x,re.M) for x in [r'(?<=\| )\d{1,3}(?:（[^（）|]*）)?(?:[、—，]\s*\d{1,3}(?:（[^（）|]*）)?)*(?= \|)',r'第\s*0?\d+(?:\s*[、—，和起至到/]\s*(?:第)?0?\d+)*\s*章',r'〔(?:伏|兑|章)·\d{3}(?:·\d+)?〕',r'(?<=（)\d{1,3}(?:[、—，]\d{1,3})*(?:起)?(?=）)',r'(?<=\| )(?:\d{1,3}、)*\d{1,3}(?=起，|往后，到)',r'(?<=往后，到)\d{1,3}(?= \|)']]
def 换(s,新,log=None):
    ok=set()
    for p in 样:
        for m in p.finditer(s):
            for d in re.finditer(r'\d+',m.group(0)):
                if m.group(0).startswith('〔') and d.start()>5: continue
                ok.add(m.start()+d.start())
    def f(m):
        n=int(m.group(0))
        if m.start() not in ok:
            if log is not None and 3<=n<=400: log.append(s[max(0,m.start()-16):m.end()+10].replace('\n','⏎'))
            return m.group(0)
        w=str(新(n)); return w.zfill(len(m.group(0))) if len(m.group(0))==3 or m.group(0).startswith('0') else w
    return re.sub(r'(?<![\d.])\d{1,3}(?!\d)',f,s)
