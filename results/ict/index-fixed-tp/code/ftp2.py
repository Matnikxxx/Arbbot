import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from ftp import *
@njit
def fixed(o,h,l,live,mins,nxt,end,c,A,sm,tm,ent,cost,fin):      # entry, stop and target stay as placed; a trade still open at the end of the data is left out
    n=len(c); r=np.full(n,np.nan); e=np.full(n,len(o),np.int64); fi=np.zeros(n,np.int64)
    for i in range(210,n-1):
        if not A[i]>0: continue
        lim=c[i]-ent*A[i]; b=nxt[i]; z=end[i+1]
        while b<z and not (live[b] and l[b]<lim): b+=1
        if b>=z: fi[i]=-1; continue
        en=min(lim,o[b]); fi[i]=b; sl=en-sm*A[i]; tp=en+tm*A[i]; j=b
        while j<len(o):
            if live[j]:
                if l[j]<=sl: px=sl if j==b else min(sl,o[j]); break
                if j>b and h[j]>tp: px=max(tp,o[j]); break
            j+=1
        if j==len(o): continue
        r[i]=((px-en)-abs(en)*(cost+fin*(mins[j]-mins[b])/525600.))/(sm*A[i]); e[i]=j
    return r,e,fi
def run2(tm,sm=2.5,ent=.5,cost=2e-4,roll=0,every=False,ps=IDX):
    o=[]
    for p in ps:
        b,q,mins,live,now,nxt,end=W[p]; B,F,A=base(b); s=np.ones(len(b),bool) if every else B['vote3']; s=np.roll(s,roll) if roll else s
        r,e,fi=fixed(*(q[k].to_numpy(float) for k in('open','high','low')),live,mins,now,end,b.c.to_numpy(float),np.nan_to_num(A),sm,tm,ent,cost,.06); nx=-1
        for i in np.flatnonzero(s&(fi>0)).tolist():
            if fi[i]>nx:
                nx=e[i]
                if np.isfinite(r[i]): o.append((p,mins[fi[i]],mins[e[i]],r[i]))
    return pd.DataFrame(o,columns=['p','b','s','R'])
def acct(l,x,k=.02):
    x=x[x.s>=C].sort_values('s',ignore_index=True); d=pd.Series(pd.to_datetime(x.s*60,unit='s')); f=1+k*x.R; e=f.cumprod(); m=f.groupby(d.dt.to_period('M')).prod()-1
    st=max(map(len,''.join('L' if r<=0 else ' ' for r in x.R).split())); print(l,{int(a):round(100*(b-1),1) for a,b in f.groupby(d.dt.year).prod().items()},'losing months',(m<0).groupby(m.index.year).sum().tolist(),'drop',round(100*(e/e.cummax().clip(lower=1)-1).min(),1),'streak',st,'total',round(100*(e.iloc[-1]-1)))
if __name__=="__main__":
    print('no day limit'); [show(f'TP {t}',run2(t)) for t in (.5,.75,1.,1.25,1.5,1.75,2.,2.25,2.5,3.)]
    B=run2(2.); B.to_pickle(S+'candtp.pkl'); [show(p,B[B.p==p]) for p in IDX]
    for l,k in (('stop 2',dict(sm=2.)),('stop 3',dict(sm=3.)),('limit .25',dict(ent=.25)),('limit .75',dict(ent=.75)),('cost x3',dict(cost=6e-4)),('any day',dict(every=True)),('shuffled 61',dict(roll=61)),('shuffled 137',dict(roll=137))): show(l,run2(2.,**k))
    acct('strategy 1',run(2.5,9,-5)); acct('TP 2',B); acct('TP .75',run2(.75)); acct('TP 1',run2(1.))
