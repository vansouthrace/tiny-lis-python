import os
from bisect import*
f=os.listdir('/input')[0]
d=map(int,open('/input/'+f,'rb').read().split())
t=next(d);o=[]
for _ in range(t):
 n=next(d);a=[]
 for _ in range(n):
  x=next(d);i=bisect_left(a,x)
  if i==len(a):a+=[x]
  else:a[i]=x
 o.append(str(len(a)))
open('/output/'+f[:-2]+'out','w').write('\n'.join(o))
