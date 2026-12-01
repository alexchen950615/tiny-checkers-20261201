import os,json as j,urllib.request as u
U=os.environ['MAKEFUN_ENV_URL']
F='abcdefgh';M={'b':1,'B':2,'w':-1,'W':-2,'.':0}
J={};A={};B={};K={};S={};R=[];C=[]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2;R.append(r);C.append(min(f,7-f));a=[];b=[];k=[];s=[-1]*4;m={}
 for d,(x,y) in enumerate(((-1,1),(1,1),(-1,-1),(1,-1))):
  n,o=f+x,r+y
  if 0<=n<8 and 0<=o<8:
   q=o*4+(n-o%2)//2;s[d]=q;p,t=f+2*x,r+2*y
   if 0<=p<8 and 0<=t<8:
    l=t*4+(p-t%2)//2;m[l]=q;k.append((l,q))
    (a if y>0 else b).append((l,q))
 J[i]=m;A[i]=tuple(a);B[i]=tuple(b);K[i]=tuple(k);S[i]=s
T={};L=[[]]*64;H={};N=[0];D=[0];X=Exception
def z(b,s,i,p,t,o):
 v=0
 for l,m in (K[i] if abs(p)==2 else A[i] if s>0 else B[i]):
  if b[m]*s<0 and not b[l]:
   v=1;q=t+[l];r=l//4
   if abs(p)==1 and (r==7 if s>0 else r==0):o.append(tuple(q));continue
   w=b[m];b[m]=0;b[i]=0;b[l]=p;z(b,s,l,p,q,o);b[m]=w;b[i]=p;b[l]=0
 if not v and len(t)>1:o.append(tuple(t))
def g(b,s):
 o=[]
 for i,p in enumerate(b):
  if p*s>0:z(b,s,i,p,[i],o)
 if o:return o
 for i,p in enumerate(b):
  if p*s>0:
   d=S[i] if abs(p)==2 else S[i][:2] if s>0 else S[i][2:]
   for n in d:
    if n>=0 and not b[n]:o.append((i,n))
 return o
def e(b,s):
 m=0;n=0
 for i,p in enumerate(b):
  if p:
   n+=1;r=R[i];t=C[i]
   if p==1:v=100+r*6+t*3+(4 if r==0 else 0)
   elif p==-1:v=100+(7-r)*6+t*3+(4 if r==7 else 0)
   else:v=175+(3-abs(r-3 if p==2 else 4-r))*2+t*2
   m+=v if p>0 else -v
 return (m+int(m*(24-n)/40))*s
def f(b,m,s):
 i=m[0];p=b[i];b[i]=0;v=[(i,p)]
 for x,y in zip(m,m[1:]):
  if abs(y//4-x//4)==2:
   d=J[x][y];v.append((d,b[d]));b[d]=0
 l=m[-1]
 if abs(p)==1 and (l//4==7 if s>0 else l//4==0):p*=2
 v.append((l,0));b[l]=p;return v
def v(b,w):
 for i,k in w:b[i]=k
def o(mv,b,s,tt,pl):
 if len(mv)<2:return mv
 kl=L[pl]
 def sc(m):
  if m==tt:return 1000000
  w=0
  if abs(m[1]//4-m[0]//4)==2:w+=abs(b[J[m[0]][m[1]]])*100
  l=m[-1]
  if abs(b[m[0]])==1 and (l//4==7 if s>0 else l//4==0):w+=500
  if m in kl:w+=400
  return w+H.get((m[0],m[-1]),0)
 return sorted(mv,key=sc,reverse=True)
def q(b,s,a,t,pl):
 N[0]+=1
 if N[0]>D[0]:raise X
 st=e(b,s)
 if st>=t:return t
 if st>a:a=st
 if pl>24:return a
 mv=g(b,s)
 if not mv:return -100000+pl
 cp=[m for m in mv if abs(m[1]//4-m[0]//4)==2]
 if not cp:return a
 for mo in o(cp,b,s,None,pl):
  un=f(b,mo,s)
  try:sc=-q(b,-s,-t,-a,pl+1)
  except X:v(b,un);raise
  v(b,un)
  if sc>a:
   a=sc
   if a>=t:break
 return a
def x(b,s,d,a,t,pl):
 N[0]+=1
 if N[0]>D[0]:raise X
 if d<=0:return q(b,s,a,t,pl)
 k=(tuple(b),s);y=T.get(k)
 if y and y[0]>=d and (y[2]==0 or y[2]==1 and y[1]>=t or y[2]==2 and y[1]<=a):return y[1]
 mm=y[3] if y else None
 mv=g(b,s)
 if not mv:return -100000+pl
 be=-1000000;bm=None;fl=2
 for mo in o(mv,b,s,mm,pl):
  un=f(b,mo,s)
  try:sc=-x(b,-s,d-1,-t,-a,pl+1)
  except X:v(b,un);raise
  v(b,un)
  if sc>be:be=sc;bm=mo
  if sc>a:a=sc;fl=0
  if a>=t:
   fl=1
   if len(mo)==2:
    if mo not in L[pl]:L[pl]=[mo]+L[pl][:1]
    H[(mo[0],mo[-1])]=H.get((mo[0],mo[-1]),0)+d*d
   break
 T[k]=(d,be,fl,bm);return be
def h(b,s,pl):
 mv=g(b,s)
 if len(mv)==1:return mv[0]
 np=32-b.count(0);D[0]=(9000 if np>14 else 18000 if np>9 else 36000)//(3 if pl>150 else 2 if pl>100 else 1)
 om=mv;bm=mv[0]
 for d in range(1,13):
  try:
   N[0]=0;sc=[];a=-1000000
   for mo in om:
    un=f(b,mo,s)
    try:cc=-x(b,-s,d-1,-1000000,-a,1)
    except X:v(b,un);raise
    v(b,un);sc.append((cc,mo))
    if cc>a:a=cc
   sc.sort(key=lambda t:t[0],reverse=True);om=[m for _,m in sc];bm=om[0]
  except X:break
 return bm
def p(q,bo):
 r=u.Request(U+q,data=j.dumps(bo).encode(),headers={'content-type':'application/json'})
 try:
  with u.urlopen(r) as z:return j.load(z)
 except Exception:return {'status':'err'}
while 1:
 G=p('/game',{})
 if G.get('status')=='done':break
 while G.get('status')=='your_move':
  W=G['position'].split();Y=[M[c] for c in W[0]];Q=1 if W[1]=='b' else -1;E=G['legal_moves']
  if len(E)==1:O=E[0]
  else:
   try:O=''.join(F[(i%4)*2+(i//4)%2]+str(i//4+1) for i in h(Y,Q,G['plies']))
   except Exception:O=E[0]
   if O not in E:O=E[0]
  G=p('/move',{'game':G['game'],'move':O})
