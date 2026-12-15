import os,bisect as b
f=os.listdir('/input')[0]
a=list(map(int,open('/input/'+f).read().split()))
t=a[0];p=1;o=[]
for _ in range(t):
 n=a[p];p+=1;s=[]
 for x in a[p:p+n]:
  i=b.bisect_left(s,x)
  if i==len(s):s.append(x)
  else:s[i]=x
 p+=n;o.append(str(len(s)))
open('/output/'+f[:-3]+'.out','w').write('\n'.join(o)+'\n')
