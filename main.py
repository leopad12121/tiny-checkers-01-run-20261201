import json,os,http.client as H,urllib.parse as P
# tiny checkers: 32 dark squares a1..h8, b=black man(1) B=king(2) w=-1 W=-2, side +1/-1
F="abcdefgh"
N=[F[(i%4)*2+(i//4)%2]+str(i//4+1)for i in range(32)]
def I(r,f):return r*4+(f-r%2)//2
A=[[]for _ in range(32)];B=[[]for _ in range(32)];G=[[]for _ in range(32)];K=[[]for _ in range(32)]
for i in range(32):
 r=i//4;f=i%4*2+r%2
 for s in(1,-1):
  for d in(-1,1):
   a,b=r+s,f+d
   if 0<=a<8 and 0<=b<8:(A if s>0 else B)[i].append(I(a,b))
   c,e=r+2*s,f+2*d
   if 0<=c<8 and 0<=e<8:(G if s>0 else K)[i].append((I(a,b),I(c,e)))
MP=[0,2,5,9,14,20,28,0];KP=[0,1,2,3,3,2,1,0];CE=[0,1,2,2,2,2,1,0]
VT=[0]*160
for i in range(32):
 r,f=i//4,(i%4)*2+(i//4)%2
 VT[96+i]=100+MP[r]+CE[f]+(4 if r==0 else 0)
 VT[128+i]=150+KP[r]+CE[f]
 VT[32+i]=-(100+MP[7-r]+CE[f]+(4 if r==7 else 0))
 VT[i]=-(150+KP[7-r]+CE[f])
def ev(b):
 s=0
 for i,p in enumerate(b):
  if p:s+=VT[(p+2)*32+i]
 return s
def j(b,s,i,q,w,o):
 p=b[i];k=abs(p)==2;d=(G[i]+K[i])if k else(G[i]if s>0 else K[i]);m=0
 for v,l in d:
  if b[v]*s<0 and not b[l]:
   m=1;z=b[v];b[v]=0;b[i]=0;b[l]=p;q.append(l);w.append(v)
   if not k and l//4==(7 if s>0 else 0):o.append((list(q),list(w)))
   else:j(b,s,l,q,w,o)
   q.pop();w.pop();b[v]=z;b[i]=p;b[l]=0
 if not m and len(q)>1:o.append((list(q),list(w)))
def gen(b,s):
 c=[]
 for i,p in enumerate(b):
  if p*s>0:j(b,s,i,[i],[],c)
 if c:return c
 o=[]
 for i,p in enumerate(b):
  if p*s>0:
   for l in((A[i]+B[i])if abs(p)==2 else(A[i]if s>0 else B[i])):
    if not b[l]:o.append(([i,l],[]))
 return o
M=100000;TT={};ND=0;BG=9000
class O(Exception):pass
def Z(v,p):return v-p if v>M-1000 else v+p if v<-M+1000 else v
def sr(b,s,d,a,be,nc,pl,q):
 global ND
 ND+=1
 if ND>BG:raise O
 if nc>=40:return 0
 k=(tuple(b),s,nc);e=TT.get(k)
 if e and e[0]>=d:
  v=Z(e[1],pl)
  if e[2]==0:return v
  if e[2]==1 and v>a:a=v
  elif e[2]==2 and v<be:be=v
  if a>=be:return v
 m=gen(b,s)
 if not m:return -M+pl
 if d<=0:
  c=[x for x in m if x[1]]
  if not c or q<=0:return s*ev(b)
  m=c;d=0
 bm=e[3]if e else None
 def o(x):
  if x==bm:return-10**9
  v=0
  for t in x[1]:v+=100 if abs(b[t])==1 else 150
  if x[1]:v+=1000
  if abs(b[x[0][0]])==1 and x[0][-1]//4==(7 if s>0 else 0):v+=500
  return-v
 m.sort(key=o);bs=-10**9;bt=m[0];fl=2
 for x in m:
  q2,w=x;nb=b[:];p=nb[q2[0]];nb[q2[0]]=0
  for t in w:nb[t]=0
  nb[q2[-1]]=(2 if abs(p)==2 or q2[-1]//4==(7 if s>0 else 0) else 1)*s
  v=-sr(nb,-s,d-1,-be,-a,0 if w else nc+1,pl+1,q-1)
  if v>bs:bs=v;bt=x
  if v>a:a=v;fl=0
  if a>=be:fl=1;break
 sv=Z(bs,-pl)
 if len(TT)>500000:TT.clear()
 TT[k]=(d,sv,fl,bt)
 return bs
def ch(p,legal=None,pl=0):
 global ND,BG
 BG=16000//(1 if pl<100 else 2 if pl<200 else 3)
 z=p.split();b=[0 if c=='.' else(1 if c=='b' else(2 if c=='B' else(-1 if c=='w' else-2)))for c in z[0]]
 s=1 if z[1]=='b' else-1;nc=int(z[2])if len(z)>2 else 0
 if legal and len(legal)==1:return legal[0]
 m=gen(b,s)
 if not m:return None
 if len(m)==1:return"".join(N[i]for i in m[0][0])
 ND=0;bs=m[0]
 for d in range(2,14):
  try:
   sc=[]
   for x in m:
    q2,w=x;nb=b[:];t=nb[q2[0]];nb[q2[0]]=0
    for u in w:nb[u]=0
    nb[q2[-1]]=(2 if abs(t)==2 or q2[-1]//4==(7 if s>0 else 0) else 1)*s
    sc.append((-sr(nb,-s,d-1,-10**9,10**9,0 if w else nc+1,1,12),x))
   sc.sort(key=lambda t:-t[0]);bs=sc[0][1]
  except O:break
 mv="".join(N[i]for i in bs[0])
 if legal and mv not in legal:return legal[0]
 return mv
def post(C,p,b):
 for _ in range(3):
  try:
   C.request('POST',p,json.dumps(b),{'Content-Type':'application/json'})
   r=C.getresponse();d=json.loads(r.read())
   if r.status==200:return d
  except Exception:pass
  try:C.close()
  except Exception:pass
 raise Exception('post '+p)
def main():
 u=P.urlparse(os.environ['MAKEFUN_ENV_URL'])
 C=H.HTTPConnection(u.hostname,u.port or 80,timeout=9)
 while 1:
  g=post(C,'/game',{})
  if g.get('status')=='done':break
  while g.get('status')=='your_move':
   try:
    g=post(C,'/move',{'game':g['game'],'move':ch(g['position'],g.get('legal_moves'),g.get('plies',0))})
   except Exception:
    g=post(C,'/game',{})
if __name__=='__main__':main()
