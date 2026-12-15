import os
from bisect import*
p='/input/'+os.listdir('/input')[0]
a=[*map(int,open(p).read().split())];i=1;o=[]
for _ in[0]*a[0]:
 t=[]
 for x in a[i+1:i+a[i]+1]:
  j=bisect_left(t,x);t[j:j+1]=[x]
 i+=a[i]+1;o+=str(len(t)),
open('/output/'+p[7:-2]+'out','w').write('\n'.join(o))
