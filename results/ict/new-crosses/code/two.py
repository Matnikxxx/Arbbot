import sys,time,itertools; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from hw import *; from numba import njit
IDX=('NSXUSD','SPXUSD'); PM=IDX+('XAUUSD','EURUSD','GBPUSD','USDJPY','AUDUSD','USDCAD','AUDCAD','EURGBP','AUDNZD','NZDCAD')
EN={'now':-1.,'lim.25':.25,'lim.5':.5,'open':-2.}; EX=[(1,.5,2),(1,.5,5),(1,.75,2),(1,.75,5),(1,1,2),(1,1,5),(1.5,.75,2),(1.5,.75,5),(1.5,1,2),(1.5,1,5),(2,1,2),(2,1,5),(2,1.25,5),(1.5,9,-5),(2,9,-5),(2.5,9,-5)]   # negative days: leave on the first close above the last close
@njit
def outs(o,h,l,live,mins,now,nxt,end,c,A,sm,tm,T,ent,cost,fin,sg):
    n=len(c); r=np.full(n,np.nan); e=np.zeros(n,np.int64); fi=np.zeros(n,np.int64); N=abs(T)
    for i in range(210,n-N-2):
        if not sg[i] or not A[i]>0: continue
        a=now[i] if ent>-1.5 else nxt[i]; stop=False
        if ent>0:
            lim=c[i]-ent*A[i]; b=a; z=end[i+1]
            while b<z and not (live[b] and l[b]<lim): b+=1          # must trade through the limit
            if b>=z: continue
            en=min(lim,o[b]); a=b
        else: en=o[a]
        sl=en-sm*A[i]; tp=en+tm*A[i]; k=i+1; j=a; px=0.; first=ent>0
        while True:
            if live[j]:
                if l[j]<=sl: px=sl if (first or j==a) else min(sl,o[j]); break
                if h[j]>tp and not first: px=tp if j==a else max(tp,o[j]); break
            first=False
            if j>=end[k]:                                          # first minute after session k closes
                if k-i>=N or (T<0 and c[k]>c[k-1]): px=o[j]; break
                k+=1
            j+=1
        r[i]=((px-en)-abs(en)*(cost+fin*(mins[j]-mins[a])/525600.))/(sm*A[i]); e[i]=j; fi[i]=a
    return r,e,fi
def frame(p):
    b=days(p); q=pd.read_pickle(S+p+'.pkl'); ny=q.index.tz_convert('America/New_York').tz_localize(None); mins=ny.as_unit('ns').asi8//(60*10**9); wd=np.asarray(ny.hour*60+ny.minute); live=~((wd>=1000)&(wd<1200)); d=b.index.as_unit('ns').asi8//(60*10**9)
    if p in IDX: end=np.searchsorted(mins,d+965); nxt=np.searchsorted(mins,np.r_[d[1:],d[-1]+1440]+570); now=end.copy()
    else: nxt=np.searchsorted(mins,np.r_[d[1:],d[-1]+1440]-240); now=nxt.copy(); end=np.searchsorted(mins,d+999)
    return b,q,mins,live,now,nxt,end
def base(z):
    c=z.c; s,f,rsi,atr=sigs(z); r=c.diff(); R=(z.h-z.l); ibs=(c-z.l)/R; m,sd=c.rolling(20).mean(),c.rolling(20).std(); d2=(r<0)&(r.shift()<0)
    B={'rsi<5':rsi<5,'rsi<10':rsi<10,'rsi<20':rsi<20,'ibs<.1':ibs<.1,'ibs<.2':ibs<.2,'ibs<.3':ibs<.3,'2down':d2,'3down':s['3 down'],'5low':s['5d low'],'10low':s['10d low'],'20low':c<=c.rolling(20).min(),'band1.5':c<m-1.5*sd,'band2':c<m-2*sd,'drop.75':r<-.75*atr,'drop1':r<-atr}
    v=sum(B[k].astype(int) for k in ('rsi<10','ibs<.2','3down','10low','band1.5','drop.75')); B|={f'vote{k}':v>=k for k in (2,3,4)}; B|={f'{k}+ibs':B[k]&(ibs<.2) for k in ('2down','5low','band1.5','drop.75')}
    F={'any':c==c,'t200':c>c.rolling(200).mean(),'t100':c>c.rolling(100).mean(),'t50':c>c.rolling(50).mean()}; return {k:x.fillna(False).to_numpy(bool) for k,x in B.items()},{k:x.to_numpy(bool) for k,x in F.items()},atr.to_numpy()
def one(p,roll=0):
    b,q,mins,live,now,nxt,end=frame(p); O,H,L=(q[k].to_numpy(float) for k in('open','high','low')); cost,fin=MK.get(p,(2e-4,.02)); T=[]
    for side in (1,-1):
        z=b if side>0 else b.assign(o=-b.o,h=-b.l,l=-b.h,c=-b.c); B,F,A=base(z); o,h,l=(O,H,L) if side>0 else (-O.copy(),-L,-H); c=z.c.to_numpy(float); need=np.logical_or.reduce(list(B.values()))
        if roll: need=np.ones(len(c),bool)
        for en,ev in EN.items():
            if en=='open' and p not in IDX: continue
            for x,(sm,tm,TT) in enumerate(EX):
                r,e,fi=outs(o,h,l,live,mins,now,nxt,end,c,A,float(sm),float(tm),TT,ev,cost,fin,need)
                for sn,sv in B.items():
                    if roll: sv=np.roll(sv,roll)
                    for fn,fv in F.items():
                        nx=-1; keep=[]
                        for i in np.flatnonzero(sv&fv&np.isfinite(r)).tolist():
                            if fi[i]>nx: keep.append(i); nx=e[i]
                        if keep: k=np.array(keep); T.append((p,side,sn,fn,en,x,mins[fi[k]],mins[e[k]],r[k].astype('f4')))
    return T
if __name__=="__main__":
    t0=time.time(); roll=int(sys.argv[1]) if len(sys.argv)>1 else 0
    with ProcessPoolExecutor(4) as ex: R=[x for r in ex.map(one,PM,[roll]*len(PM)) for x in r]
    pd.to_pickle(R,S+f'two{roll}.pkl'); print(len(R),round(time.time()-t0))
