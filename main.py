import os,bisect
f=os.listdir('/input')[0]
a=[*map(int,open('/input/'+f).read().split())]
t=a[0]
p=1
r=[]
for _ in range(t):
 n=a[p];p+=1;s=[]
 for x in a[p:p+n]:
  i=bisect.bisect_left(s,x)
  if i==len(s):s.append(x)
  else:s[i]=x
 p+=n;r.append(str(len(s)))
open('/output/'+f[:-3]+'.out','w').write('\n'.join(r)+'\n')
