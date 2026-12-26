import sys
s=''
for a in sys.argv[1:]:
    s+='\n'.join(x for x in open(f'章三/{int(a):02d}.txt').read().split('\n') if x.strip())+'\n=====\n'
print(s)
