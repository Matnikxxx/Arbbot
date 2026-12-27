import sys; sys.path.insert(0,'/home/user/Arbbot'); import numpy as np,pandas as pd; from pathlib import Path; from concurrent.futures import ProcessPoolExecutor
from arbbot.ict import histdata,ifvg,momentum as mo; from arbbot.ict.run import _years
S='/tmp/claude-0/s/444826703270/scratchpad/'
M={'NSXUSD':('America/New_York',570,960,1e-4,(1000,60000)),'SPXUSD':('America/New_York',570,960,1e-4,(500,20000)),'GRXEUR':('Europe/Berlin',540,1050,2e-4,(3000,50000)),'FRXEUR':('Europe/Paris',540,1050,2e-4,(1500,15000)),
'UKXGBP':('Europe/London',480,990,2e-4,(3000,20000)),'JPXJPY':('Asia/Tokyo',540,900,2e-4,(5000,120000)),'HKXHKD':('Asia/Hong_Kong',570,960,2e-4,(8000,60000)),'AUXAUD':('Australia/Sydney',600,960,2e-4,(2500,20000))}
def one(p):
    tz,a,b,cost,pr=M[p]; f=Path(S+p+'.pkl'); q=pd.read_pickle(f) if f.exists() else histdata.load(p,_years({'start':'2011-01-01','end':'2026-12-31'}),Path('data/ict/histdata'),0,pr)
    lt=q.index.tz_convert(tz).tz_localize(None); m=lt.hour*60+lt.minute; k=np.asarray((m>=a)&(m<b)&(lt.weekday<5)); x=q[k][['open','high','low','close']]; x.index=lt[k]
    g=x.groupby(x.index.normalize()); d=g.agg(o=('open','first'),h=('high','max'),l=('low','min'),c=('close','last'),n=('close','size')); d=d[d.n>.6*(b-a)]
    out={}
    for n,t in ifvg.dips(d,max(cost,2e-4)).items():
        v=pd.Series(0.,d.index); n_=pd.Series(0,d.index); 
        for r in t.itertuples():
            i=d.loc[r.date:r.sold]; e=d.o[r.date]; w=np.r_[(i.c.iloc[:-1]/e-1).values,r.r]; v.loc[i.index]+=np.diff(np.r_[0,w])
        out[n]=(v,t.rename(columns={'date':'t'})[['t','r']])
    x.index=x.index.tz_localize('America/New_York'); pn=mo.panel(x,a,b); t=mo.noise({'symbol':p,'cost_abs':0.,'cost_frac':cost},pn,{'band':1.0,'short':True}); rc='r' if 'r' in t else 'ret'; dc='date' if 'date' in t else 'bought'
    v=t.groupby(dc)[rc].sum().reindex(d.index).fillna(0); out['mom']=(v,t.rename(columns={dc:'t',rc:'r'})[['t','r']])
    vol=d.c.pct_change().rolling(60).std().shift()
    return p,out,vol,len(d)
if __name__=="__main__":
    with ProcessPoolExecutor(4) as ex: R=list(ex.map(one,M))
    pd.to_pickle(R,S+'world.pkl'); 
    st=lambda r:f"avg {100*r.mean():+.3f}% win {100*(r>0).mean():.0f} t {r.mean()/r.std()*len(r)**.5:+.2f}"
    for f in ('bounce','down3','mom'):
        P={}
        for p,o,vol,n in R:
            t=o[f][1]; z=t[(t.t>='2012')&(t.t<'2023')]; print(f'{f:7s}{p} days {n} trades {len(z)}',st(z.r)); P[p]=(o[f][0]*(.01/vol).clip(upper=3))
        x=pd.DataFrame(P).mean(axis=1)['2012':'2022']; mth=x.groupby(x.index.to_period('M')).sum(); print('  == pooled 2012-2022 sharpe',round(x.mean()/x.std()*252**.5,2),'month t',round(mth.mean()/mth.std()*len(mth)**.5,2))
