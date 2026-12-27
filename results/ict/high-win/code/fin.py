import contextlib,io,sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad')
with contextlib.redirect_stdout(io.StringIO()): from two import *
A=T[('SPXUSD',1,'rsi2<10','any','tp.5',3)]; J=T[('USDJPY',1,'4 down','any','tp.5',3)]
d=replay('SPXUSD',A,'rsi2<10','any',3); print(A[np.abs(d)>1e-4].assign(replay=(100*(A.r+d))[np.abs(d)>1e-4].round(2),r=100*A.r).round({'r':2}).to_string())
def show(n,Z):
    t=pd.concat([z for _,z in Z]); t=t[t.sold>='2022']; m=(100*pm(t)).reindex(pd.period_range('2022-01','2026-11',freq='M')); c=t.groupby(t.sold.dt.to_period('M')).size(); v=sum(marked(p,z).reindex(days('SPXUSD').index.union(days('USDJPY').index)).fillna(0) for p,z in Z)['2022':]; mm=v.groupby(v.index.to_period('M')).sum(); e=v.cumsum()
    g=t.groupby(t.sold.dt.year).r; print('\n##',n,st(t),'worst drop marked',round(100*(e-e.cummax()).min(),1),'months with a trade',t.date.dt.to_period('M').nunique(),'of 59'); print(pd.DataFrame({'n':g.size(),'win':g.apply(lambda r:round(100*(r>0).mean())),'roi':g.sum().mul(100).round(1),'losing closed':(m<0).groupby(m.index.year).sum(),'losing marked':(mm<-1e-9).groupby(mm.index.year).sum()}).T.to_string())
    print(pd.DataFrame({y:[('' if pd.isna(x) else f'{x:+.1f}') for x in m[str(y)].reindex(pd.period_range(f'{y}-01',f'{y}-12',freq='M'))] for y in range(2022,2027)},index='Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()).T.to_string())
show('US500 oversold',[('SPXUSD',A)]); show('USDJPY four down',[('USDJPY',J)]); show('both',[('SPXUSD',A),('USDJPY',J)])
print(A[A.sold>='2026'].assign(r=lambda q:(100*q.r).round(2)).to_string(index=False)); print('days held',((A.sold-A.date).dt.days).describe()[['mean','max']].round(1).to_dict(),'median win',round(100*A.r[A.r>0].median(),2),'avg loss',round(100*A.r[A.r<=0].mean(),2))
w=A[A.sold>='2022']; print('weeks with entry',w.date.dt.to_period('W').nunique(),'of 254'); a=A.r.to_numpy()
# clustered by month t since trades bunch
for n,z in (('old',A[A.sold<'2022']),('new',w),('all',A)): g=pm(z); print(n,'month-clustered t',round(g.sum()/(g**2).sum()**.5,2))
