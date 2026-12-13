import os
n,=os.listdir('/input')
a=open('/input/'+n).read().split()[1:];o=open('/output/'+n[:-2]+'out','w')
while a:
 r,c=map(int,a[:2]);g='#'.join(a[2:2+r]);a=a[2+r:];v={i for i,x in enumerate(g)if x>'#'};f,e=map(g.index,'SE');f={f};d=0
 while f and e not in f:v-=f;f={x+y for x in f for y in(1,-1,-~c,~c)}&v;d+=1
 print(f and d or-1,file=o)
