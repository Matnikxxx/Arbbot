import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from v46 import *
def rn2(p,ib=.1,ent=.25,sm=2.,N=10,th=.25,bail=99,cost=2e-4,fin=.06,every=False,side=1):
    if p not in FR: FR[p]=pre(p)
    b,q,mins,live,nx0,end=FR[p]; O,H,L=(q[x].to_numpy(float) for x in('open','high','low')); z=b if side>0 else b.assign(h=-b.l,l=-b.h,c=-b.c); o,h,l=(O,H,L) if side>0 else (-O,-L,-H); c=z.c; A=np.nan_to_num((z.h-z.l).rolling(14).mean().to_numpy()); s=np.ones(len(c),bool) if every else ((c-z.l)/(z.h-z.l)<ib).to_numpy()
    r,e,fi=outp(o,h,l,live,mins,nx0,end,c.to_numpy(float),A,float(sm),N,float(ent),float(th),bail,cost,fin,s); nx=-1; w=[]
    for i in np.flatnonzero(s&np.isfinite(r)).tolist():
        if every or fi[i]>nx: w.append((p,b.index[i],mins[fi[i]],mins[e[i]],r[i])); nx=e[i]
    return pd.DataFrame(w,columns='p sig buy sell R'.split())
if __name__=="__main__":
    al=lambda **k: pd.concat([rn2(p,**k) for p in IDX]); B=al(); B.to_pickle(S+'cand50.pkl'); P('base',B); [P(p,B[B.p==p]) for p in IDX]
    for l,k in (('lowest 5%',dict(ib=.05)),('lowest 15%',dict(ib=.15)),('lowest 20%',dict(ib=.2)),('limit .1',dict(ent=.1)),('limit .4',dict(ent=.4)),('limit .5',dict(ent=.5)),('stop 1.5',dict(sm=1.5)),('stop 2.5',dict(sm=2.5)),('stop 3',dict(sm=3.)),('5 days',dict(N=5)),('8 days',dict(N=8)),('profit 0',dict(th=0.)),('profit .5',dict(th=.5)),('cost x3',dict(cost=6e-4)),('any day',dict(every=True))): P(l,al(**k))
    mi=lambda x:x.to_numpy().astype('datetime64[m]').astype(int); f=lambda n:(lambda a:a.assign(b=mi(a.buy),s=mi(a.sell)))(pd.read_pickle(S+n+'.pkl')); T=[f(n) for n in('cand2','base5','cand3')]; one=T[0]
    ov=B.apply(lambda x:((one.p==x.p)&(one.b<x.sell)&(one.s>x.buy)).any(),axis=1); print('overlap with strategy 1',round(ov.mean(),2)); P('overlap',B[ov]); P('no overlap',B[~ov])
    dt=lambda x:pd.Series((np.asarray(x)*60).astype('datetime64[s]')); s=pd.DataFrame({'t':dt(B.sell),'R':B.R.to_numpy()}); a3=pd.concat([pd.DataFrame({'t':dt(x.s),'R':x.R.to_numpy()}) for x in T])
    def show(l,x,k):
        x=x[x.t>='2022'].sort_values('t',ignore_index=True); f=1+k*x.R; e=f.cumprod(); y=x.t.dt.year; m=f.groupby(x.t.dt.to_period('M')).prod()-1; print(f'{l:26s}',{int(a):float(round(100*(b-1),1)) for a,b in f.groupby(y).prod().items()},'losing months',(m<0).groupby(m.index.year).sum().tolist(),'drop',round(100*(e/e.cummax().clip(lower=1)-1).min(),1),'worst month',round(100*m.min(),1),'total',round(100*(e.iloc[-1]-1)),'trades/yr',round(len(x)/4.87)); return m
    m=show('new alone 2%',s,.02); show('1-3 at 2%',a3,.02); show('1-3 + new at 2%',pd.concat([a3,s]),.02)
    for k in (.025,.027,.03): show(f'1-3 only at {100*k:.1f}%',a3,k)
    print('new, 2026 by month',(100*m[m.index.year==2026]).round(1).astype(str).to_dict())
