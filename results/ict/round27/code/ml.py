import sys; sys.path.insert(0,'/home/user/Arbbot'); sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad')
from tw import *; from arbbot.ict import ifvg
from sklearn.linear_model import Ridge; from sklearn.ensemble import HistGradientBoostingRegressor as GB; from sklearn.preprocessing import StandardScaler; from sklearn.pipeline import make_pipeline
FX=['EURUSD','GBPUSD','USDJPY','AUDUSD','USDCAD','USDCHF','EURJPY','EURGBP','AUDNZD','AUDCAD','NZDCAD','EURCHF','GBPCHF']
C={p:pd.read_pickle(S+f'hh_{p}.pkl') for p in FX+['XAUUSD','NSXUSD']}
def frame(p,mode):
    P,D=C[p]; c=D.c; r=c.pct_change(); v=r.rolling(20).std(); d=r.clip(upper=0).abs().ewm(alpha=.5).mean(); u=r.clip(lower=0).ewm(alpha=.5).mean()
    F=pd.DataFrame({f'r{n}':(c/c.shift(n)-1)/(v*n**.5) for n in (1,2,3,5,10,21,63,126,252)}); F['clv']=(c-D.l)/(D.h-D.l); F['rsi']=u/(u+d); F['rng']=(D.h-D.l)/c/v; F['volr']=v/r.rolling(120).std()
    for q in ('NSXUSD','XAUUSD','EURUSD','USDJPY'): z=C[q][1].c.pct_change(); F['x'+q]=(z/z.rolling(20).std()).reindex(F.index)
    F=F.shift(); vv=v.shift(); o=P[19]                       # 09:30, features from the day before
    if mode=='day': y=P[32]/o-1; fin=0
    else: y=o.shift(-1)/o-1; fin=(.06 if p in('XAUUSD','NSXUSD') else .02)/365*np.r_[(P.index[1:]-P.index[:-1]).days,0]
    F['y']=y/vv; F['raw']=y; F['v']=vv; F['cost']=COST(p)+fin; F['p']=p; F['date']=P.index; return F.replace([np.inf,-np.inf],np.nan).dropna()
def walk(ps,mode,kind):
    A=pd.concat([frame(p,mode) for p in ps],ignore_index=True); X=[c for c in A if c not in('y','raw','v','cost','p','date')]; out=[]
    for y in range(2015,2027):
        tr=A[A.date<f'{y-1}-12-28']; te=A[A.date.dt.year==y].copy()
        m=make_pipeline(StandardScaler(),Ridge(alpha=len(tr)*.1)) if kind=='ridge' else GB(max_iter=150,learning_rate=.03,max_leaf_nodes=8,min_samples_leaf=200,l2_regularization=10,random_state=0)
        m.fit(tr[X],tr.y.clip(-4,4)); cut=np.quantile(np.abs(m.predict(tr[X])),.7); te['f']=m.predict(te[X]); out.append(te[te.f.abs()>cut])
    q=pd.concat(out); q['r0']=np.sign(q.f)*q.raw-q.cost; q['r']=q.r0*.01/(q.v*252**.5/ (12**.5))/len(ps)**.5; q['sold']=q.date; return q
if __name__=="__main__":
    for n,ps in dict(fx=FX,gold=['XAUUSD'],us100=['NSXUSD'],gold_us100=['XAUUSD','NSXUSD']).items():
        for mode in('day','24h'):
            for kind in('ridge','gb'):
                q=walk(ps,mode,kind); s=''
                for a,b in (('2015-01-01','2022-12-31'),('2023-01-01','2026-11-13'),('2026-01-01','2026-11-13')):
                    e=ifvg.describe(ifvg.account({'m':q},{'m':1.},a,b),a,b); z=q[(q.date>=a)&(q.date<=b)]; s+=f" | n {len(z)} win {100*(z.r0>0).mean():.0f} sh {float(e['sharpe'])} losing {sum(e['losing_months'].values())}"
                print(n,mode,kind,s,flush=True)
