import json,os,urllib.request as q
T=[1<<i for i in range(32)]
N=["abcdefgh"[(i&3)*2+(i>>2&1)]+str(i//4+1) for i in range(32)]
DR=((1,-1),(1,1),(-1,-1),(-1,1))
def j(s,p,k,d,o,t,a,u,c,h):
 y=0;r,f=p>>2,(p&3)*2+(p>>2&1)
 for w in d:
  a1,b=DR[w];z,w1=r+2*a1,f+2*b;m=(r+a1)<<2|f+b>>1;l=z<<2|w1>>1
  if 0<=z<8 and 0<=w1<8 and t>>m&1 and not o>>l&1:
   y=1;z=a|T[m]
   if not k and c<=l<c+4:u.append((s,l,z,h+N[l]))
   else:j(s,l,k,d,o&~T[m],t&~T[m],z,u,c,h+N[l])
 if not y and a:u.append((s,p,a,h))
def g(B,W,K,s):
 u,v=(B,W) if s==0 else (W,B);o=B|W;c=28-28*s;m=(2*s,2*s+1);r=[]
 x=u
 while x:
  b=x&-x;x^=b;p=b.bit_length()-1;k=K>>p&1
  j(p,p,k,(0,1,2,3) if k else m,o^b,v,0,r,c,N[p])
 if r:return list({x[:3]:x for x in r}.values())
 x=u
 while x:
  b=x&-x;x^=b;p=b.bit_length()-1;r0,f=p>>2,(p&3)*2+(p>>2&1)
  for w in (0,1,2,3) if K>>p&1 else m:
   a1,b2=DR[w];z,w1=r0+a1,f+b2
   if 0<=z<8 and 0<=w1<8:
    t=z<<2|w1>>1
    if not o>>t&1:r.append((p,t,0,N[p]+N[t]))
 return r
S=[0]*32;KS=[0]*32
for s in range(32):
 r,f=s>>2,(s&3)*2+(s>>2&1)
 S[s]=(0,0,2,4,7,11,16,0)[r]+3*(1<r<6 and 1<f<6)-(f%7==0)+(r==0)*((f in(2,6))*8+(f==4)*4)
 KS[s]=3*(min(f,7-f)+min(r,7-r))-6
def C(u):return[[sum(u[8*c+i] for i in range(8) if b>>i&1) for b in range(256)]for c in range(4)]
R=C([100+x for x in S]);Z=C(KS);Q=C([-100-x for x in S[::-1]]);X=C([-x for x in KS[::-1]])
def w(t,x):return t[0][x&255]+t[1][x>>8&255]+t[2][x>>16&255]+t[3][x>>24]
def e(B,W,K):
 a=B&~K;b=B&K;c=W&~K;d=W&K
 s=w(R,a)+w(Z,b)+w(Q,c)+w(X,d)
 f=b.bit_count();h=d.bit_count();s+=160*(f-h)
 return s+(100*(a.bit_count()-c.bit_count())+160*(f-h))*(24-(B|W).bit_count())//96
D=10**5
class L:
 def __init__(s):s.t={};s.k=[0]*256;s.h=[0]*2048;s.T=0;s.G=None
 def n(s,B,W,K,i,q,p,d,a,w,y):
  s.N+=1
  if s.N>=s.b:s.a=1;return 0
  if q>=40 or p>=400:return 0
  x=B|W<<32|K<<64|i<<96|q<<97|(p>272)*p<<103;v=s.t.get(x);U=None
  if v and v[0]>=d:
   z,f,U=v[1],v[2],v[3]
   if f==1 or f==2 and z>=w or f==3 and z<=a:s.G=U if y==0 else s.G;return z
  V=g(B,W,K,i)
  if not V:return -D+y
  if d<=0 and not V[0][2]:
   z=(e(B,W,K)+2+4*len(V))*(1-2*i)
   return z*(40-q)//40 if z>0 else z
  o=28-28*i;S=[]
  for f,t,A,h in V:
   v2=(f,t,A,h)
   if v2==U:z=6e5
   elif A:z=5e5+A.bit_count()*8+(A&K).bit_count()*4
   elif o<=t<o+4:z=4e5
   elif v2 in(s.k[y*2],s.k[y*2+1]):z=3e5
   else:z=s.h[i*1024+f*32+t]
   S.append((-z,)+v2)
  S.sort();a0=a;B2=-D-1;G=V[0]
  for II,(_,f,t,A,h) in enumerate(S):
   w2=K>>f&1;C=o<=t<o+4
   nB=B^T[f]|T[t] if i==0 else B&~A;nW=W&~A if i==0 else W^T[f]|T[t]
   nK=K&~A^T[f]|T[t] if w2 else K&~A|T[t] if C else K&~A
   nq=(q+1)*(not A)
   if II==0:z=-s.n(nB,nW,nK,i^1,nq,p+1,d-1,-w,-a,y+1)
   else:
    r=d-1-(not A and not C and d>=3 and II>=3)
    z=-s.n(nB,nW,nK,i^1,nq,p+1,r,-a-1,-a,y+1)
    if not s.a and a<z<w:z=-s.n(nB,nW,nK,i^1,nq,p+1,d-1,-w,-a,y+1)
   if s.a:return 0
   if z>B2:B2=z;G=(f,t,A,h)
   if z>a:a=z
   if a>=w:
    if not A and not C:
     s.k[y*2+1]=s.k[y*2];s.k[y*2]=G;s.h[i*1024+f*32+t]+=d*d
    break
  if len(s.t)>3e5:s.t.clear()
  s.t[x]=(d,B2,3 if B2<=a0 else 2 if B2>=w else 1,G)
  if y==0:s.G=G
  return B2
 def R(s,B,W,K,i,q,p):
  V=g(B,W,K,i)
  if len(V)==1:return V[0]
  s.b=(47e3,32e3,22e3,15500,11000)[sum((B|W).bit_count()>x for x in(5,8,11,15))]
  if s.T>1.5e7:s.b=3500 if s.T<=1.7e7 else 1200
  s.N=0;s.a=0;G=V[0]
  for d in range(1,65):
   z=s.n(B,W,K,i,q,p,d,-D-1,D+1,0)
   if s.a:break
   G=s.G
  s.T+=s.N;return G
U=os.getenv("MAKEFUN_ENV_URL")
def P2(p,b):
 r=q.Request(U+p,json.dumps(b).encode(),{"content-type":"application/json"})
 for _ in range(3):
  try:
   with q.urlopen(r) as x:return json.load(x)
  except:pass
 return{"status":"done"}
if __name__=="__main__":
 E1=L()
 while True:
  A=P2("/game",{})
  if A["status"]=="done":break
  while A["status"]=="your_move":
   t=A["position"].split();B=W=K=0
   for i,ch in enumerate(t[0]):B|=T[i]*(ch in'bB');W|=T[i]*(ch in'wW');K|=T[i]*(ch in'BW')
   try:m=E1.R(B,W,K,t[1]!='b',int(t[2]),A["plies"])[3]
   except:m=""
   if m not in A["legal_moves"]:m=A["legal_moves"][0]
   A=P2("/move",{"game":A["game"],"move":m})
