# each frozen card on every market of the set (and gold), 2% risk, one account
import sys; sys.path.insert(0,'/home/user/Arbbot'); import pandas as pd,numpy as np; from arbbot.ict import forward_set as F; from concurrent.futures import ProcessPoolExecutor
S='/tmp/claude-0/s/444826703270/scratchpad/'; N={'US100':'NSXUSD','US500':'SPXUSD','GOLD':'XAUUSD'}; F.FOREX['GOLD']='-'
M=['US100','US500','AUDCAD','NZDCAD','EURGBP','GOLD']; OWN={c:list(r['markets']) for c,r in F.RULES.items()}
def go(m):
    q=pd.read_pickle(S+N.get(m,m)+'.pkl')[['open','high','low','close']]; q.index=q.index.tz_convert('America/New_York').tz_localize(None).as_unit('ns'); d=F.sessions(q,m in F.FOREX); o=[]
    for c in F.RULES:
        F.RULES[c]['fin']=.02 if m in F.FOREX and m!='GOLD' else .06; t=F.trades(c,m,q,d); o.append(t[~t.status.isin(['open','order waiting'])])
    return pd.concat(o)
if __name__=="__main__":
    with ProcessPoolExecutor(4) as ex: A=pd.concat(ex.map(go,M))
    A['t']=pd.to_datetime(A.exit_time); A['R']=A.net_r.astype(float); A['own']=[m in OWN[c] for c,m in zip(A.card,A.market)]; A.to_pickle(S+'allm.pkl')
    f=lambda x:f"{len(x):4d} {100*(x.R>0).mean():5.1f}% {x.R.mean():+.3f}"
    for c in OWN:
        for m in M: x=A[(A.card==c)&(A.market==m)]; print(c,f'{m:7s}','OWN' if m in OWN[c] else '   ','| 2011-21',f(x[x.t<'2022']),'| 2022-26',f(x[x.t>='2022']))
    def show(l,x,k=.02):
        x=x[x.t>='2022'].sort_values('t',kind='stable'); g=1+k*x.R; e=np.r_[1,g.cumprod()]; mo=g.groupby(x.t.dt.to_period('M')).prod()
        print(f'{l:28s} n {len(x)} win {100*(x.R>0).mean():.1f} avg {x.R.mean():+.3f}',{int(y):round(100*(v-1),1) for y,v in g.groupby(x.t.dt.year).prod().items()},'losing months',(mo<1).groupby(mo.index.year).sum().tolist(),'drop',round(100*(e/np.maximum.accumulate(e)-1).min(),1),'total',round(100*(e[-1]-1)))
    five=A[A.market!='GOLD']; show('now',A[A.own]); show('all on 5 markets',five); show('all on 5 + gold',A); show('only the added, 5 markets',five[~five.own])
    dr=lambda x:(lambda e:(e/np.maximum.accumulate(e)-1).min())(np.r_[1,(1+.02*x.sort_values('t',kind='stable').R).cumprod()])
    print('2011-21 drop now',dr(A[A.own&(A.t<'2022')]),'5 markets',dr(five[five.t<'2022']),'added avg',five[~five.own&(five.t<'2022')].R.mean())
    for k in (.01,.0125,.015): show(f'5 markets at {k:.2%}',five,k)
