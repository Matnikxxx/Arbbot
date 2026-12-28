import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from v50 import *
K=dict(sm=1.5); al=lambda **k: pd.concat([rn2(p,**{**K,**k}) for p in IDX]); B=al(); B.to_pickle(S+'cand50.pkl'); P('base',B); [P(p,B[B.p==p]) for p in IDX]
for l,k in (('lowest 5%',dict(ib=.05)),('lowest 15%',dict(ib=.15)),('lowest 20%',dict(ib=.2)),('limit .1',dict(ent=.1)),('limit .4',dict(ent=.4)),('limit .5',dict(ent=.5)),('stop 1',dict(sm=1.)),('stop 1.25',dict(sm=1.25)),('stop 1.75',dict(sm=1.75)),('5 days',dict(N=5)),('profit 0',dict(th=0.)),('profit .5',dict(th=.5)),('cost x3',dict(cost=6e-4)),('sells mirror',dict(side=-1)),('any day',dict(every=True))): P(l,al(**k))
g=np.random.default_rng(3); E_=al(every=True)
for l,u in (('old',lambda x:x.sell<C),('new',lambda x:x.sell>=C)): v=B[u(B)].R; s=np.concatenate([g.choice(E_[u(E_)&(E_.p==p)].R.to_numpy(),(20000,(B[u(B)].p==p).sum())) for p in IDX],1); print(l,'random days as good: avg',(s.mean(1)>=v.mean()).mean(),'win',((s>0).mean(1)>=(v>0).mean()).mean())
mi=lambda x:x.to_numpy().astype('datetime64[m]').astype(int); f=lambda n:(lambda a:a.assign(b=mi(a.buy),s=mi(a.sell)))(pd.read_pickle(S+n+'.pkl')); T=[f(n) for n in('cand2','base5','cand3')]; one=T[0]
ov=B.apply(lambda x:((one.p==x.p)&(one.b<x.sell)&(one.s>x.buy)).any(),axis=1); print('overlap with strategy 1',round(ov.mean(),2))
vb=lambda p:pd.Series(base(FR[p][0])[0]['vote3'],FR[p][0].index); V={p:vb(p) for p in IDX}; k1=np.array([V[p][d] for p,d in zip(B.p,B.sig)]); P('strategy 1 signal too',B[k1]); P('no signal of 1',B[~k1])
dt=lambda x:pd.Series((np.asarray(x)*60).astype('datetime64[s]')); s=pd.DataFrame({'t':dt(B.sell),'R':B.R.to_numpy()}); a3=pd.concat([pd.DataFrame({'t':dt(x.s),'R':x.R.to_numpy()}) for x in T])
def show(l,x,k):
    x=x[x.t>='2022'].sort_values('t',ignore_index=True); f=1+k*x.R; e=f.cumprod(); y=x.t.dt.year; m=f.groupby(x.t.dt.to_period('M')).prod()-1; print(f'{l:20s}',{int(a):float(round(100*(b-1),1)) for a,b in f.groupby(y).prod().items()},'losing months',(m<0).groupby(m.index.year).sum().tolist(),'drop',round(100*(e/e.cummax().clip(lower=1)-1).min(),1),'worst month',round(100*m.min(),1),'total',round(100*(e.iloc[-1]-1)),'n',len(x),'win',round(100*(x.R>0).mean(),1)); return m,x
m,x=show('new alone 2%',s,.02); show('1-3 at 2%',a3,.02); show('1-3 + new at 2%',pd.concat([a3,s]),.02)
for k in (.025,.03): show(f'1-3 only at {100*k:.1f}%',a3,k)
z=x[x.t>='2026']; print('new 2026',{str(a):(len(b),round(b.R.sum(),2),round(100*((1+.02*b.R).prod()-1),1)) for a,b in z.groupby(z.t.dt.to_period('M'))}); print('trades by year',x.groupby(x.t.dt.year).size().to_dict(),'worst R',round(x.R.min(),2),'streak',max(map(len,''.join('L' if r<=0 else ' ' for r in x.R).split())))
