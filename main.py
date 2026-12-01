import http.client,json as j,os
E=os.getenv
N=["abcdefgh"[((i%4)*2+(i//4)%2)]+str(i//4+1)for i in range(32)]
def I(r,f):return r*4+(f-r%2)//2 if 0<=r<8 and 0<=f<8 and(r+f)%2==0 else -1
def T(dr):
 o=[[]for _ in range(32)];k=[[]for _ in range(32)]
 for i in range(32):
  r=i//4;f=(i%4)*2+r%2
  for d in(-1,1):
   x=I(r+dr,f+d)
   if x>=0:o[i].append(x)
   y=I(r+2*dr,f+2*d)
   if x>=0 and y>=0:k[i].append((x,y))
 return o,k
A,G=T(1);B,K=T(-1)
MB=[4,2,5,9,14,20,28,0];MW=[0,28,20,14,9,5,2,4];KR=[0,1,2,3,3,2,1,0];CF=[0,1,2,2,2,2,1,0];VT=[0]*160
for i in range(32):
 r=i//4;f=(i%4)*2+r%2;VT[96+i]=100+MB[r]+CF[f];VT[32+i]=-100-MW[r]-CF[f];VT[128+i]=150+KR[r]+CF[f];VT[i]=-150-KR[r]-CF[f]
def jn(b,p,pa,ca,ou,s):
 v=b[p];m=0
 for o,l in(G[p]+K[p] if abs(v)==2 else G[p] if s>0 else K[p]):
  q=b[o]
  if q and q*s<0 and not b[l]:
   m=1;b[o]=0;b[p]=0;b[l]=v;pa.append(l);ca.append(o)
   if abs(v)==1 and(l>27 if s>0 else l<4):ou.append((list(pa),list(ca)))
   else:jn(b,l,pa,ca,ou,s)
   pa.pop();ca.pop();b[p]=v;b[l]=0;b[o]=q
 if not m and len(pa)>1:ou.append((list(pa),list(ca)))
def gen(b,s):
 c=[]
 for i,p in enumerate(b):
  if p*s>0:jn(b,i,[i],[],c,s)
 if c:return c
 return[([i,t],[])for i,p in enumerate(b)if p*s>0 for t in(A[i]+B[i] if abs(p)==2 else A[i] if s>0 else B[i])if not b[t]]
def ev(b):return sum(VT[(p+2)*32+i]for i,p in enumerate(b)if p)
def ap(b,m):
 p,c=m;q=b[p[0]];z=[b[x]for x in c];b[p[0]]=0
 for x in c:b[x]=0
 l=p[-1];b[l]=2 if q==1 and l>27 else -2 if q==-1 and l<4 else q
 return q,z
def un(b,m,q,z):
 p,c=m;b[p[-1]]=0;b[p[0]]=q
 for x,v in zip(c,z):b[x]=v
M=100000;TT={};NODES=0;BG=16000
class BO(Exception):pass
def Z(v,p):return v+p if v>M-500 else v-p if v<-(M-500) else v
def od(mv,b,s,bm):
 def k(m):
  p,c=m;v=1000*bool(c)+500*(abs(b[p[0]])==1 and(p[-1]>27 if s>0 else p[-1]<4))
  for x in c:v+=150 if abs(b[x])==2 else 100
  return(m!=bm,-v)
 return sorted(mv,key=k)
def sr(b,s,d,a,be,pl,nc,q):
 global NODES
 NODES+=1
 if NODES>BG:raise BO
 if nc>=40:return 0
 mv=gen(b,s)
 if not mv:return -M+pl
 if d<=0:
  mv=[m for m in mv if m[1]]
  if not mv or q<=0:return s*ev(b)
 ky=(tuple(b),s,nc)
 if(e:=TT.get(ky))and e[0]>=d:
  v=Z(e[1],-pl)
  if e[2]==0:return v
  if e[2]==1:a=max(a,v)
  elif e[2]==2:be=min(be,v)
  if a>=be:return v
 bm=e[3] if e else None;bs=-10**9;fm=mv[0];fl=2
 for m in od(mv,b,s,bm):
  w,z=ap(b,m);v=-sr(b,-s,d-1,-be,-a,pl+1,0 if m[1] else nc+1,q-1);un(b,m,w,z)
  if v>bs:bs=v;fm=m
  if v>a:a=v;fl=0
  if a>=be:fl=1;break
 if len(TT)>5e5:TT.clear()
 TT[ky]=(d,Z(bs,pl),fl,fm)
 return bs
def choose(pos,plies=0,budget=16000):
 global NODES,BG
 P={"b":1,"B":2,"w":-1,"W":-2};bd=[P.get(c,0)for c in pos[:32]];s=1 if pos[33]=="b" else -1;nc=int(pos[35:]);BG=budget//(1+(plies>=150)+(plies>=250))
 mv=gen(bd,s)
 if len(mv)==1:NODES=1;return"".join(N[i]for i in mv[0][0])
 NODES=0;best=mv[0];ky=(tuple(bd),s,nc);e=TT.get(ky);bm=e[3] if e else None
 for d in range(2,14):
  try:
   a=-10**9;cur=mv[0]
   for m in od(mv,bd,s,bm):
    w,z=ap(bd,m);v=-sr(bd,-s,d-1,-10**9,-a,1,0 if m[1] else nc+1,12);un(bd,m,w,z)
    if v>a:a=v;cur=m
   best=cur
  except BO:break
 return"".join(N[i]for i in best[0])
def post(c,u,o):
 for _ in range(3):
  try:
   c.request("POST",u,j.dumps(o),{"Content-Type":"application/json"});return j.loads(c.getresponse().read())
  except Exception:
   try:c.close()
   except Exception:pass
 return{}
def main():
 try:open(E("MAKEFUN_PROMPT_FILE",""),"rb").read()
 except Exception:pass
 c=http.client.HTTPConnection(E("MAKEFUN_ENV_URL","").split("//")[-1].split("/")[0],timeout=9)
 while 1:
  g=post(c,"/game",{})
  if g.get("status")=="done":return
  while g.get("status")=="your_move":
   m=choose(g["position"],g.get("plies",0))
   if m not in g.get("legal_moves",[]):m=g["legal_moves"][0]
   r=post(c,"/move",{"game":g["game"],"move":m})
   g=r if r.get("status")in("your_move","over")else post(c,"/game",{})
if __name__=="__main__":main()
