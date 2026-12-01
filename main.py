import json,os,urllib.request as u,urllib.error as t
A=(0,1,3,6,10,15,22,0)
S=[];R=[];Y=[];Q=[];K1=[];B1=[];W1=[];Z=[]
for q in range(32):
 r=q>>2;c=q&3;f=2*c+(r&1);s=[];j=[]
 for a,b in((1,-1),(1,1),(-1,-1),(-1,1)):
  x=r+a;y=f+b;X=r+2*a;Y2=f+2*b
  s.append(x*4+(y-(x&1))//2 if 0<=x<8 and 0<=y<8 else -1)
  j.append(X*4+(Y2-(X&1))//2 if 0<=X<8 and 0<=Y2<8 else -1)
 S.append(tuple(s));R.append((7-r)*4+(f-((7-r)&1))//2);Z.append(chr(97+f)+str(r+1))
 v=A[r]+(3 if 2<=r<=5 and 2<=f<=5 else 0)-(1 if f in(0,7) else 0)+(8 if r==0 and f in(2,6) else 4 if r==0 and f==4 else 0)
 Y.append(v);Q.append(2*(min(f,7-f)+min(r,7-r))-2)
 k=[];b=[];w=[]
 for d in range(4):
  if j[d]>=0:k.append((s[d],j[d]));(b if d<2 else w).append((s[d],j[d]))
 K1.append(tuple(k));B1.append(tuple(b));W1.append(tuple(w))
N=0;T={};L=[0]*80;H={};D=4000
class X(Exception):pass
def j(q,p,c,o,e,k,T,C,O):
 a=0
 for m,l in T[q]:
  if o>>l&1 or not e>>m&1:continue
  a=1;n=c|1<<m
  if not k and C>>l&1:O.append((p+(l,),n,1))
  else:j(l,p+(l,),n,o&~(1<<m),e&~(1<<m),k,T,C,O)
 if not a and c:O.append((p,c,0))
def g(B,W,K,s):
 U=B if s==0 else W;E=W if s==0 else B;O=B|W;C=4026531840 if s==0 else 15;Y2=[]
 m=U
 while m:
  b=m&-m;q=b.bit_length()-1;m^=b;k=K>>q&1
  j(q,(q,),0,O&~b,E,k,K1 if k else B1 if s==0 else W1,C,Y2)
 if Y2:return Y2,1
 m=U
 while m:
  b=m&-m;q=b.bit_length()-1;m^=b;k=K>>q&1
  for d in((0,1,2,3) if k else (0,1) if s==0 else (2,3)):
   x=S[q][d]
   if x>=0 and not O>>x&1:Y2.append(((q,x),0,1 if not k and C>>x&1 else 0))
 return Y2,0
def V(B,W,K,s):
 a=0;p=0;m=B
 while m:
  b=m&-m;q=b.bit_length()-1;m^=b
  if K>>q&1:a+=260;p+=Q[q]
  else:a+=100;p+=Y[q]
 m=W
 while m:
  b=m&-m;q=b.bit_length()-1;m^=b;z=R[q]
  if K>>q&1:a-=260;p-=Q[z]
  else:a-=100;p-=Y[z]
 n=(B|W).bit_count();x=a+p+a*(24-n)//96
 return x if s==0 else -x
def o(M,t,y,K):
 a=L[y]
 def e(v):
  z=v[0][0]<<5|v[0][-1]
  return 100000 if v==t else (v[1].bit_count()*100+(v[1]&K).bit_count()*160)*2+(400 if v[2] else 0)+(300 if z==a else 0)+H.get(z,0)//16
 M.sort(key=e,reverse=1)
def h(B,W,K,s,v):
 p,w,z=v;f=p[0];e=p[-1]
 if s==0:B=B&~(1<<f)|1<<e;B&=~w;W&=~w
 else:W=W&~(1<<f)|1<<e;W&=~w;B&=~w
 k=K>>f&1;K&=~(1<<f);K&=~w
 if k or z:K|=1<<e
 return B,W,K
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
 for n,w in enumerate(M):
  B2,W2,K2=h(B,W,K,u,w);l=0 if w[1] else q+1
  r=-s(B2,W2,K2,u^1,d-1,-Y,-x,y+1,l)
  if r>b:b=r;v=w
  if r>x:
   x=r
   if x>=Y:break
 if b<=A:F=2
 elif b>=Y:
  F=1;p=v[0][0]<<5|v[0][-1];L[y]=p
  H[p]=H.get(p,0)+d*d
 else:F=0
 if len(T)>300000:T.clear()
 T[k]=(d,F,b,v);return b
def C(B,W,K,u,q,z):
 global N,D
 M,i=g(B,W,K,u)
 if len(M)==1:return M[0]
 D=4000 if z<=20 else 2000
 o(M,None,0,K);b=M[0];N=0
 for d in range(1,16):
  try:
   v=-100001
   for w in M:
    B2,W2,K2=h(B,W,K,u,w)
    r=-s(B2,W2,K2,u^1,d-1,-100001,-v,1,0 if w[1] else q+1)
    if r>v:v=r;b=w
   M.remove(b);M.insert(0,b)
  except X:break
 return b
E=os.environ.get("MAKEFUN_ENV_URL") or exit("MAKEFUN_ENV_URL is not set")
def p(a,b):
 r=u.Request(E+a,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(r) as z:return json.load(z)
 except t.HTTPError as x:exit(x)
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
  B,W,K,d,q=f(G2["position"]);v=C(B,W,K,d,q,G2["game"]);m="".join(Z[a] for a in v[0]);L2=G2["legal_moves"]
  if m not in L2:m=L2[0]
  G2=p("/move",{"game":G2["game"],"move":m})
