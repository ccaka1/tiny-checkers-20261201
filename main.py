import json,os,sys,urllib.request as u,urllib.error as e
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
NB=[];JM=[]
for i in range(32):
 r=i//4;f=(i%4)*2+(r&1);a=[];c=[]
 for d,g in((1,1),(-1,1),(1,-1),(-1,-1)):
  h,k=f+d,r+g;a.append(k*4+(h//2 if k%2==0 else(h-1)//2)if 0<=h<8 and 0<=k<8 else-1);h+=d;k+=g;c.append(k*4+(h//2 if k%2==0 else(h-1)//2)if 0<=h<8 and 0<=k<8 else-1)
 NB.append(tuple(a));JM.append(tuple(c))
PM=(0,4,8,13,19,26,34,0)
PK=tuple(6-abs(2*((i%4)*2+(i//4&1))-7)//2-abs(2*(i//4)-7)//2 for i in range(32))
N=0;TT={};H={};CAP=15000
def V(b):
 s=0
 for i,p in enumerate(b):
  if p==1:s+=100+PM[i//4]+(5*(i<4))
  elif p==2:s+=150+PK[i]
  elif p==3:s-=100+PM[7-i//4]+(5*(i>27))
  elif p==4:s-=150+PK[i]
 return s
def J(b,w,s,p,P,C,O):
 D=(0,1,2,3)if p in(2,4)else((0,1)if w==0 else(2,3))
 for d in D:
  m=NB[s][d];t=JM[s][d]
  if m<0 or t<0 or b[t]:continue
  q=b[m]
  if w==0 and q not in(3,4):continue
  if w==1 and q not in(1,2):continue
  b[s]=0;b[m]=0;b[t]=p
  if(p==1 and t//4==7)or(p==3 and t//4==0):O.append((P+(t,),C+(m,)))
  else:
   n=len(O);J(b,w,t,p,P+(t,),C+(m,),O)
   if len(O)==n:O.append((P+(t,),C+(m,)))
  b[t]=0;b[m]=q;b[s]=p
def G(b,w):
 A=[];S=[];o=(1,2)if w==0 else(3,4)
 for s in range(32):
  p=b[s]
  if p not in o:continue
  J(b,w,s,p,(s,),(),A)
  if A:continue
  D=(0,1,2,3)if p in(2,4)else((0,1)if w==0 else(2,3))
  for d in D:
   t=NB[s][d]
   if t>=0 and not b[t]:S.append(((s,t),()))
 return A if A else S
def A(b,m):
 P,C=m;p=b[P[0]];t=[b[c] for c in C];b[P[0]]=0
 for c in C:b[c]=0
 b[P[-1]]=p+1 if(p==1 and P[-1]//4==7)or(p==3 and P[-1]//4==0)else p
 return p,t
def U(b,m,p,t):
 P,C=m;b[P[-1]]=0;b[P[0]]=p
 for c,q in zip(C,t):b[c]=q
def O(moves,T):
 return sorted(moves,key=lambda m:-(len(m[1])*100+H.get(m,0)+(10000*(m==T))))
class X(Exception):pass
def S(b,w,d,a,be,pl):
 global N
 N+=1
 if N>CAP:raise X()
 k=(bytes(b),w);q=TT.get(k);T=None
 if q and q[0]>=d:
  T=q[3]
  if q[2]==0:return q[1]
  if q[2]==1 and q[1]>=be:return q[1]
  if q[2]==2 and q[1]<=a:return q[1]
 M=G(b,w)
 if not M:return-100000+pl
 if d<=0:
  C=[m for m in M if m[1]]
  z=V(b)+3*len(M)+5;z=z if w==0 else-z
  if not C:return z
  if z>=be:return be
  if z>a:a=z
  B=z
  for m in O(C,T):
   p,t=A(b,m)
   try:v=-S(b,w^1,0,-be,-a,pl+1)
   except X:U(b,m,p,t);raise
   U(b,m,p,t)
   if v>B:B=v
   if B>=be:return be
   if B>a:a=B
  return B
 B=-1000000;BM=None;oa=a
 for i,m in enumerate(O(M,T)):
  p,t=A(b,m)
  try:
   if i==0:v=-S(b,w^1,d-1,-be,-a,pl+1)
   else:
    v=-S(b,w^1,d-1,-a-1,-a,pl+1)
    if a<v<be:v=-S(b,w^1,d-1,-be,-a,pl+1)
  except X:U(b,m,p,t);raise
  U(b,m,p,t)
  if v>B:B=v;BM=m
  if B>=be:H[m]=H.get(m,0)+d*d;break
  if B>a:a=B
 f=0
 if B<=oa:f=2
 elif B>=be:f=1
 if len(TT)>300000:TT.clear()
 TT[k]=(d,B,f,BM)
 return B
def R(P):
 return"".join("abcdefgh"[(s%4)*2+(s//4&1)]+str(s//4+1)for s in P)
def C(b,w):
 global N
 M=G(b,w)
 if len(M)==1:return R(M[0][0])
 B=M[0]
 for d in range(1,10):
  N=0
  try:
   z=[]
   for m in O(M,None):
    p,t=A(b,m)
    try:v=-S(b,w^1,d-1,-1000000,1000000,1)
    except X:U(b,m,p,t);raise
    U(b,m,p,t);z.append((v,m))
   z.sort(key=lambda x:-x[0]);B=z[0][1]
  except X:break
 return R(B[0])
def P(p,y):
 r=u.Request(E+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(r)as s:return json.load(s)
 except e.HTTPError as x:return{"_e":x.code}
def F(z):
 b=[0]*32
 for i,c in enumerate(z.split()[0]):b[i]={"b":1,"B":2,"w":3,"W":4}.get(c,0)
 return b
while 1:
 g=P("/game",{})
 if g.get("_e")or g.get("status")=="done":break
 while g.get("status")=="your_move":
  z=g["position"];w=0 if z.split()[1]=="b" else 1;b=F(z);m=C(b,w)
  r=P("/move",{"game":g["game"],"move":m})
  if r.get("_e"):
   r=P("/move",{"game":g["game"],"move":g["legal_moves"][0]})
   if r.get("_e"):sys.exit("refused")
  g=r
 print("game",g.get("game"),g.get("outcome"),g.get("reason"),file=sys.stderr)
print("done",g.get("wins"),g.get("draws"),g.get("losses"),file=sys.stderr)
