import json,os,random
from urllib.request import Request as Q,urlopen
U=os.environ.get("MAKEFUN_ENV_URL")
if not U:os._exit(0)
r=random.Random(1)
Z=[[r.getrandbits(64) for _ in range(32)] for _ in range(4)]
D=Z[0][0]
S=[-1]*128;J=[-1]*128
A=[0,3,6,10,15,21,28,0]
N=100;C=150;T=100000;V=17000
P=[0]*32;O=[0]*32
for q in range(32):
 a=q//4;b=q%4*2+a%2
 for d in range(4):
  x=a+(1,1,-1,-1)[d];y=b+(-1,1,-1,1)[d]
  if 0<=x<8 and 0<=y<8:S[q*4+d]=x*4+y//2
  x+=(1,1,-1,-1)[d];y+=(-1,1,-1,1)[d]
  if 0<=x<8 and 0<=y<8:J[q*4+d]=x*4+y//2
 P[q]=A[a]+2*(2<=a<=5)*(2<=b<=5)-2*(b in(0,7))+6*(a==0)*(b>0);O[q]=3*(min(b,7-b)+min(a,7-a))-6
TT={};HI=[0]*2048;ND=[0];LM=[0];AB=[0]
def I(m):
 while m:
  l=m&-m;yield l.bit_length()-1;m^=l
def G(B,W,K,s):
 o=B|W;u=B if s==0 else W;t=W if s==0 else B;v=[]
 def w(k):return (0,3) if k else ((0,1) if s==0 else (2,3))
 def j(q,o2,t2,p,n,c):
  k=K>>q&1;a,b=w(k);z=0
  for d in range(a,b+1):
   l=J[q*4+d]
   if l<0 or o2>>l&1:continue
   m=S[q*4+d]
   if not t2>>m&1:continue
   z=1;o3=o2&~(1<<m);t3=t2&~(1<<m);c2=c|(1<<m);p2=p|(l<<(5*n))
   if not k and ((s==0 and l>=28) or (s==1 and l<4)):v.append(p2|((n+1)<<60)|(c2<<64))
   else:j(l,o3,t3,p2,n+1,c2)
  if not z and c:v.append(p|(n<<60)|(c<<64))
 for q in I(u):j(q,o&~(1<<q),t,q,1,0)
 if v:return v
 for q in I(u):
  k=K>>q&1;a,b=w(k)
  for d in range(a,b+1):
   y=S[q*4+d]
   if y>=0 and not o>>y&1:v.append(q|(y<<5)|(2<<60))
 return v
def Y(m,B,W,K,S,M,H,s,q):
 n=(m>>60)&15;c=m>>64;f=m&31;e=(m>>(5*(n-1)))&31;w=K>>f&1;g=1-2*s;Q=[B,W]
 x=0 if w else (s==0 and e>27 or s==1 and e<4)
 d=c
 while d:
  l=d&-d;h=l.bit_length()-1;d^=l;o=K>>h&1;v=C if o else N;j=31-h if s==0 else h
  S+=g*(v+(O[j] if o else P[j]));M+=g*v;Q[1-s]&=~l;H^=Z[(1-s)*2+o][h]
 K&=~(1<<f);a=f if s==0 else 31-f;b=e if s==0 else 31-e
 S+=g*((C+O[b]) if w or x else (N+P[b]))-g*((C+O[a]) if w else (N+P[a]))
 if w or x:K|=1<<e
 Q[s]&=~(1<<f);Q[s]|=1<<e;H^=Z[s*2+w][f]^Z[s*2+(1 if w or x else 0)][e]
 if x:M+=g*(C-N)
 return Q[0],Q[1],K,S,M,H^D,0 if c else q+1
def X(B,W,K,S,M,H,q,s,pl,d,a,b):
 ND[0]+=1
 if ND[0]&1023==0 and LM[0] and ND[0]>=LM[0]:AB[0]=1
 if AB[0] or q>=40:return 0
 v=G(B,W,K,s)
 if not v:return -T+pl
 c=v[0]>>64
 if d<=0 and not c:
  n=(B|W).bit_count();z=S+M*(24-n)//96
  return z if s==0 else -z
 y=(H<<6)|q;e=TT.get(y);t=-1
 if e and e[1]>=d:
  z=e[0]
  if e[2]==1 or (e[2]==2 and z>=b) or (e[2]==3 and z<=a):return z
  t=e[3]
 v.sort(key=lambda m:9000000 if m==t else 5000000+(m>>64).bit_count()*1000 if m>>64 else HI[s*1024+(m&1023)],reverse=True)
 a0=a;B2=-T-1;bm=v[0]
 for i,m in enumerate(v):
  u=Y(m,B,W,K,S,M,H,s,q)
  if i==0:sc=-X(*u,s^1,pl+1,d-1,-b,-a)
  else:
   sc=-X(*u,s^1,pl+1,d-1,-a-1,-a)
   if a<sc<b:sc=-X(*u,s^1,pl+1,d-1,-b,-a)
  if AB[0]:return 0
  if sc>B2:B2=sc;bm=m
  if sc>a:a=sc
  if a>=b:
   if not(m>>64):HI[s*1024+(m&1023)]+=d*d+1
   break
 TT[y]=(B2,d,3 if B2<=a0 else 2 if B2>=b else 1,bm)
 return B2
def R(B,W,K,S,M,H,s,q):
 v=G(B,W,K,s)
 if len(v)==1:return v[0]
 ND[0]=0;LM[0]=V;AB[0]=False;sc=[0]*len(v);bm=v[0]
 for d in range(1,65):
  a=-T-1
  for i,m in enumerate(v):
   u=Y(m,B,W,K,S,M,H,s,q)
   sc[i]=-X(*u,s^1,1,d-1,-T-1,-a)
   if AB[0]:break
   if sc[i]>a:a=sc[i]
  if AB[0]:break
  o=sorted(zip(sc,v),reverse=True);sc=[s for s,_ in o];v=[m for _,m in o];bm=v[0]
 return bm
def p(a,b):
 q=Q(U+a,json.dumps(b).encode())
 try:
  with urlopen(q) as r:return json.load(r)
 except Exception:return{"error":1}
def n(q):return chr(97+q%4*2+q//4%2)+str(q//4+1)
def c(g):
 w=g["position"].split();s=w[0];d=w[1]!="b";u=int(w[2]);B=W=K=S=M=H=0
 for i,h in enumerate(s):
  k="bBwW".find(h)
  if k<0:continue
  y=1<<i;v=C if k&1 else N;j=i if k<2 else 31-i;e=1-2*(k>1)
  if k&1:K|=y
  if k<2:B|=y
  else:W|=y
  S+=e*(v+(O[j] if k&1 else P[j]));M+=e*v;H^=Z[k][i]
 if d:H^=D
 m=R(B,W,K,S,M,H,d,u)
 o="".join(n((m>>(5*i))&31) for i in range((m>>60)&15))
 L=g["legal_moves"]
 return o if o in L else L[0]
while 1:
 g=p("/game",{})
 if "error" in g:break
 if g.get("status")=="done":break
 while g.get("status")=="your_move":
  g=p("/move",{"game":g["game"],"move":c(g)})
