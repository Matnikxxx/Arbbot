import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); sys.path.insert(0,'/home/user/Arbbot/results/ict/index-band/code'); from nine import *; import daily as Y; from hw import days as hdays
fr={}
def rn(p,ib=.1,ent=.5,sm=.75,rr=2.,T=10,cost=2e-4,side=1,every=False,fin=.06):
    if p not in fr: b,q,mins,live,now,nxt,end=frame(p); fr[p]=(b,mins,live,now,end,*(q[x].to_numpy(float) for x in('open','high','low')))
    b,mins,live,now,end,O,H,L=fr[p]; z=b if side>0 else b.assign(h=-b.l,l=-b.h,c=-b.c); c=z.c; A=np.nan_to_num((z.h-z.l).rolling(14).mean().to_numpy()); s=((c-z.l)/(z.h-z.l)<ib).to_numpy() if not every else np.ones(len(c),bool); o,h,l=(O,H,L) if side>0 else (-O,-L,-H)
    r,e,fi=outs3(o,h,l,live,mins,now,end,c.to_numpy(float),A,float(sm),float(sm*rr),T,float(ent),cost,fin,s); nx=-1; w=[]
    for i in np.flatnonzero(s&np.isfinite(r)).tolist():
        if every or fi[i]>nx: w.append((p,mins[fi[i]],mins[e[i]],r[i],b.index[i])); nx=e[i]
    return pd.DataFrame(w,columns='p buy sell R sig'.split())
def P(l,x):
    t,r=x.sell.to_numpy(),x.R.to_numpy(); o=[]
    for m in (t<C,t>=C): v=r[m]; w=v>0; o.append(f'n {len(v):3d} win {100*w.mean():.1f} avg {v.mean():+.3f} t {S_(v,t[m])[3]:+.2f} loss {-v[~w].mean()/v[w].mean():.2f}')
    y=np.histogram(t,YR,weights=r)[0]; print(f'{l:20s} old',o[0],f'up {(y[:11]>0).sum()}/11 | new',o[1],'R',y[11:].round(1))
if __name__=="__main__":
    al=lambda **k: pd.concat([rn(p,**k) for p in IDX]); B=al(); B.to_pickle(S+'cand12.pkl'); P('base',B); [P(p,B[B.p==p]) for p in IDX]
    for l,k in (('lowest 5%',dict(ib=.05)),('lowest 15%',dict(ib=.15)),('lowest 20%',dict(ib=.2)),('no limit',dict(ent=-1)),('limit .25',dict(ent=.25)),('limit .75',dict(ent=.75)),('stop .5',dict(sm=.5)),('stop .6',dict(sm=.6)),('stop .9',dict(sm=.9)),('stop 1',dict(sm=1.)),('1:1.5',dict(rr=1.5)),('1:2.5',dict(rr=2.5)),('1:3',dict(rr=3.)),('3 days',dict(T=3)),('5 days',dict(T=5)),('cost x2',dict(cost=4e-4)),('cost x3',dict(cost=6e-4)),('sells mirror',dict(side=-1)),('any day',dict(every=True)),('gold',None)): P(l,al(**k) if k is not None else rn('XAUUSD'))
    g=np.random.default_rng(3); E_=al(every=True)
    for l,u in (('old',lambda x:x.sell<C),('new',lambda x:x.sell>=C)): v=B[u(B)].R; s=np.concatenate([g.choice(E_[u(E_)&(E_.p==p)].R.to_numpy(),(20000,(B[u(B)].p==p).sum())) for p in IDX],1); print(l,'random days as good',(s.mean(1)>=v.mean()).mean())
    a=pd.read_pickle(S+'cand2.pkl'); a=a.assign(b=a.buy.to_numpy().astype('datetime64[m]').astype(int),s=a.sell.to_numpy().astype('datetime64[m]').astype(int)); ov=B.apply(lambda x:((a.p==x.p)&(a.b<x.sell)&(a.s>x.buy)).any(),axis=1); print('overlap with strategy 1',round(ov.mean(),2)); P('overlap',B[ov]); P('no overlap',B[~ov])
    x=pd.concat([Y.run(d,((d.c-d.l)/(d.h-d.l)<.1).to_numpy(),limit=.5,stop=.75,days=10,exit_=None,target=1.5) for d in (hdays(p)[['o','h','l','c']] for p in IDX)]); Y.line('daily tester 2011-2026',x)
    s=B.assign(sell=(B.sell*60).astype('datetime64[s]')).sort_values('sell'); print('at 2%',{int(k):float(round(100*((1+.02*v.R).prod()-1),1)) for k,v in s.groupby(s.sell.dt.year)}); e=(1+.02*s.R).cumprod(); print('worst drop',round(100*(e/e.cummax()-1).min(),1)); m=s.groupby(s.sell.dt.to_period('M')).R.sum(); m=m[m.index>='2022-01']; print('losing months',(m<0).groupby(m.index.year).sum().to_dict()); print('losing streak',max(len(k) for k in ''.join('L' if r<=0 else ' ' for r in s.R).split()))
