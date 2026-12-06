import json,os
from urllib.request import Request,urlopen
MAN=[4,4,4,4,2,6,6,2,6,10,10,6,8,12,12,8,10,14,14,10,12,16,16,12,14,18,18,14,0,24,24,0]
KNG=[0,2,2,0,2,6,6,2,2,6,8,2,2,8,8,2,2,8,8,2,2,6,8,2,2,6,6,2,0,2,2,0]
DR=[(-1,-1),(1,-1),(-1,1),(1,1)]
NB=[];JP=[]
for i in range(32):
 f=(i%4)*2+(i//4)%2;r=i//4;ns=[];js=[]
 for df,dr in DR:
  f1,r1=f+df,r+dr;ok=0<=f1<8 and 0<=r1<8
  m=r1*4+f1//2 if ok else -1;ns.append(m)
  f2,r2=f+2*df,r+2*dr
  js.append((m,r2*4+f2//2) if ok and 0<=f2<8 and 0<=r2<8 else None)
 NB.append(ns);JP.append(js)
VAL={1:100,2:300,3:100,4:300}
INF=10**9;BUDGET=1200;nodes=0;TT={}
def nm(i):
 return chr(97+(i%4)*2+(i//4)%2)+str(i//4+1)
def ds(p):
 return range(4) if p in(2,4) else(2,3)if p==1 else(0,1)
def jmp(B,sq,p,path,caps,out):
 fd=False;bl=p<3
 for d in ds(p):
  j=JP[sq][d]
  if j is None:continue
  mid,land=j;q=B[mid]
  if q and(q<3)!=bl and not B[land]:
   fd=True;B[mid]=0;path.append(land);caps.append(mid)
   if(p==1 and land>=28)or(p==3 and land<4):out.append((tuple(path),tuple(caps)))
   else:jmp(B,land,p,path,caps,out)
   path.pop();caps.pop();B[mid]=q
 if not fd and caps:out.append((tuple(path),tuple(caps)))
def gen(B,bl):
 caps=[]
 for sq in range(32):
  p=B[sq]
  if p and(p<3)==bl:B[sq]=0;jmp(B,sq,p,[sq],[],caps);B[sq]=p
 if caps:return caps,True
 out=[]
 for sq in range(32):
  p=B[sq]
  if p and(p<3)==bl:
   for d in ds(p):
    t=NB[sq][d]
    if t>=0 and not B[t]:out.append(((sq,t),()))
 return out,False
def apl(B,mv):
 path,caps=mv;C=B[:];p=C[path[0]];C[path[0]]=0
 for c in caps:C[c]=0
 if p==1 and path[-1]>=28:p=2
 elif p==3 and path[-1]<4:p=4
 C[path[-1]]=p;return C
def evl(B):
 s=0
 for i,p in enumerate(B):
  if p==1:s+=100+MAN[i]
  elif p==2:s+=300+KNG[i]
  elif p==3:s-=100+MAN[31-i]
  elif p==4:s-=300+KNG[31-i]
 return s
def srch(B,bl,dep,al,be,ply,nc):
 global nodes;nodes+=1
 if nodes>BUDGET:raise RuntimeError
 if nc>=40:return 0
 moves,isc=gen(B,bl)
 if not moves:return-100000+ply
 if dep<=0 and not isc:return evl(B)if bl else-evl(B)
 key=(bytes(B),bl);ent=TT.get(key);ttm=None if ent is None else ent[3]
 if ent and ent[0]>=dep and(ent[2]==0 or(ent[2]==1 and ent[1]>=be)or(ent[2]==2 and ent[1]<=al)):return ent[1]
 moves.sort(key=lambda mv:sum(VAL[B[c]]for c in mv[1]),reverse=True)
 if ttm in moves:moves.remove(ttm);moves.insert(0,ttm)
 a0=al;best=-INF;bm=moves[0];nd=dep-1 if dep>0 else 0
 for mv in moves:
  v=-srch(apl(B,mv),not bl,nd,-be,-al,ply+1,0 if mv[1]else nc+1)
  if v>best:best=v;bm=mv
  if v>al:al=v
  if al>=be:break
 TT[key]=(dep,best,1 if best>=be else 2 if best<=a0 else 0,bm)
 return best
def choose(pos,legal):
 global nodes,TT
 try:
  pt=pos.split();B=[".bBwW".index(c)for c in pt[0]];bl=pt[1]=="b";nc=int(pt[2])
 except Exception:return legal[0]
 moves,_=gen(B,bl)
 if not moves:return legal[0]
 moves.sort(key=lambda mv:sum(VAL[B[c]]for c in mv[1]),reverse=True)
 strs=["".join(nm(i)for i in mv[0])for mv in moves]
 if len(moves)==1:return strs[0]if strs[0]in legal else legal[0]
 TT={};nodes=0;best=strs[0]
 for dep in range(1,25):
  if dep>1 and nodes>0.6*BUDGET:break
  try:
   al=-INF;bm=best
   for k,mv in enumerate(moves):
    C=apl(B,mv);nnc=0 if mv[1]else nc+1
    if k==0:v=-srch(C,not bl,dep-1,-INF,INF,1,nnc)
    else:
     v=-srch(C,not bl,dep-1,-al-1,-al,1,nnc)
     if v>al:v=-srch(C,not bl,dep-1,-INF,-al,1,nnc)
    if v>al:al=v;bm=strs[k]
   best=bm
  except RuntimeError:break
 return best if best in legal else legal[0]
def post(u,pth,o):
 rq=Request(u+pth,data=json.dumps(o).encode(),headers={"Content-Type":"application/json"})
 with urlopen(rq)as r:return json.loads(r.read())
def main():
 global BUDGET
 u=os.environ.get("MAKEFUN_ENV_URL")
 if not u:return
 while True:
  d=post(u,"/game",{})
  if d.get("status")=="done":break
  while d.get("status")=="your_move":
   BUDGET=max(500,min(2500,int(d.get("clock_left_ms",360000)/1000*6)))
   try:mv=choose(d["position"],d["legal_moves"])
   except Exception:mv=d["legal_moves"][0]
   d=post(u,"/move",{"game":d["game"],"move":mv})
  if d.get("status")not in("over","your_move"):break
if __name__=="__main__":main()
