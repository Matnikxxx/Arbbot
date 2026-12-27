import sys,time; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); import two; from two import *; from fresh import raw
PM3=('XAUUSD','EURUSD','GBPUSD','USDJPY','AUDUSD','USDCAD','USDCHF','AUDCAD','EURGBP','AUDNZD','NZDCAD','EURCHF','GBPCHF','EURJPY')
EN3={'open':-1.,'lim.25':.25,'lim.5':.5,'lim.75':.75,'lim1':1.}
EX3=[(s,t,d) for s,t in ((1,.35),(1,.5),(1.5,.5),(1.5,.75),(2,.5),(2,.75),(3,1)) for d in (3,8)]+[(s,9,d) for s in (1.5,2,3) for d in (-5,-10,-105,-110)]      # -5: first better close; -105: first close in profit
@njit
def outs3(o,h,l,live,mins,nxt,end,c,A,sm,tm,T,ent,cost,fin,sg):
    n=len(c); r=np.full(n,np.nan); e=np.zeros(n,np.int64); fi=np.zeros(n,np.int64); pr=T<-100; N=abs(T)-(100 if pr else 0)
    for i in range(210,n-N-2):
        if not sg[i] or not A[i]>0: continue
        a=nxt[i]
        if ent>0:
            lim=c[i]-ent*A[i]; b=a; z=end[i+1]
            while b<z and not (live[b] and l[b]<lim): b+=1
            if b>=z: continue
            en=min(lim,o[b]); a=b
        else: en=o[a]
        sl=en-sm*A[i]; tp=en+tm*A[i]; k=i+1; j=a; px=0.; first=ent>0
        while True:
            if live[j]:
                if l[j]<=sl: px=sl if (first or j==a) else min(sl,o[j]); break
                if h[j]>tp and not first: px=tp if j==a else max(tp,o[j]); break
            first=False
            if j>=end[k]:
                if k-i>=N or (T<0 and not pr and c[k]>c[k-1]) or (pr and c[k]>en+2*cost*abs(en)): px=o[j]; break
                k+=1
            j+=1
        r[i]=((px-en)-abs(en)*(cost+fin*(mins[j]-mins[a])/525600.))/(sm*A[i]); e[i]=j; fi[i]=a
    return r,e,fi
CC=None
def closes():
    f=Path(S+'closes3.pkl')
    if not f.exists():
        for p in PM3: raw(p,two_pr.get(p)) if not Path(S+p+'.pkl').exists() else None
        pd.concat({p:days(p).c for p in PM3},axis=1).to_pickle(f)
    return pd.read_pickle(f)
from pathlib import Path; two_pr={}
def resid(p,X):                                                       # 3-day move left over after the other markets explain what they can; betas from the past only
    r=np.log(X).ffill(limit=2).diff().fillna(0); oth=[q for q in ('XAUUSD','EURUSD','GBPUSD','USDJPY','AUDUSD','USDCAD','USDCHF') if q!=p]; y=r[p].to_numpy(); Z=r[oth].to_numpy(); out=np.full(len(y),np.nan)
    for i in range(130,len(y)): 
        A_=Z[i-123:i-3]; b=np.linalg.lstsq(A_,y[i-123:i-3],rcond=None)[0]; e=y[i-123:i-3]-A_@b; out[i]=(y[i-2:i+1]-Z[i-2:i+1]@b).sum()/(e.std()*3**.5)
    return pd.Series(out,r.index)
def one3(p,roll=0):
    b,q,mins,live,now,nxt,end=frame(p); O,H,L=(q[k].to_numpy(float) for k in('open','high','low')); cost,fin=MK.get(p,(2e-4,.02)); T=[]; rs=resid(p,closes()).reindex(b.index)
    for side in (1,-1):
        z=b if side>0 else b.assign(o=-b.o,h=-b.l,l=-b.h,c=-b.c); B,F,A=base(z); z_=rs*side; B={k:B[k] for k in ('rsi<5','rsi<10','ibs<.1','ibs<.2','2down','3down','10low','20low','band1.5','band2','drop.75','drop1','vote2','vote3','vote4')}; B|={'alone1':(z_<-1).to_numpy(),'alone1.5':(z_<-1.5).to_numpy()}
        d=z.c.diff()<0; B['4down']=(d&d.shift(fill_value=False)&d.shift(2,fill_value=False)&d.shift(3,fill_value=False)).to_numpy(); F={k:F[k] for k in ('any','t200','t50')}|{'against200':~F['t200'],'alone':(z_<-.75).to_numpy(),'together':(z_>-.25).to_numpy()}
        o,h,l=(O,H,L) if side>0 else (-O.copy(),-L,-H); c=z.c.to_numpy(float); need=np.ones(len(c),bool) if roll else np.logical_or.reduce(list(B.values()))
        for en,ev in EN3.items():
            for x,(sm,tm,TT) in enumerate(EX3):
                r,e,fi=outs3(o,h,l,live,mins,nxt,end,c,A,float(sm),float(tm),TT,ev,cost,fin,need); g=np.isfinite(r)
                for sn,sv in B.items():
                    for fn,fv in F.items():
                        s=sv&fv; s=np.roll(s,roll) if roll else s; nx=-1; keep=[]
                        for i in np.flatnonzero(s&g).tolist():
                            if fi[i]>nx: keep.append(i); nx=e[i]
                        if keep: k=np.array(keep); T.append((p,side,sn,fn,en,x,mins[fi[k]],mins[e[k]],r[k].astype('f4')))
    return T
if __name__=="__main__":
    t0=time.time(); closes(); roll=int(sys.argv[1]) if len(sys.argv)>1 else 0
    with ProcessPoolExecutor(4) as ex: R=[x for r in ex.map(one3,PM3,[roll]*len(PM3)) for x in r]
    pd.to_pickle(R,S+f'three{roll}.pkl'); print(len(R),round(time.time()-t0))
