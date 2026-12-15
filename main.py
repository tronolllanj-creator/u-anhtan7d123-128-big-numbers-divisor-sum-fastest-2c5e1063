import os,math
def P(n):
 if n<4:return n>1
 d=n-1;s=0
 while d%2==0:d//=2;s+=1
 for a in(2,325,9375,28178,450775,9780504,1795265022):
  if a%n==0:continue
  x=pow(a,d,n)
  if x==1 or x==n-1:continue
  for _ in range(s-1):
   x=pow(x,2,n)
   if x==n-1:break
  else:return 0
 return 1
def R(n):
 c=1
 while 1:
  y=2;r=q=1;g=1
  while g==1:
   x=y;k=0
   while k<r and g==1:y=(y*y+c)%n;q=q*abs(x-y)%n;k+=1;k%128==0 and(g:=math.gcd(q,n))
   g=math.gcd(q,n);r*=2
  if g==n:
   y=x;g=1
   while g==1:y=(y*y+c)%n;g=math.gcd(abs(x-y),n)
  if 1<g<n:return g
  c+=1
def F(n,o):
 if n<2:return
 if P(n):o.append(n);return
 r=math.isqrt(n)
 if r*r==n:F(r,o);F(r,o);return
 d=R(n);F(d,o);F(n//d,o)
def S(n):
 f=[];F(n,f);f.sort();s=1;p=f[0];c=1
 for x in f[1:]:
  if x==p:c+=1
  else:s*=(pow(p,c+1)-1)//(p-1);p=x;c=1
 return s*(pow(p,c+1)-1)//(p-1)
f=os.listdir('/input')[0]
file_path=f"/input/{f}"
with open(file_path)as I:l=I.read().split()
O=[str(S(int(x)))for x in l[1:]]
os.makedirs('/output',exist_ok=1)
with open('/output/'+f[:-3]+'.out','w')as I:I.write('\n'.join(O))
