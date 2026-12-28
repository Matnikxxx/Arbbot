import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from v46 import *
A=pd.read_pickle(S+'o11_0.pkl'); q=A[A.win>=80]; print('80%+ before 2022:',len(q),'later win',round(q.win2.mean(),1),'avg',round(q.avg2.mean(),3),'best later',q.win2.max())
p='NSXUSD'; b,Q,mins,live,nx0,end=pre(p); O,H,L=(Q[x].to_numpy(float) for x in('open','high','low')); B,F,A_=base(b); A_=np.nan_to_num(A_); s=B['5low+ibs']; one=pd.read_pickle(S+'cand2.pkl'); one=one[one.p==p]; mi=lambda x:x.to_numpy().astype('datetime64[m]').astype(int)
r,e,fi=outp(O,H,L,live,mins,nx0,end,b.c.to_numpy(float),A_,3.,5,.5,.3,2,2e-4,.06,s); nx=-1; k=[]
for i in np.flatnonzero(s&np.isfinite(r)).tolist():
    if fi[i]>nx: k.append(i); nx=e[i]
k=np.array(k); ov=np.array([((mi(one.buy)<mins[e[i]])&(mi(one.sell)>mins[fi[i]])).any() for i in k]); t=mins[e[k]]; R=r[k]
for l,m in (('old',t<C),('new',t>=C)): print(l,m.sum(),'win',round(100*(R[m]>0).mean(),1),'avg',round(R[m].mean(),3),'loss',round(-R[m&(R<=0)].mean()/R[m&(R>0)].mean(),2),'overlap with strategy 1',round(ov[m].mean(),2))
