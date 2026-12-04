import json,os
from urllib.request import Request,urlopen
U=os.environ["MAKEFUN_ENV_URL"]
def post(p,b):
 r=Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 with urlopen(r) as x:return json.load(x)
def stp(i,d):
 r,k=divmod(i,4)
 if r%2==0:j=(i+3 if k>0 else -1,i+4,i-5 if k>0 else -1,i-4)[d]
 else:j=(i+4,i+5 if k<3 else -1,i-4,i-3 if k<3 else -1)[d]
 return j if 0<=j<32 and abs(j//4-r)==1 else -1
ST=[[stp(i,d) for d in range(4)] for i in range(32)]
JP=[[stp(stp(i,d),d) if stp(i,d)>=0 else -1 for d in range(4)] for i in range(32)]
MD={(i,JP[i][d]):ST[i][d] for i in range(32) for d in range(4) if JP[i][d]>=0}
DR={1:(0,1),3:(2,3),2:(0,1,2,3),4:(0,1,2,3)}
def IC(m):return abs(m[0]//4-m[1]//4)==2
def caps(b,i,p,sd,path,out):
 f=False
 for d in DR[p]:
  m=ST[i][d];l=JP[i][d]
  if l>=0 and b[m] and (b[m]-1)//2!=sd and b[l]==0:
   f=True;t=b[m];b[i]=0;b[m]=0
   if p%2 and l//4 in (0,7):b[l]=p+1;out.append(path+(l,))
   else:b[l]=p;caps(b,l,p,sd,path+(l,),out)
   b[i]=p;b[m]=t;b[l]=0
 if not f and len(path)>1:out.append(path)
def gen(b,sd):
 out=[]
 for i in range(32):
  if b[i] and (b[i]-1)//2==sd:caps(b,i,b[i],sd,(i,),out)
 if out:return out
 mv=[]
 for i in range(32):
  p=b[i]
  if p and (p-1)//2==sd:
   for d in DR[p]:
    j=ST[i][d]
    if j>=0 and b[j]==0:mv.append((i,j))
 return mv
def app(b,m):
 nb=list(b);p=nb[m[0]];nb[m[0]]=0
 for a,z in zip(m,m[1:]):
  if IC((a,z)):nb[MD[(a,z)]]=0
 if p%2 and m[-1]//4 in (0,7):p+=1
 nb[m[-1]]=p;return nb
ADV=(0,3,6,10,15,21,28,0);KV=175;EG=2
def ev(b):
 s=0;pc=0;mt=0
 for i,p in enumerate(b):
  if not p:continue
  pc+=1;r,k=divmod(i,4);f=2*k+(r&1)
  if p%2:
   v=100+ADV[r if p==1 else 7-r]+(4 if 2<=f<=5 else 0)+(5 if r==7*(p//3) else 0)
   s+=v if p==1 else -v;mt+=100 if p==1 else -100
  else:
   v=KV+(14-abs(2*r-7)-abs(2*f-7))//2
   s+=v if p==2 else -v;mt+=KV if p==2 else -KV
 if mt and pc<24:s+=mt*(24-pc)*EG//100
 return s
TT={};KL={};HI=[0]*2048;N=[0];CAP=32000;INF=10**9
def order(b,ms,sd,ply,tm):
 if len(ms)<=1:return ms
 k0=KL.get(ply,(None,None))[0]
 def kf(m):
  if m==tm:return (0,0)
  if IC(m):
   v=0
   for a,z in zip(m,m[1:]):v+=3 if b[MD[(a,z)]]%2==0 else 1
   return (1,-v*16-len(m))
  if m==k0:return (2,0)
  return (3,-HI[sd*1024+m[0]*32+m[1]])
 return sorted(ms,key=kf)
def S(b,sd,dp,a,be,ply,nc):
 N[0]+=1
 if nc>=40:return 0
 if dp<=0:
  ms=gen(b,sd)
  if not ms:return -100000+ply
  if IC(ms[0]):
   bs=-INF
   for m in order(b,ms,sd,ply,None):
    v=-S(app(b,m),sd^1,0,-be,-a,ply+1,0)
    if v>bs:bs=v
    if v>a:a=v
    if a>=be:break
   return bs
  return ev(b) if sd==0 else -ev(b)
 key=(bytes(b),sd,nc) if nc>=20 else (bytes(b),sd)
 en=TT.get(key);tm=None
 if en is not None:
  ed,ef,evv,em=en
  if ed>=dp:
   if ef==0:return evv
   if ef==1 and evv>a:a=evv
   elif ef==2 and evv<be:be=evv
   if a>=be:return evv
  tm=em
 ms=gen(b,sd)
 if not ms:return -100000+ply
 a0=a;bs=-INF;bm=None
 for m in order(b,ms,sd,ply,tm):
  cp=IC(m)
  v=-S(app(b,m),sd^1,dp-1,-be,-a,ply+1,0 if cp else nc+1)
  if v>bs:bs,bm=v,m
  if v>a:a=v
  if a>=be:
   if not cp:
    kl=KL.get(ply,(None,None))
    if kl[0]!=m:KL[ply]=(m,None)
    HI[sd*1024+m[0]*32+m[1]]+=dp*dp
   break
  if N[0]>CAP:break
 if len(TT)<600000:TT[key]=(dp,0 if a0<bs<be else (2 if bs<=a0 else 1),bs,bm)
 return bs
def best(b,sd,nc):
 ms=gen(b,sd)
 if not ms:return None
 if len(ms)==1:return ms[0]
 N[0]=0;bm=ms[0]
 for dp in range(1,41):
  a=-INF;cm=None;cv=-INF
  tm=None
  for m in order(b,ms,sd,0,tm):
   cp=IC(m)
   v=-S(app(b,m),sd^1,dp-1,-INF,INF if a==-INF else -a,1,0 if cp else nc+1)
   if v>cv:cv,cm=v,m
   if v>a:a=v
   if N[0]>CAP:break
  if cm is not None:bm=cm
  if N[0]>CAP:break
 return bm
MP={'.':0,'b':1,'B':2,'w':3,'W':4}
def alg(m):return ''.join(chr(97+2*(i%4)+(i//4&1))+str(i//4+1) for i in m)
while True:
 g=post('/game',{})
 if g.get('status')=='done':break
 while g.get('status')=='your_move':
  f=g['position'].split();b=[MP[c] for c in f[0]];sd=0 if f[1]=='b' else 1
  m=best(b,sd,int(f[2]));s=alg(m) if m else g['legal_moves'][0]
  g=post('/move',{'game':g['game'],'move':s})
