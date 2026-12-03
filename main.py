import json,os,sys,urllib.request as u,urllib.error as e
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
F="abcdefgh";R=[];Sq=[]
for i in range(32):
 r=i//4;f=(i%4)*2+(r&1);R.append((r,f));Sq.append(F[f]+str(r+1))
S=[[] for _ in range(32)];J=[[] for _ in range(32)]
for i in range(32):
 r,f=R[i]
 for a,b in((1,-1),(1,1),(-1,-1),(-1,1)):
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8 and (x+y)%2==0:
   t=x*4+y//2;S[i].append((t,a))
   x,y=r+2*a,f+2*b
   if 0<=x<8 and 0<=y<8:J[i].append((t,x*4+y//2,a))
P=[0]*32;K=[0]*32
for i in range(32):
 r,f=R[i];c=(7-abs(2*f-7))//2;P[i]=r*7+c*2+(6 if r==0 else 0);K[i]=c*2+(7-abs(2*r-7))//2*2
Z=[0]*32
VT=(Z,[100+P[i] for i in range(32)],[170+K[i] for i in range(32)],[-(100+P[31-i]) for i in range(32)],[-(170+K[31-i]) for i in range(32)])
def Q(p):
 a=p.split();m={"b":1,"B":2,"w":3,"W":4}
 return bytes(m.get(c,0) for c in a[0]),(1 if a[1]=="b" else -1),int(a[2])
def G(b,s):
 w=bytearray(b);o=[];e=(3,4) if s>0 else (1,2);f=1 if s>0 else -1;l,h=(28,32) if s>0 else (0,4)
 def C(i,p):
  q=w[i];k=q==2 or q==4;a=0
  for m,t,d in J[i]:
   z=w[m]
   if (z==e[0] or z==e[1]) and not w[t] and (k or d==f):
    w[m]=0;w[i]=0;w[t]=q
    if not k and l<=t<h:w[t]=q+1;o.append((p+(t,),bytes(w),1));w[t]=q
    else:C(t,p+(t,))
    w[m]=z;w[i]=q;w[t]=0;a=1
  if not a and len(p)>1:o.append((p,bytes(w),1))
 for i in range(32):
  q=w[i]
  if q and (q<3)==(s>0):C(i,(i,))
 if o:return o
 for i in range(32):
  q=w[i]
  if q and (q<3)==(s>0):
   k=q==2 or q==4
   for t,d in S[i]:
    if not w[t] and (k or d==f):
     c=bytearray(w);c[i]=0;c[t]=q+1 if not k and l<=t<h else q;o.append(((i,t),bytes(c),0))
 return o
def E(b,s):
 t=0;v=VT
 for i,p in enumerate(b):t+=v[p][i]
 return s*t
class A(Exception):pass
Ct=[0];T={};H={}
def V(b,s,d,a,z,y,n):
 Ct[0]+=1
 if Ct[0]>8000:raise A
 if n>=40:return 0
 k=(b,s);g=T.get(k);m=None
 if g and g[0]>=d:
  m=g[3]
  if g[2]==0:return g[1]
  if g[2]==1 and g[1]>=z:return g[1]
  if g[2]==-1 and g[1]<=a:return g[1]
 g=G(b,s)
 if not g:return -99999+y
 if d<=0:
  g=[x for x in g if x[2]]
  if not g:return E(b,s)
  if y>60:return E(b,s)
 if len(g)>1:
  q=[]
  for x in g:
   v=H.get((x[0][0],x[0][1]),0)+(1000000 if x[0]==m else 0)+(1000+10*len(x[0]) if x[2] else 0);q.append((-v,x))
  q.sort(key=lambda t:t[0]);g=[x for _,x in q]
 B=-10**9;M=None;a0=a
 for p,nb,c in g:
  v=-V(nb,-s,d-1,-z,-a,y+1,0 if c else n+1)
  if v>B:B=v;M=p
  if B>a:a=B
  if a>=z:H[(p[0],p[1])]=H.get((p[0],p[1]),0)+d*d+1;break
 f=1 if B>=z else (-1 if B<=a0 else 0)
 T[k]=(d,B,f,M)
 if len(T)>300000:T.clear()
 return B
def W(p,L):
 b,s,n=Q(p);g=G(b,s)
 if len(g)==1:return "".join(Sq[i] for i in g[0][0])
 M=g[0][0];h=H.get
 try:
  for d in range(1,21):
   Ct[0]=0;a=-10**9;mv=None;B=-10**9
   for pth,nb,c in sorted(g,key=lambda x:-h((x[0][0],x[0][1]),0)):
    v=-V(nb,-s,d-1,-10**9,-a,1,0 if c else n+1)
    if v>B:B=v;mv=pth
    if B>a:a=B
   M=mv
 except A:pass
 v="".join(Sq[i] for i in M)
 return v if v in L else L[0]
def D(t,y):
 q=u.Request(U+t,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 with u.urlopen(q) as r:return json.load(r)
while 1:
 try:g=D("/game",{})
 except Exception:break
 if g["status"]=="done":break
 while g["status"]=="your_move":
  try:g=D("/move",{"game":g["game"],"move":W(g["position"],g["legal_moves"])})
  except e.HTTPError:
   try:g=D("/move",{"game":g["game"],"move":g["legal_moves"][0]})
   except Exception:
    try:g=D("/resign",{"game":g["game"]})
    except Exception:break
  except Exception:
   try:g=D("/resign",{"game":g["game"]})
   except Exception:break
