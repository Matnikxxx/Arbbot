import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from g85 import *
FR={}
def rn(p,k=2.,ent=.5,sm=3.,N=8,th=.5,bail=99,cost=2e-4,fin=.06,every=False,side=1):
    if p not in FR: FR[p]=pre(p)
    b,q,mins,live,nx0,end=FR[p]; O,H,L=(q[x].to_numpy(float) for x in('open','high','low')); z=b if side>0 else b.assign(h=-b.l,l=-b.h,c=-b.c); o,h,l=(O,H,L) if side>0 else (-O,-L,-H); c=z.c; A=np.nan_to_num((z.h-z.l).rolling(14).mean().to_numpy()); s=np.ones(len(c),bool) if every else (c<c.rolling(20).mean()-k*c.rolling(20).std()).to_numpy()
    r,e,fi=outp(o,h,l,live,mins,nx0,end,c.to_numpy(float),A,float(sm),N,float(ent),float(th),bail,cost,fin,s); nx=-1; w=[]
    for i in np.flatnonzero(s&np.isfinite(r)).tolist():
        if every or fi[i]>nx: w.append((p,b.index[i],mins[fi[i]],mins[e[i]],r[i])); nx=e[i]
    return pd.DataFrame(w,columns='p sig buy sell R'.split())
def P(l,x):
    t,r=x.sell.to_numpy(),x.R.to_numpy(); o=[]
    for m in (t<C,t>=C): v=r[m]; w=v>0; o.append(f'n {len(v):3d} win {100*w.mean():.1f} avg {v.mean():+.3f} t {S_(v,t[m])[3]:+.2f} loss {-v[~w].mean()/v[w].mean():.2f}' if len(v)>4 and not w.all() else f'n {len(v)} won {w.sum()} avg {v.mean():+.3f}')
    y=np.histogram(t,YR,weights=r)[0]; print(f'{l:18s} old',o[0],f'up {(y[:11]>0).sum()}/11 | new',o[1],'R',y[11:].round(1))
if __name__=="__main__":
    al=lambda **k: pd.concat([rn(p,**k) for p in IDX]); B=al(); B.to_pickle(S+'cand46.pkl'); P('base',B); [P(p,B[B.p==p]) for p in IDX]
    for l,k in (('band 1.75',dict(k=1.75)),('band 2.25',dict(k=2.25)),('limit .25',dict(ent=.25)),('limit .75',dict(ent=.75)),('stop 2',dict(sm=2.)),('stop 2.5',dict(sm=2.5)),('stop 4',dict(sm=4.)),('5 days',dict(N=5)),('10 days',dict(N=10)),('profit .3',dict(th=.3)),('profit .4',dict(th=.4)),('profit .6',dict(th=.6)),('profit .75',dict(th=.75)),('cost x2',dict(cost=4e-4)),('cost x3',dict(cost=6e-4)),('sells mirror',dict(side=-1)),('any day',dict(every=True))): P(l,al(**k))
    P('gold',rn('XAUUSD')); g=np.random.default_rng(3); E_=al(every=True)
    for l,u in (('old',lambda x:x.sell<C),('new',lambda x:x.sell>=C)): v=B[u(B)].R; s=np.concatenate([g.choice(E_[u(E_)&(E_.p==p)].R.to_numpy(),(20000,(B[u(B)].p==p).sum())) for p in IDX],1); print(l,'random days as good: avg',(s.mean(1)>=v.mean()).mean(),'win',((s>0).mean(1)>=(v>0).mean()).mean())
    mi=lambda x:x.to_numpy().astype('datetime64[m]').astype(int); f=lambda n:(lambda a:a.assign(b=mi(a.buy),s=mi(a.sell)))(pd.read_pickle(S+n+'.pkl')); one=f('cand2'); ov=B.apply(lambda x:((one.p==x.p)&(one.b<x.sell)&(one.s>x.buy)).any(),axis=1); print('overlap with strategy 1',round(ov.mean(),2)); P('overlap',B[ov]); P('no overlap',B[~ov])
    dt=lambda x:pd.Series((x.to_numpy()*60).astype('datetime64[s]')); s=pd.DataFrame({'t':dt(B.sell),'R':B.R.to_numpy()}).sort_values('t'); ret=lambda s:{int(k):float(round(100*((1+.02*v.R).prod()-1),1)) for k,v in s[s.t>='2022'].groupby(s.t.dt.year)}; lm=lambda s:(lambda m:(m<0).groupby(m.index.year).sum().to_dict())(s[s.t>='2022'].groupby(s.t.dt.to_period('M')).R.sum())
    print('46 at 2%',ret(s),'losing months',lm(s),'worst R',s.R.min().round(2)); e=(1+.02*s.R).cumprod(); print('worst drop',round(100*(e/e.cummax()-1).min(),1)); n=s[s.t>='2022']; print('trades a year',n.groupby(n.t.dt.year).size().to_dict()); y=s[s.t>='2026']; print('2026',y.groupby(y.t.dt.month).R.agg(['count','sum']).round(2).T.to_dict('list'),sorted(y.t.dt.month.unique()))
    print('losses since 2022',n[n.R<=0].round(2).astype(str).values.tolist())
    a3=pd.concat([pd.DataFrame({'t':dt(x.s),'R':x.R.to_numpy()}) for x in (one,f('base5'),f('cand3'))]).sort_values('t',ignore_index=True); print('1-3',ret(a3),lm(a3)); a4=pd.concat([a3,s]).sort_values('t',ignore_index=True); print('1-3+46',ret(a4),lm(a4))
    for l,x in (('1-3',a3),('1-3+46',a4)): e=(1+.02*x.R).cumprod(); print(l,'worst drop',round(100*(e/e.cummax()-1).min(),1))
