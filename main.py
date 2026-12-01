import os,json,urllib.request as u
U=os.getenv('MAKEFUN_ENV_URL')
B=int.bit_count;F=int.bit_length
def P(p,o):
 r=u.Request(U+p,json.dumps(o).encode())
 with u.urlopen(r)as f:return json.load(f)
S=[];J=[];M=[];K=[]
for i in range(32):
 r=i//4;f=i%4*2+r%2;s=[];j=[]
 for b in(1,-1):
  for a in(-1,1):
   x=f+a;y=r+b
   if 0<=x<8 and 0<=y<8:
    t=y*4+(x-y%2)//2;s.append((t,b));x+=a;y+=b
    if 0<=x<8 and 0<=y<8:j.append((t,y*4+(x-y%2)//2,b))
 S.append(s);J.append(j)
 M.append(4*r+2*(1<f<6 and 1<r<6)-2*(f%7==0)+6*(r==0))
 K.append(int(3-3*max(abs(f-3.5),abs(r-3.5))))
def V(s,k,q):return 150+K[q] if k else 100+M[q*(1-2*s)+31*s]
def A(st,s,a,b,cp,cr):
 ev=st[4];m1,m2=st[2*s],st[2*s+1];n1,n2=st[2-2*s],st[3-2*s]
 k=(m2>>a)&1;ev+=(V(s,k or cr,b)-V(s,k,a))*(1-2*s)
 if k:m2=m2&~(1<<a)|1<<b
 else:
  m1&=~(1<<a)
  if cr:m2|=1<<b
  else:m1|=1<<b
 while cp:
  d=cp&-cp;q=F(d)-1;cp^=d;ev+=V(1-s,(n2>>q)&1,q)*(1-2*s);n1&=~d;n2&=~d
 if s==0:return m1,m2,n1,n2,ev
 return n1,n2,m1,m2,ev
def C(st,s,q,k,ph,cp,o):
 fo=st[2-2*s]|st[3-2*s];oc=st[0]|st[1]|st[2]|st[3];fw=1-2*s;f=0
 for v,t,d in J[q]:
  if(d==fw or k)and(fo>>v&1)and not oc>>t&1:
   f=1
   if not k and t//4==7-7*s:o.append((tuple(ph+[t]),cp|1<<v,1))
   else:C(A(st,s,q,t,1<<v,0),s,t,k,ph+[t],cp|1<<v,o)
 if not f and len(ph)>1:o.append((tuple(ph),cp,0))
def G(st,s):
 mm=st[2*s];kk=st[2*s+1];oc=st[0]|st[1]|st[2]|st[3];fw=1-2*s;ps=[];p=mm|kk;o=[]
 while p:
  b=p&-p;q=F(b)-1;p^=b;ps.append((q,(kk>>q)&1))
 for q,k in ps:C(st,s,q,k,[q],0,o)
 if o:return o
 for q,k in ps:
  for t,d in S[q]:
   if(d==fw or k)and not oc>>t&1:o.append(((q,t),0,not k and t//4==7-7*s))
 return o
IA=100000;T={};H=[[0]*32 for _ in range(32)];L=[[0,0]for _ in range(512)];N=0;ND=17000;D=1;BM=None
def Z(v,y):return v+y if v>IA-500 else v-y if v<-IA+500 else v
def O(ms,st,s,y,tm=None):
 fk=st[3-2*s]
 def k(m):
  v=H[m[0][0]][m[0][-1]]
  if m[1]:
   c=m[1];x=0
   while c:
    d=c&-c;q=F(d)-1;c^=d;x+=150 if(fk>>q)&1 else 100
   v+=x
  if m==tm:v+=1000000
  if m in L[y]:v+=500
  return -v
 ms.sort(key=k)
def R(st,s,d,a,b,y):
 global N,BM
 N+=1
 if N>ND and D>1:raise StopIteration
 if d<=0:
  m=100*(B(st[0])-B(st[2]))+150*(B(st[1])-B(st[3]));p=B(st[0])+B(st[1])+B(st[2])+B(st[3]);e=(st[4]+m*(24-p)//32)*(1-2*s)
  if e>=b:return b
  if e>a:a=e
  ms=G(st,s)
  if not ms:return -IA+y
  if not ms[0][1]:return a
  O(ms,st,s,y)
  for m in ms:
   v=-R(A(st,s,m[0][0],m[0][-1],m[1],m[2]),1-s,d-1,-b,-a,y+1)
   if v>=b:return b
   if v>a:a=v
  return a
 key=st+(s,);e=T.get(key)
 if e and e[0]>=d:
  v=Z(e[1],-y)
  if y==0 and e[3]:BM=e[3]
  if e[2]==0:return v
  if e[2]==1 and v>=b:return v
  if e[2]==2 and v<=a:return v
 ms=G(st,s)
 if not ms:return -IA+y
 O(ms,st,s,y,e[3] if e else None)
 ao=a;bs=-IA;bm=None
 for i,m in enumerate(ms):
  n=A(st,s,m[0][0],m[0][-1],m[1],m[2])
  if i==0:v=-R(n,1-s,d-1,-b,-a,y+1)
  else:
   v=-R(n,1-s,d-1,-a-1,-a,y+1)
   if a<v<b:v=-R(n,1-s,d-1,-b,-a,y+1)
  if v>bs:
   bs=v;bm=m
   if y==0:BM=m
  if v>a:a=v
  if a>=b:
   if not m[1]:L[y][1]=L[y][0];L[y][0]=m;H[m[0][0]][m[0][-1]]+=d*d
   break
 T[key]=(d,Z(bs,y),1 if a>=b else(0 if bs>ao else 2),bm)
 return bs
def CH(st,s):
 global N,D,BM
 ms=G(st,s)
 if len(ms)==1:return ms[0]
 bm=ms[0];N=0;BM=None
 for d in range(1,64):
  D=d;o=bm
  try:
   R(st,s,d,-IA,IA,0);bm=BM or bm
  except StopIteration:bm=o;break
  if N>ND:break
 return bm
def PS(p):
 t=p.split()[0];bm=bk=wm=wk=ev=0
 for i,c in enumerate(t):
  if c=='b':bm|=1<<i;ev+=100+M[i]
  elif c=='B':bk|=1<<i;ev+=150+K[i]
  elif c=='w':wm|=1<<i;ev-=100+M[31-i]
  elif c=='W':wk|=1<<i;ev-=150+K[i]
 return bm,bk,wm,wk,ev
def main():
 if not U:return
 while 1:
  g=P('/game',{})
  if g.get('status')=='done':return
  while g.get('status')=='your_move':
   st=PS(g['position']);s=g['colour']!='black'
   mv=''.join(chr(97+q%4*2+q//4%2)+str(q//4+1)for q in CH(st,s)[0])
   if mv not in g['legal_moves']:mv=g['legal_moves'][0]
   try:g=P('/move',{'game':g['game'],'move':mv})
   except:
    try:g=P('/resign',{'game':g['game']})
    except:return
main()
