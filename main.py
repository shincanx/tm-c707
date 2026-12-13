from glob import*
f=glob('/input/*')[0]
t=open(f).read().split()
i=1;o=''
while t[i:]:
 R,W=map(int,t[i:(i:=i+2)]);W+=1
 g='#'*W+'#'.join(t[i:(i:=i+R)])+'#'*W
 q={g.find('S')};e=g.find('E');v=q;d=0
 while q and e not in q:
  q={x for p in q for x in(p+1,p-1,p+W,p-W)if g[x]!='#'}-v;v|=q;d+=1
 o+=f'{(e in q)*d or-1}\n'
open('/output/'+f[7:-2]+'out','w').write(o)
