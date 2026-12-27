import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from three import *
x=EX3.index((1.5,9,-110)); B=pd.concat([pd.DataFrame({'buy':(t[6]*60).astype('datetime64[s]'),'sell':(t[7]*60).astype('datetime64[s]'),'R':t[8].astype(float)}) for t in pd.read_pickle(S+'three0.pkl') if t[0] in ('AUDCAD','NZDCAD') and t[2:6]==('vote2','against200','lim1',x)]); A=pd.read_pickle(S+'cand2.pkl')[['buy','sell','R']]
def show(l,v):
    v=v.sort_values('sell'); n=v[v.sell>='2022']; y=n.sell.dt.year; m=n.groupby([y.rename('y'),n.sell.dt.month.rename('m')]).R.sum(); mb=n.groupby([n.buy.dt.year,n.buy.dt.month]).size(); print('##',l,'trades',n.groupby(y).size().to_dict(),'win',n.groupby(y).R.agg(lambda r:round(100*(r>0).mean())).to_dict()); print(m.unstack().round(2).to_string()); print('losing months',(m<-.005).groupby(level=0).sum().to_dict(),'months with 2+ entries',(mb>=2).groupby(level=0).sum().to_dict())
    for k in (.01,.02): e=(1+k*v.R).cumprod(); print(f'risk {k:.0%}',{a:float(round(100*((1+k*b.R).prod()-1),1)) for a,b in n.groupby(y)},'worst closed drop since 2011',round(100*(e/e.cummax().clip(lower=1)-1).min(),1))
show('strategy 2 alone',B); show('strategies 1 and 2',pd.concat([A,B]))
a,b=(v[v.sell>='2011-06'].groupby(v.sell.dt.to_period('M')).R.sum() for v in (A,B)); z=pd.concat([a,b],axis=1).fillna(0); print('monthly correlation',round(z.corr().iloc[0,1],2))
