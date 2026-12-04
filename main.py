import json,os,urllib.request as u
A=(0,1,3,6,10,15,22,0)
S=[];R=[];Y=[];Q=[];K1=[];B1=[];W1=[];Z=[]
for q in range(32):
 r=q>>2;c=q&3;f=2*c+(r&1);s=[];j=[]
 for a,b in((1,-1),(1,1),(-1,-1),(-1,1)):
  x=r+a;y=f+b;X=r+2*a;Y2=f+2*b
  s.append(x*4+(y-(x&1))//2 if x>>3==0==y>>3 else -1)
  j.append(X*4+(Y2-(X&1))//2 if X>>3==0==Y2>>3 else -1)
 S.append(s);R.append((7-r)*4+(7-f-((7-r)&1))//2);Z.append(chr(97+f)+str(r+1))
 v=A[r]+(3 if 1<r<6 and 1<f<6 else 0)-(1 if f%7==0 else 0)+(r==0 and (8 if f%4==2 else 4 if f==4 else 0))
 Y.append(v);Q.append(2*(min(f,7-f)+min(r,7-r))-2)
 k=[];b=[];w=[]
 for d in range(4):
  if j[d]>=0:k.append((s[d],j[d]));(b if d<2 else w).append((s[d],j[d]))
 K1.append(k);B1.append(b);W1.append(w)
N=0;T={};L=[0]*80;H={};D=7000;J=4294967295
class X(Exception):pass
def j(q,a,c,o,e,T,C,O,k,p,n):
 b=0
 for m,l in T[q]:
  if o>>l&1 or not e>>m&1:continue
  b=1;d=c|1<<m;w=p|l<<5*n
  if not k and C>>l&1:O.append(a|l<<5|d<<10|1<<42|w<<43|n+1<<83)
  else:j(l,a,d,o&~(1<<m),e&~(1<<m),T,C,O,k,w,n+1)
 if not b and c:O.append(a|q<<5|c<<10|p<<43|n<<83)
def g(B,W,K,s):
 U=B if s==0 else W;E=W if s==0 else B;O=B|W;C=15<<28 if s==0 else 15;Y2=[]
 m=U
 while m:
  b=m&-m;q=b.bit_length()-1;m^=b;k=K>>q&1
  j(q,q,0,O&~b,E,K1 if k else B1 if s==0 else W1,C,Y2,k,q,1)
 if Y2:return Y2,1
 m=U
 while m:
  b=m&-m;q=b.bit_length()-1;m^=b;k=K>>q&1
  for d in((0,1,2,3) if k else (0,1) if s==0 else (2,3)):
   x=S[q][d]
   if x>=0 and not O>>x&1:
    y=q|x<<5;Y2.append(y|(1<<42 if not k and C>>x&1 else 0)|y<<43|2<<83)
 return Y2,0
def h(B,W,K,s,v):
 f=v&31;e=v>>5&31;w=v>>10&J;z=v>>42&1
 if s==0:B=B&~(1<<f)|1<<e;B&=~w;W&=~w
 else:W=W&~(1<<f)|1<<e;W&=~w;B&=~w
 k=K>>f&1;K&=~(1<<f);K&=~w
 if k or z:K|=1<<e
 return B,W,K
def V(B,W,K,s):
 O=B|W;n=O.bit_count()
 a=0;p=0;t=0;i=0
 m=B
 while m:
  b=m&-m;q=b.bit_length()-1;m^=b
  if K>>q&1:a+=260;t+=Q[q]
  else:
   a+=100;p+=Y[q]
   for d in(0,1):
    x=S[q][d];i+=x>=0 and not O>>x&1
 m=W
 while m:
  b=m&-m;q=b.bit_length()-1;m^=b;z=R[q]
  if K>>q&1:a-=260;t-=Q[z]
  else:
   a-=100;p-=Y[z]
   for d in(2,3):
    x=S[q][d];i-=x>=0 and not O>>x&1
 x=a+p+t*(1+(n<=6))+a*(24-n)//96+5*i
 return x+6 if s==0 else 6-x
def o(M,t,y,K):
 a=L[y]
 def e(v):
  c=v>>10&J;z=(v&31)<<5|v>>5&31
  return 100000 if v==t else (c.bit_count()*100+(c&K).bit_count()*160)*2+(400 if v>>42&1 else 0)+(300 if z==a else 0)+H.get(z,0)//16
 M.sort(key=e,reverse=1)
def s(B,W,K,u,d,A,Y,y,q):
 global N
 N+=1
 if not N&1023 and N>D:raise X
 if q>=40:return 0
 k=B|W<<32|K<<64|u<<96|q<<97;e=T.get(k);t=None
 if e:
  z,F,v,m=e
  if z>=d:
   if F==0:return v
   if F==1 and v>A:A=v
   elif F==2 and v<Y:Y=v
   if A>=Y:return v
  t=m
 M,i=g(B,W,K,u)
 if not M:return -100000+y
 if d<=0 and not i:return V(B,W,K,u)
 o(M,t,y,K);b=-100001;v=M[0];x=A
 for n in M:
  B2,W2,K2=h(B,W,K,u,n);l=0 if n>>10&J else q+1
  r=-s(B2,W2,K2,u^1,d-1,-Y,-x,y+1,l)
  if r>b:b=r;v=n
  if r>x:
   x=r
   if x>=Y:break
 if b<=A:F=2
 elif b>=Y:
  F=1;L[y]=(v&31)<<5|v>>5&31;H[L[y]]=H.get(L[y],0)+d*d
 else:F=0
 if len(T)>3e5:T.clear()
 T[k]=(d,F,b,v);return b
def C(B,W,K,u,q,z):
 global N,D
 M,i=g(B,W,K,u)
 if len(M)==1:return M[0]
 D=7000 if z<=20 else 4500
 o(M,None,0,K);b=M[0];N=0
 for d in range(1,16):
  try:
   v=-100001
   for w in M:
    B2,W2,K2=h(B,W,K,u,w)
    r=-s(B2,W2,K2,u^1,d-1,-100001,-v,1,0 if w>>10&J else q+1)
    if r>v:v=r;b=w
   M.remove(b);M.insert(0,b)
  except X:break
 return b
E=os.environ["MAKEFUN_ENV_URL"]
def p(a,b):
 r=u.Request(E+a,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(r) as z:return json.load(z)
 except Exception as x:exit(x)
def f(p):
 x=p.split();s=x[0];B=W=K=0
 for i,h in enumerate(s):
  if h in"bB":B|=1<<i
  if h in"wW":W|=1<<i
  if h.isupper():K|=1<<i
 return B,W,K,0 if x[1]=='b' else 1,int(x[2])
while 1:
 G2=p("/game",{})
 if G2["status"]=="done":break
 while G2["status"]=="your_move":
  B,W,K,d,q=f(G2["position"]);v=C(B,W,K,d,q,G2["game"]);m="".join(Z[v>>43+5*i&31] for i in range(v>>83));L2=G2["legal_moves"]
  if m not in L2:m=L2[0]
  G2=p("/move",{"game":G2["game"],"move":m})
