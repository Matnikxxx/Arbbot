import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from ver3 import *
PS=('AUDCAD','NZDCAD','EURGBP'); B=dict(frac=.5,vote=3)
def job(a):
    p,l,k=a; return l,p,rep3(p,**(B|k))
V_=[('base',{}),('cost x1.5',dict(cost=3e-4)),('cost x2',dict(cost=4e-4)),('cost x3',dict(cost=6e-4)),('0.03% through limit',dict(thru=3e-4)),('limit .4',dict(frac=.4)),('limit .6',dict(frac=.6)),('limit .75',dict(frac=.75)),('stop 1.25',dict(sm=1.25)),('stop 1.75',dict(sm=1.75)),('stop 2',dict(sm=2)),('7 days',dict(N=7)),('2 signs',dict(vote=2)),('4 signs',dict(vote=4)),('no 200-day rule',dict(rule=False)),('any day',dict(every=True))]
if __name__=="__main__":
    with ProcessPoolExecutor(3) as ex: R=list(ex.map(job,[(p,l,k) for p in PS for l,k in V_]))
    f=lambda v:f"n {len(v)} win {100*(v.R>0).mean():.1f} avg {v.R.mean():+.3f} loss {-v.R[v.R<=0].mean()/v.R[v.R>0].mean():.1f}"
    for l,_ in V_:
        v=pd.concat([x for a,p,x in R if a==l]); 
        if l=='base': b=v; v.to_pickle(S+'base5.pkl')
        n=v[v.sell>='2022']; print(f'{l:20s} old',f(v[v.sell<'2022']),'| new',f(n),'| year return at 2%',{int(y):round(100*((1+.02*x.sort_values("sell").R).prod()-1),1) for y,x in n.groupby(n.sell.dt.year)} if l!='any day' else '')
    for p in PS: v=b[b.p==p]; print(p,'old',f(v[v.sell<'2022']),'| new',f(v[v.sell>='2022']))
    y=b.sell.dt.year; print(b.groupby(y).R.agg(n='count',win=lambda r:100*(r>0).mean(),sum='sum').round(1).T.to_string()); n=b[b.sell>='2022']; m=n.groupby([n.sell.dt.year.rename('y'),n.sell.dt.month.rename('m')]).R; print(m.sum().unstack().round(2).to_string()); mb=n.groupby([n.buy.dt.year,n.buy.dt.month]).size(); print('2+ months',(mb>=2).groupby(level=0).sum().to_dict()); e=(1+.02*b.sort_values('sell').R).cumprod(); print('worst closed drop at 2%',round(100*(e/e.cummax().clip(lower=1)-1).min(),1))
    w=pd.concat([x for a,p,x in R if a=='any day']); g=np.random.default_rng(2)
    for l,u in (('old',lambda f:f.sell<'2022'),('new',lambda f:f.sell>='2022')): s=g.choice(w[u(w)].R.to_numpy(),(20000,u(b).sum())); print(l,'random as good',(s.mean(1)>=b[u(b)].R.mean()).mean())
