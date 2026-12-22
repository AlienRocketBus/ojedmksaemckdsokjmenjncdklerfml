import json,sys
sys.path.insert(0,'/tmp/claude-0/-home-user-ojedmksaemckdsokjmenjncdklerfml/9d500635-a9c5-5d5c-a575-d10b75c8a014/scratchpad/qi')
import lib
src,dst,js=sys.argv[1:4]
lib.P=src
class B(lib.B): pass
b=B()
M=json.load(open(js)); bad=0
for q in M:
    o,r,c=q['original'],q['replacement'],q['ch']
    try:
        if c: b.sub(c,o,r)
        else: b.rep(o,r)
    except AssertionError as e:
        bad+=1; print('✗',q['src'],c,e,o[:60])
open(dst,'w').write(b.t); print('成',len(M)-bad,'坏',bad)
