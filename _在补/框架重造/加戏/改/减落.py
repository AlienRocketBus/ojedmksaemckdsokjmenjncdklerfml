# 减六_卷NN.json → W/D/S/DS/P；各卷改档 from 减落 import 取
import json,os
H=os.path.dirname(os.path.abspath(__file__))
def 取(v,弃=(),弃场=()):
    r=json.load(open(f'{H}/../减六_卷{v:02d}.json',encoding='utf8'))
    坏=lambda c,o: any(c==a and o.strip().startswith(b) for a,b in 弃)
    并={m['into'] for m in r['merges']}; 没={g for m in r['merges'] for g in (m['gone'] if isinstance(m['gone'],list) else [m['gone']])}
    W={m['into']:m['text'] for m in r['merges']}; D=sorted(没)
    P=[(x['ch'],x['old'],x['new']) for x in r['repl'] if x['ch'] not in 并|没 and not 坏(x['ch'],x['old'])]
    P+=[(x['ch'],x['old'],x['new']) for x in r['elsewhere'] if not 坏(x['ch'],x['old'])]
    S=[(s['ch'],s['no'],s['text']) for s in r['scenes'] if (s['ch'],s['no']) not in 弃场 and s['ch'] not in 并|没]
    DS=sorted([(x['ch'],x['no']) for x in r['del_scenes'] if (x['ch'],x['no']) not in 弃场 and x['ch'] not in 并|没],reverse=True)
    return W,D,P,S,DS
