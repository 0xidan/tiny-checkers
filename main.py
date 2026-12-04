import json,os,sys
import urllib.request as U
ENV=os.environ.get("MAKEFUN_ENV_URL")or(""if __name__!="__main__"else sys.exit())
FR=lambda i:((i%4)*2+(i//4)%2,i//4)
IDX=lambda f,r:r*4+f//2
NEI=[];JMP=[]
for i in range(32):
 f,r=FR(i);ns=[];js=[]
 for df,dr in((-1,-1),(1,-1),(-1,1),(1,1)):
  f1,r1,f2,r2=f+df,r+dr,f+2*df,r+2*dr
  ns.append(IDX(f1,r1)if 0<=f1<8 and 0<=r1<8 else -1)
  js.append((IDX(f1,r1),IDX(f2,r2))if 0<=f2<8 and 0<=r2<8 else None)
 NEI.append(ns);JMP.append(js)
PM=[0,100,300,-100,-300]
MAN=[4,4,4,4,2,6,6,2,6,10,10,6,8,12,12,8,10,14,14,10,12,16,16,12,14,18,18,14,0,24,24,0]
KNG=[0,2,2,0,2,6,6,2,2,6,8,2,2,8,8,2,2,8,8,2,2,6,8,2,2,6,6,2,0,2,2,0]
def ev(B):
 s=0
 for i,p in enumerate(B):
  if p:s+=PM[p]+(MAN[i]if p==1 else KNG[i]if p==2 else-MAN[31-i]if p==3 else-KNG[31-i])
 return s
def jumps(B,i,p,path,caps,out):
 fwd=(2,3)if p==1 else(0,1)if p==3 else(0,1,2,3);grew=False
 for d in fwd:
  j=JMP[i][d]
  if not j:continue
  mid,land=j;q=B[mid]
  if q and(q<3)!=(p<3)and not B[land]:
   B[i]=0;B[mid]=0;B[land]=p
   if(p==1 and land>=28)or(p==3 and land<4):out.append((path+[land],caps+[mid]))
   else:jumps(B,land,p,path+[land],caps+[mid],out)
   grew=True;B[i]=p;B[mid]=q;B[land]=0
 if not grew and caps:out.append((path,caps))
def gen(B,side):
 mine=(1,2)if side else(3,4);caps=[]
 for i,p in enumerate(B):
  if p in mine:jumps(B,i,p,[i],[],caps)
 if caps:return caps
 out=[]
 for i,p in enumerate(B):
  if p in mine:
   for d in((2,3)if p==1 else(0,1)if p==3 else(0,1,2,3)):
    t=NEI[i][d]
    if t>=0 and not B[t]:out.append(([i,t],[]))
 return out
def apply(B,mv):
 path,caps=mv;B=B[:];p=B[path[0]];B[path[0]]=0
 for c in caps:B[c]=0
 last=path[-1]
 if p==1 and last>=28:p=2
 elif p==3 and last<4:p=4
 B[last]=p;return B
MATE=100000;nodes=0;BUDGET=1800;TT={}
def search(B,side,d,a,b,ply,nc):
 global nodes
 if nc>=40:return 0
 ms=gen(B,side)
 if not ms:return -MATE+ply
 if d<=0 and not ms[0][1]:
  v=ev(B);return v if side else -v
 nodes+=1
 if nodes>BUDGET:raise TimeoutError
 if d<=0:
  ms.sort(key=lambda mv:-sum(abs(PM[B[c]])for c in mv[1]))
  best=-10**9
  for mv in ms:
   v=-search(apply(B,mv),not side,0,-b,-a,ply+1,0)
   if v>best:best=v
   if v>a:a=v
   if a>=b:break
  return best
 key=(bytes(B),side);ent=TT.get(key);tm=None
 if ent:
  ed,ef,evl,tm=ent
  if ed>=d:
   if ef==0:return evl
   if ef==1:a=max(a,evl)
   else:b=min(b,evl)
   if a>=b:return evl
 ms.sort(key=lambda mv:(mv==tm,sum(abs(PM[B[c]])for c in mv[1])),reverse=True)
 best=-10**9;bmv=None;a0=a
 for mv in ms:
  v=-search(apply(B,mv),not side,d-1,-b,-a,ply+1,0 if mv[1]else nc+1)
  if v>best:best,bmv=v,mv
  if v>a:a=v
  if a>=b:break
 TT[key]=(d,2 if best<=a0 else 1 if best>=b else 0,best,bmv)
 return best
def sqidx(n):return IDX("abcdefgh".index(n[0]),int(n[1])-1)
def choose(pos,legal):
 global nodes
 parts=pos.split();B=[0]*32
 for i,ch in enumerate(parts[0]):B[i]=".bBwW".index(ch)
 side=parts[1]=="b";nc=int(parts[2]);root=[]
 for s in legal:
  path=[sqidx(s[j:j+2])for j in range(0,len(s),2)];caps=[]
  for x,y in zip(path,path[1:]):
   fx,rx=FR(x);fy,ry=FR(y)
   if abs(fy-fx)==2:caps.append(IDX((fx+fy)//2,(rx+ry)//2))
  root.append((s,(path,caps)))
 if not root:return legal[0]
 if len(root)==1:return root[0][0]
 TT.clear();bs,bv=root[0][0],-10**9;d=1;nodes=0
 try:
  while d<=24:
   cs,cv=bs,-10**9
   for s,mv in root:
    v=-search(apply(B,mv),not side,d-1,-10**9,10**9,1,0 if mv[1]else nc+1)
    if v>cv:cv,cs=v,s
   bs,bv=cs,cv;d+=1
   if nodes>BUDGET*0.6:break
 except TimeoutError:pass
 return bs
def post(path,body):
 q=U.Request(ENV+path,data=json.dumps(body).encode(),headers={"content-type":"application/json"})
 try:
  with U.urlopen(q)as res:return json.load(res)
 except Exception as e:sys.exit(str(e))
if __name__=="__main__":
 while True:
  g=post("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   cl=g.get("clock_left_ms")or 360000
   BUDGET=max(500,min(2500,int(cl/1000*6)))
   g=post("/move",{"game":g["game"],"move":choose(g["position"],g["legal_moves"])})
 print(g.get('wins'),g.get('draws'),g.get('losses'))
