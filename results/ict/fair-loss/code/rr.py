import sys,time; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from hw import *
XR={'1:1 half':(.5,.5),'1:1 day':(1,1),'1.5:1 half':(.75,.5),'1.5:1 day':(1.5,1)}
def facts(p,side,b,all_):
    z=b if side>0 else b.assign(o=-b.o,h=-b.l,l=-b.h,c=-b.c); s,f,rsi,atr=sigs(z); c=z.c; R=z.h-z.l; F=dict(s)|{k:v for k,v in f.items() if k!='any'}
    F|={'rsi2>90':rsi>90,'close top':(c-z.l)/R>.8,'3 up':(c.diff()>0).rolling(3).sum()==3,'20d high':c>=c.rolling(20).max(),'20d low':c<=c.rolling(20).min(),'wild':R.rolling(5).mean()>1.25*R.rolling(60).mean(),'calm':R.rolling(5).mean()<.8*R.rolling(60).mean(),'inside':(z.h<z.h.shift())&(z.l>z.l.shift()),'narrow7':R<=R.rolling(7).min(),'wide':R>1.5*atr,'swept low':(z.l<z.l.shift())&(c>z.l.shift()),'outside up':(z.l<z.l.shift())&(c>z.h.shift()),'week up':c>c.shift(5),'month up':c>c.shift(21),'month down':c<c.shift(21),'quarter up':c>c.shift(63)}
    wk=z.l.groupby(z.index.to_period('W')).min().shift(); wl=pd.Series(wk.reindex(z.index.to_period('W')).values,z.index); F['below last week']=c<wl; F['swept last week']=(z.l<wl)&(c>wl)
    for i,n in enumerate(('mon','tue','wed','thu','fri')): F['after '+n]=pd.Series(z.index.weekday==i,z.index)
    d0=z.index.to_numpy().astype('datetime64[D]'); left=np.busday_count(d0+1,(d0.astype('datetime64[M]')+1).astype('datetime64[D]')); F['month end']=pd.Series(left<3,z.index); F['month start']=pd.Series(z.index.day<=5,z.index)
    for q in ('NSXUSD','XAUUSD','USDJPY','EURUSD'):
        if q!=p: x=all_[q].c.reindex(z.index).ffill(); F[f'{q} up5']=x>x.shift(5); F[f'{q} down5']=x<x.shift(5)
    return {k:v.fillna(False).to_numpy(bool) for k,v in F.items()},atr.to_numpy()
def one(p):
    all_={q:days(q) for q in dict.fromkeys((p,'NSXUSD','XAUUSD','USDJPY','EURUSD'))}; b=all_[p]; q=pd.read_pickle(S+p+'.pkl'); ny=q.index.tz_convert('America/New_York').tz_localize(None); idx=p in('NSXUSD','SPXUSD')
    stamp=ny.as_unit('ns').asi8; m=60*10**9; st_=(b.index+pd.Timedelta(minutes=570 if idx else -240)).as_unit('ns').asi8; at=np.searchsorted(stamp,st_); O,H,L=(q[k].to_numpy() for k in('open','high','low')); wd=np.asarray(ny.hour*60+ny.minute); live=~((wd>=1000)&(wd<1200))     # no fills judged on rollover prices
    cost,fin=MK[p]; out=[]
    for side in (1,-1):
        F,A=facts(p,side,b,all_); o,h,l=(O,H,L) if side>0 else (-O,-L,-H); n=len(b); Y={}
        for x,(sm,tm) in XR.items():
            r=np.full(n,np.nan); e_=np.zeros(n,int)
            for i in range(210,n-12):
                a=at[i+1]; z=at[i+11]; en=o[a]; sl,tp=en-sm*A[i],en+tm*A[i]; v=live[a:z]; w1=np.flatnonzero((l[a:z]<=sl)&v); w2=np.flatnonzero((h[a:z]>tp)&v); j1=w1[0] if len(w1) else 9**9; j2=w2[0] if len(w2) else 9**9
                if j1<=j2 and j1<9**9: px,j=min(sl,o[a+j1]),j1
                elif j2<9**9: px,j=(tp if j2==0 else max(tp,o[a+j2])),j2
                else: px,j=o[z],z-a
                dd=(stamp[a+j]-stamp[a])/(1440*m); r[i]=(px-en-abs(en)*(cost+fin*dd/365))/(sm*A[i]); e_[i]=np.searchsorted(st_,stamp[a+j],side='right')-1
            Y[x]=(r,e_)
        out.append((p,side,list(F),np.stack(list(F.values()),1),Y,b.index))
    return out
def seq(k,r,e):
    keep=[]; nx=-1
    for i in k.tolist():
        if i+1>nx-0 and i>=nx and np.isfinite(r[i]): keep.append(i); nx=e[i]
    return np.array(keep,int)
def mine(a):
    p,side,nm,B,Y,ix,null=a; cut=np.searchsorted(ix,pd.Timestamp('2021-12-15')); out=[]; f=len(nm)
    for x,(r,e) in Y.items():
        r=r.copy()
        if null: g=np.random.default_rng(null*7+len(nm)+side); s=g.integers(200,2000); ok=slice(210,len(r)-12); r[ok]=np.roll(r[ok],s); e=np.arange(len(r))+3
        for i in range(f):
            for j in range(i,f):
                k=np.flatnonzero(B[:,i]&B[:,j]); 
                if (k<cut).sum()<30: continue
                k=seq(k,r,e); d,t=r[k[k<cut]],r[k[k>=cut]]
                if len(d)<30: continue
                w=d>0; h=len(d)//2
                out.append((null,p,side,nm[i],nm[j],x,len(d),100*w.mean(),d.mean(),d.mean()/d.std()*len(d)**.5,d[:h].mean(),d[h:].mean(),-d[~w].mean()/d[w].mean() if w.any() and (~w).any() else 0,len(t),100*(t>0).mean() if len(t) else np.nan,t.mean() if len(t) else np.nan,k))
    return pd.DataFrame(out,columns='null p side f1 f2 exit n win avg t h1 h2 lossinwins n_t win_t avg_t k'.split())
if __name__=="__main__":
    t0=time.time()
    with ProcessPoolExecutor(4) as ex:
        W=[x for r in ex.map(one,MK) for x in r]; pd.to_pickle(W,S+'rr_w.pkl'); print('built',round(time.time()-t0),flush=True)
        A=pd.concat(ex.map(mine,[(*w,n) for n in (0,1,2) for w in W]),ignore_index=True)
    A.to_pickle(S+'rr.pkl'); print('versions',(A.null==0).sum(),round(time.time()-t0))
    for wn in (65,70,75):
        for n in (0,1,2):
            g=A[(A.null==n)&(A.win>=wn)&(A.h1>0)&(A.h2>0)&(A.n_t>=5)]; print('REAL' if n==0 else 'LUCK',f'old win>={wn}',len(g),'| new win',round(g.win_t.mean(),1),'avg R',round(g.avg_t.mean(),3),'profitable %',round(100*(g.avg_t>0).mean()) if len(g) else '')
