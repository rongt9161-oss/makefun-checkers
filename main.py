import json,os,sys,urllib.request
U=os.environ["MAKEFUN_ENV_URL"]
M=((-1,-1),(-1,1),(1,-1),(1,1))
NB=9000
def post(p,b):
 r=urllib.request.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 with urllib.request.urlopen(r) as x:return json.load(x)
def O(c):return 'w' if c=='b' else 'b'
def FWD(p):return M if p.isupper() else (M[2:] if p=='b' else M[:2])
def caps(b,i,p,path,out):
 r,c=divmod(i,8);o=O(p.lower());found=False
 for dr,dc in FWD(p):
  mr,mc,nr,nc=r+dr,c+dc,r+2*dr,c+2*dc
  if 0<=nr<8 and 0<=nc<8:
   mi,ni=mr*8+mc,nr*8+nc;q=b[mi]
   if q!='.' and q.lower()==o and b[ni]=='.':
    found=True;nb=list(b);nb[i]='.';nb[mi]='.'
    if p.islower() and nr in (0,7):
     nb[ni]=p.upper();out.append(path+(ni,))
    else:
     nb[ni]=p;caps(nb,ni,p,path+(ni,),out)
 if not found and len(path)>1:out.append(path)
def gen(b,t):
 out=[]
 for i,p in enumerate(b):
  if p!='.' and p.lower()==t:caps(b,i,p,(i,),out)
 if out:return out
 mv=[]
 for i,p in enumerate(b):
  if p=='.' or p.lower()!=t:continue
  r,c=divmod(i,8)
  for dr,dc in FWD(p):
   nr,nc=r+dr,c+dc
   if 0<=nr<8 and 0<=nc<8 and b[nr*8+nc]=='.':mv.append((i,nr*8+nc))
 return mv
def app(b,m):
 nb=list(b);p=nb[m[0]];nb[m[0]]='.'
 for a,z in zip(m,m[1:]):
  if abs(a//8-z//8)==2:nb[(a+z)//2]='.'
 if p.islower() and m[-1]//8 in (0,7):p=p.upper()
 nb[m[-1]]=p;return nb
def ev(b):
 s=0
 for i,p in enumerate(b):
  if p=='.':continue
  r,c=divmod(i,8);v=300 if p.isupper() else 100
  v+=(4-abs(3.5-c))*2
  if p=='b':v+=r*4
  elif p=='w':v+=(7-r)*4
  elif p=='B':v+=7-r
  else:v+=r
  s+=v if p in 'bB' else -v
 return s
N=[0]
def S(b,t,d,a,be):
 N[0]+=1;ms=gen(b,t)
 if not ms:return -99999-d*10
 e=ev(b) if t=='b' else -ev(b)
 if N[0]>NB:return e
 if d==0 and abs(ms[0][0]//8-ms[0][1]//8)==1:return e
 ms.sort(key=len,reverse=True);best=-10**9
 for m in ms:
  v=-S(app(b,m),O(t),d-1 if d>0 else 0,-be,-a)
  if v>best:best=v
  if v>a:a=v
  if a>=be:break
 return best
def best(b,t):
 ms=gen(b,t)
 if len(ms)<=1:return ms[0] if ms else None
 N[0]=0;bm=None
 for dep in range(2,13):
  bv=-10**9;cm=None
  for m in sorted(ms,key=len,reverse=True):
   v=-S(app(b,m),O(t),dep-1,-10**9,10**9)
   if v>bv:bv,cm=v,m
  if N[0]>NB:
   if bm is None:bm=cm
   break
  bm=cm
 return bm
def parse(pos):
 f=pos.split();b=['.']*64
 for i,ch in enumerate(f[0]):
  r=i//4;b[r*8+(i%4)*2+r%2]=ch
 return b,f[1]
def alg(m):return ''.join(chr(97+x%8)+str(x//8+1) for x in m)
def main():
 while True:
  g=post('/game',{})
  if g.get('status')=='done':break
  while g.get('status')=='your_move':
   b,t=parse(g['position']);m=best(b,t);s=alg(m) if m else ''
   if s not in g['legal_moves']:s=g['legal_moves'][0]
   g=post('/move',{'game':g['game'],'move':s})
if __name__=='__main__':main()
