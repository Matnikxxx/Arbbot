import sys; sys.path.insert(0,'/home/user/Arbbot')
import numpy as np,pandas as pd; from concurrent.futures import ProcessPoolExecutor
from arbbot.ict import candles
def one(seed):
    rng=np.random.default_rng(seed); idx=pd.date_range("2021-01-04","2021-07-30",freq="1min",tz="America/New_York"); idx=idx[(idx.weekday<5)&(idx.hour!=17)]
    rows,q=[],20000.
    for a in range(0,len(idx),20000):
        z=q+np.cumsum(rng.standard_normal((min(20000,len(idx)-a),300))*.3,axis=None).reshape(-1,300); q=z[-1,-1]; rows.append(np.c_[z.max(1),z.min(1),z[:,-1]])
    p=np.vstack(rows); o=np.r_[20000.,p[:-1,2]]
    df=pd.DataFrame({"open":o,"high":np.maximum(o,p[:,0]),"low":np.minimum(o,p[:,1]),"close":p[:,2]},index=idx.tz_convert("UTC"))
    out=[]
    for ev,F,n in candles.table(df,0.,df): 
        g=ev.groupby(['trigger','side'])[['a','b','c']].mean(); out.append(g)
        for k in ('mmxm_buy','D_trend_up','low_of_day','15m_push_up','range_used'): out.append(pd.DataFrame([ev.loc[F[:,n.index(k)],['a','b','c']].mean()],index=pd.MultiIndex.from_tuples([('fact '+k,ev.side.iloc[0])])))
    return pd.concat(out)
if __name__=="__main__":
    with ProcessPoolExecutor(4) as ex: R=list(ex.map(one,range(100,132)))
    A=pd.concat(R,keys=range(len(R))); g=A.groupby(level=[1,2]); print((g.mean()).round(4).join((g.mean()/g.std()*len(R)**.5).round(2),rsuffix='_t').to_string())
    m=A.groupby(level=0).mean(); print('all',m.mean().round(4).to_dict(),(m.mean()/m.std()*len(R)**.5).round(2).to_dict())
