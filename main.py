import json,os,sys,urllib.request,urllib.error
F="abcdefgh"
def rc(i):return i//4,(i%4)*2+(i//4&1)
def nm(i):
 r,f=rc(i);return F[f]+str(r+1)
SQ={nm(i):i for i in range(32)}
BUD=8000
N=[0]
class A(Exception):pass
def ev(b,s):
 t=0
 for i,p in enumerate(b):
  r=i//4
  if p=="b":t+=100+5*r+(4 if r==0 else 0)
  elif p=="B":t+=130+6-abs(r-3)-abs((i%4)*2+(r&1)-3)
  elif p=="w":t-=100+5*(7-r)+(4 if r==7 else 0)
  elif p=="W":t-=130+6-abs(r-3)-abs((i%4)*2+(r&1)-3)
 return t if s=="b" else -t
def jumps(b,i,p,path,E):
 r,f=rc(i);K=p.isupper();out=[]
 ds=(1,-1) if K else ((1,) if p=="b" else (-1,))
 for dr in ds:
  for df in (-1,1):
   r2,f2=r+dr,f+df;r3,f3=r+2*dr,f+2*df
   if 0<=r3<8 and 0<=f3<8:
    m=r2*4+f2//2;l=r3*4+f3//2
    if b[m] in E and b[l]==".":
     c=b[:];c[l]=p;c[i]=".";c[m]=".";q=path+(l,)
     if (p=="b" and r3==7) or (p=="w" and r3==0):
      c[l]=p.upper();out.append((q,c))
     else:
      x=jumps(c,l,p,q,E);out.extend(x if x else [(q,c)])
 return out
def gen(b,s):
 E="wW" if s=="b" else "bB";P="bB" if s=="b" else "wW";caps=[]
 for i,p in enumerate(b):
  if p in P:caps+=jumps(b,i,p,(i,),E)
 if caps:return caps
 out=[]
 for i,p in enumerate(b):
  if p not in P:continue
  r,f=rc(i);ds=(1,-1) if p.isupper() else ((1,) if s=="b" else (-1,))
  for dr in ds:
   for df in (-1,1):
    r2,f2=r+dr,f+df
    if 0<=r2<8 and 0<=f2<8:
     j=r2*4+f2//2
     if b[j]==".":
      c=b[:];c[j]=p;c[i]="."
      if (p=="b" and r2==7) or (p=="w" and r2==0):c[j]=p.upper()
      out.append(((i,j),c))
 return out
def srch(b,s,d,a,be,pl):
 N[0]+=1
 if N[0]>BUD:raise A
 ms=gen(b,s)
 if not ms:return -10000+pl
 if d<=0:
  q=ms[0][0]
  if abs(q[1]//4-q[0]//4)!=2 or d<=-6:return ev(b,s)
 ms.sort(key=lambda m:-sum(1 for x,y in zip(m[0],m[0][1:]) if abs(x//4-y//4)==2))
 o="w" if s=="b" else "b";best=-10**9
 for _,c in ms:
  v=-srch(c,o,d-1,-be,-a,pl+1)
  if v>best:best=v
  if best>a:a=best
  if a>=be:break
 return best
def pick(b,s,cs):
 o="w" if s=="b" else "b";bm=cs[0][0];N[0]=0
 for d in (2,4,6,8):
  try:
   cur=None;cv=-10**9
   for mv,c in cs:
    v=-srch(c,o,d-1,-10**9,10**9,1)
    if v>cv:cv=v;cur=mv
  except A:break
  bm=cur
 return bm
def apply(b,mv):
 sq=[SQ[mv[i:i+2]] for i in range(0,len(mv),2)];c=b[:];p=c[sq[0]];c[sq[0]]="."
 for x,y in zip(sq,sq[1:]):
  if abs(x//4-y//4)==2:
   r1,f1=rc(x);r2,f2=rc(y);c[((r1+r2)//2)*4+((f1+f2)//2)//2]="."
 c[sq[-1]]=p
 if (p=="b" and sq[-1]//4==7) or (p=="w" and sq[-1]//4==0):c[sq[-1]]=p.upper()
 return c
def post(u,path,body):
 q=urllib.request.Request(u+path,data=json.dumps(body).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(q) as r:return json.load(r)
 except urllib.error.HTTPError as e:sys.exit(f"{path}: HTTP {e.code} {e.read().decode(errors='replace')}")
def play(u):
 while True:
  g=post(u,"/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   p=g["position"].split();b=list(p[0]);s=p[1]
   cs=[(m,apply(b,m)) for m in g["legal_moves"]]
   g=post(u,"/move",{"game":g["game"],"move":pick(b,s,cs)})
  print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
 print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
def selfplay():
 b=list("bbbbbbbbbbbb........wwwwwwwwwwww");s="b";hs=[]
 for pl in range(120):
  ms=gen(b,s)
  if not ms:
   print("result:",("white" if s=="b" else "black"),"wins in",pl,"plies");break
  mv=pick(b,s,[("".join(nm(i) for i in p),c) for p,c in ms])
  hs.append(mv);b=apply(b,mv);s="w" if s=="b" else "b"
 else:print("result: draw by 120-ply cap")
 print("moves:"," ".join(hs));print("plies:",len(hs))
if __name__=="__main__":
 u=os.environ.get("MAKEFUN_ENV_URL")
 if u:play(u)
 else:selfplay()
