import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from mid import *
R=pd.read_pickle(S+'mid.pkl'); T={tuple(x[:7]):x[7] for x in R}; A=pd.read_pickle(S+'mid_t.pkl')
F=lambda t:'n %d win %.0f avg %+.2f%% t %+.2f loss=%.1f wins'%st(t)
def show(n,t,months=True):
    t=t.sort_values('sold'); d,x=t[t.sold<'2022'],t[t.sold>='2022']; print('\n##',n,'\nold',F(d),'\nnew',F(x)); y=t.groupby(t.sold.dt.year).r.agg(['size',lambda v:round(100*(v>0).mean()),lambda v:round(100*v.sum(),1)]).set_axis(['n','win','roi'],axis=1); m=100*t.groupby(t.sold.dt.to_period('M')).r.sum(); y['losing']=(m<0).groupby(m.index.year).sum(); c=x.groupby(x.date.dt.to_period('M')).size().reindex(pd.period_range('2022-01','2026-11',freq='M')).fillna(0); print(y.T.to_string()); print('months with 2+ trades',int((c>=2).sum()),'of 59, by year',(c>=2).groupby(c.index.year).sum().tolist(),'with none',int((c==0).sum())); e=x.r.cumsum(); eo=d.r.cumsum(); print('worst closed drop new',round(100*(e-e.cummax()).min(),1),'old',round(100*(eo-eo.cummax()).min(),1),'worst trade',round(100*t.r.min(),1)); g=x.groupby(x.sold.dt.to_period('M')).r.sum(); print('month-clustered t new',round(g.sum()/(g**2).sum()**.5,2))
    if months: print(pd.DataFrame({yy:[('' if pd.isna(v) else f'{v:+.1f}') for v in m.reindex(pd.period_range(f'{yy}-01',f'{yy}-12',freq='M'))] for yy in range(2022,2027)},index='Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()).T.to_string())
k=('NSXUSD',1,'10d low','up200',2,.75,2); show('US100 10d low, uptrend',T[k]); show('US100 10d low, any trend',T[('NSXUSD',1,'10d low','any',2,.75,2)])
print('\nneighbours'); 
for sn in ('5d low','10d low','rsi2<10','3 down'):
    for sm,tm in ((2,.75),(1.5,.75),(1.5,.5),(2,1)):
        for dd in (2,5): t=T[('NSXUSD',1,sn,'up200',sm,tm,dd)]; u=T[('SPXUSD',1,sn,'up200',sm,tm,dd)]; print(sn,sm,tm,dd,'| US100 old',F(t[t.sold<'2022']),'| new',F(t[t.sold>='2022']),'| US500 new',F(u[u.sold>='2022']))
g=A[(A.win>=72)&(A.cost_wins<=3.2)&(A.n>=165)&(A.t>1.65)&A.h].sort_values('t',ascending=False).drop_duplicates(['p','side']); print(g.round(2).to_string(index=False)); show('stack of the top old pick per market',pd.concat([T[tuple(r[:7])] for r in g.values.tolist()]))
b=days('NSXUSD'); s,f,_,atr=sigs(b); up=f['up200'].to_numpy(); rng=np.random.default_rng(0)
