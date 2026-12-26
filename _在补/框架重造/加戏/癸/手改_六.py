import re,glob
D='章四/'
def e(n,a,b):
    p=D+f'{n:02d}.txt'; s=re.sub(r'\n+','\n',open(p).read()).strip(); assert s.count(a)==1,(n,s.count(a),a[:30]); s=s.replace(a,b)
    open(p,'w').write(re.sub(r'\n+','\n',s).replace('\n','\n\n')+'\n')
def cut(n,a,b,new=''):
    p=D+f'{n:02d}.txt'; s=re.sub(r'\n+','\n',open(p).read()).strip(); assert s.count(a)==1,(n,s.count(a),a[:30]); i=s.index(a); j=s.index(b,i)+len(b); assert j-i<900
    s=s[:i]+new+s[j:]; open(p,'w').write(re.sub(r'\n+','\n',s).replace('\n','\n\n')+'\n')
e(35,'他觉出来了，把右手伸到灯底下','他觉出来了，把笔帽拧上，把右手伸到灯底下')
e(29,'“嫑惦记我。那间西屋漏雨，','老头等他喘了口气，又学：\n“嫑惦记我。那间西屋漏雨，')
cut(48,'“沙窝子里丢了的城，寻得着么？”','“那就好。”沈鸢说。她拿指头点着那些桶，','沈鸢拿指头点着那些桶，')
e(38,'推出来的那条道，叫它们跟着我跑，早就跑没了。','')
e(38,'树干还在往下压，挤断的枝子掉下来，砸在我肩膀上。\n','')
e(45,'沈鸢拿起剪子，要接着剪。剪子尖在我耳朵边上，嗒嗒嗒嗒地响，合不拢。她把膝盖往我腰上又顶了顶，再试。嗒嗒嗒嗒。','沈鸢拿起剪子，剪子尖在我耳朵边上，嗒嗒嗒嗒地响，合不拢。')
print(sum(len(re.sub(r'\s','',open(f).read())) for f in glob.glob(D+'*.txt')), '只数汉字', sum(len(re.findall(r'[一-鿿〇]',open(f).read())) for f in glob.glob(D+'*.txt')))
