import pandas as pd,numpy as np; S='/tmp/claude-0/s/444826703270/scratchpad/'; from concurrent.futures import ProcessPoolExecutor
MK=['XAUUSD','NSXUSD','SPXUSD','EURUSD','GBPUSD','USDJPY','AUDUSD']
V={'core: 15m_trend_up|PW_low_broken|wild_week':('15m_trend_up','PW_low_broken','wild_week'),'no vol filter':('15m_trend_up','PW_low_broken'),'no 15m turn':('PW_low_broken','wild_week')}
def one(p):
    out=[]
    for y in range(2011,2027):
        e=pd.read_pickle(S+f'evs/{p}_{y}.pkl'); z=np.load(S+f'evs/{p}_{y}.npz'); B=np.unpackbits(z['F'],axis=1,count=int(z['n'])).astype(bool); nm=list(z['names'])
        for v,f in V.items():
            w=np.logical_and.reduce([B[:,nm.index(x)] for x in f])
            for tr in ('crt_15m','any'):
                q=e[w&((e.trigger==tr) if tr!='any' else True)].sort_values('t').drop_duplicates(['day','side']); out.append(q.assign(p=p,v=v,tr=tr,y=y))
        for s in (1,-1): out.append(pd.DataFrame({'p':p,'v':'ALL','tr':'any','y':y,'side':[s],'c':[e.loc[e.side==s,'c'].mean()],'n':[1]}))
    return pd.concat(out)
if __name__=="__main__":
    with ProcessPoolExecutor(4) as ex: A=pd.concat(ex.map(one,MK)); A.to_pickle(S+'hid.pkl')
    A=A[A.v!='ALL'].dropna(subset=['c'])
    def f(d):
        w=d.groupby([pd.to_datetime(d.t).dt.to_period('W')]).c.sum(); return f"n {len(d):4d} avg {d.c.mean():+.3f} win {100*(d.c>0).mean():.0f} weekt {w.sum()/(w**2).sum()**.5:+.2f}" if len(d)>4 else f'n {len(d)}'
    for v in V:
        for tr in ('crt_15m','any'):
            for s in (1,-1):
                d=A[(A.v==v)&(A.tr==tr)&(A.side==s)]; print('\n##',v,'|',tr,'| ','BUY' if s>0 else 'SELL mirror')
                for g,ps in (('gold (learned)',MK[:1]),('US100',MK[1:2]),('US500',MK[2:3]),('4 forex',MK[3:]),('all but gold',MK[1:])):
                    q=d[d.p.isin(ps)]; print(f"{g:15s} 2011-22 {f(q[q.y<2023])} | 2023-26 {f(q[q.y>=2023])}")
