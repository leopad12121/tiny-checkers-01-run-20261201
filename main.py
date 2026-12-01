import os,json,http.client
M=100000;BG=16000;TT={};ND=0;LIM=BG
class X(Exception):pass
D={'.':0,'b':1,'B':2,'w':-1,'W':-2}
def I(r,f):return r*4+(f-r%2)//2 if 0<=r<8 and 0<=f<8 and (r+f)%2==0 else -1
N=[];A=[[]for _ in range(32)];B=[[]for _ in range(32)];G=[[]for _ in range(32)];K=[[]for _ in range(32)]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2;N.append("abcdefgh"[f]+str(r+1))
 for d in(-1,1):
  j=I(r+1,f+d)
  if j>=0:A[i].append(j)
  j=I(r-1,f+d)
  if j>=0:B[i].append(j)
  o=I(r+1,f+d);l=I(r+2,f+2*d)
  if o>=0 and l>=0:G[i].append((o,l))
  o=I(r-1,f+d);l=I(r-2,f+2*d)
  if o>=0 and l>=0:K[i].append((o,l))
AR=[0,2,5,9,14,20,28,0];KR=[0,1,2,3,3,2,1,0];CF=[0,1,2,2,2,2,1,0];VT=[0]*160
for i in range(32):
 r=i//4;f=(i%4)*2+r%2
 VT[96+i]=100+AR[r]+CF[f]+(4 if r==0 else 0);VT[128+i]=150+KR[r]+CF[f]
 VT[32+i]=-(100+AR[7-r]+CF[f]+(4 if r==7 else 0));VT[i]=-(150+KR[7-r]+CF[f])
def _j(b,s,i,p,c,o):
 js=(G[i]+K[i]) if abs(b[i])==2 else (G[i] if s>0 else K[i])
 f=0
 for v,l in js:
  if b[v]*s<0 and b[l]==0:
   f=1;t=b[i];x=b[v];b[v]=0;b[i]=0;b[l]=t;p.append(l);c.append(v)
   if abs(t)==1 and l//4==(7 if s>0 else 0):o.append((p[:],c[:]))
   else:_j(b,s,l,p,c,o)
   p.pop();c.pop();b[l]=0;b[i]=t;b[v]=x
 if not f and len(p)>1:o.append((p[:],c[:]))
def gen(b,s):
 o=[]
 for i in range(32):
  if b[i]*s>0:_j(b,s,i,[i],[],o)
 if o:return o
 for i in range(32):
  if b[i]*s>0:
   st=(A[i]+B[i]) if abs(b[i])==2 else (A[i] if s>0 else B[i])
   for l in st:
    if b[l]==0:o.append(([i,l],[]))
 return o
def ev(b):
 s=0
 for i,p in enumerate(b):
  if p:s+=VT[(p+2)*32+i]
 return s
def ap(b,s,m):
 p,c=m;pc=b[p[0]];xs=[b[x] for x in c]
 for x in c:b[x]=0
 b[p[0]]=0;b[p[-1]]=2*s if abs(pc)==1 and p[-1]//4==(7 if s>0 else 0) else pc
 return pc,xs
def un(b,m,pc,xs):
 p,c=m;b[p[-1]]=0;b[p[0]]=pc
 for x,y in zip(c,xs):b[x]=y
def sr(b,s,d,q,pl,a,be,cp):
 global ND;ND+=1
 if ND>LIM:raise X
 if cp>=40:return 0
 ms=gen(b,s)
 if not ms:return -M+pl
 if d<=0:
  cs=[m for m in ms if m[1]]
  if not cs or q<=0:return s*ev(b)
  ms=cs
 a0=a;k=(tuple(b),s,cp);e=TT.get(k);bm=None
 if e and e[0]>=d:
  v=e[1]
  if v>M-999:v-=pl
  elif v<-M+999:v+=pl
  if e[2]==0:return v
  if e[2]==1:a=max(a,v)
  else:be=min(be,v)
  if a>=be:return v
  bm=e[3]
 ms.sort(key=lambda m:99999 if m==bm else 1000+sum(150 if abs(b[x])==2 else 100 for x in m[1])+(500 if abs(b[m[0][0]])==1 and m[0][-1]//4==(7 if s>0 else 0) else 0),reverse=True)
 v=-M-1;fm=None
 for m in ms:
  pc,xs=ap(b,s,m)
  nv=-sr(b,-s,d-1,q-1,pl+1,-be,-a,0 if m[1] else cp+1)
  un(b,m,pc,xs)
  if nv>v:v=nv;fm=m
  if v>a:a=v
  if a>=be:break
 if len(TT)>500000:TT.clear()
 w=v+pl if v>M-999 else v-pl if v<-M+999 else v
 TT[k]=(d,w,1 if a>=be else 2 if v<=a0 else 0,fm)
 return v
def ch(po,lm,pl):
 b=[0]*32;q=po.split();s=1 if q[1]=='b' else -1;cp=int(q[2])
 for i,c in enumerate(q[0]):b[i]=D[c]
 ms=gen(b,s)
 if len(ms)<2:
  r=''.join(N[i] for i in ms[0][0]) if ms else ''
  return r if not lm or r in lm else lm[0]
 global ND,LIM;LIM=BG//(1 if pl<100 else 2 if pl<200 else 3);ND=0
 best=ms[0]
 try:
  for d in range(2,14):
   bv=-M-1;bb=None
   for m in ms:
    pc,xs=ap(b,s,m)
    nv=-sr(b,-s,d-1,12,1,-M,M,0 if m[1] else cp+1)
    un(b,m,pc,xs)
    if nv>bv:bv=nv;bb=m
   best=bb;ms.remove(bb);ms.insert(0,bb)
 except X:pass
 r=''.join(N[i] for i in best[0])
 return r if not lm or r in lm else lm[0]
def post(c,pa,o):
 e=None
 for _ in range(3):
  try:
   c.request('POST',pa,json.dumps(o),{'Content-Type':'application/json'})
   return json.loads(c.getresponse().read())
  except Exception as ex:e=ex;c.close()
 raise e
def main():
 h=os.environ.get('MAKEFUN_ENV_URL','')[7:].split(':')
 c=http.client.HTTPConnection(h[0],int(h[1].split('/')[0]),timeout=9)
 while True:
  try:g=post(c,'/game',{})
  except Exception:break
  if g.get('status')=='done':break
  if g.get('status')!='your_move':break
  mv=ch(g['position'],g.get('legal_moves') or [],g.get('plies',0))
  try:post(c,'/move',{'game':g['game'],'move':mv})
  except Exception:pass
main()
