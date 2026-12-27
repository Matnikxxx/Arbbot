import sys; sys.path.insert(0,'/home/user/Arbbot')
import pandas as pd,numpy as np; from arbbot.ict import ifvg,momentum as mo
df=pd.read_pickle(S:='/tmp/claude-0/s/444826703270/scratchpad/NSXUSD.pkl'); p=mo.panel(df,570,960); m={'symbol':'NSXUSD','cost_abs':0.,'cost_frac':1e-4}
T=ifvg.dips(ifvg.cash_days(df))
V={f'noise{b}{"" if s else "_long"}':mo.noise(m,p,{'band':b,'short':s}) for b in (1.0,1.5) for s in (True,False)}
# more brisk exits for a higher win rate: first break of the day, target/stop in day ranges
for t,s in ((.25,.25),(.25,.5),(.5,.5)): V[f'first_{t}_{s}']=mo.first_break(m,p,{'side':'both','target':t,'stop':s})
V['first_eod']=mo.first_break(m,p,{'side':'both'})
T|={k:v.rename(columns={'bought':'date'})[['date','sold','r' if 'r' in v else 'ret']].set_axis(['date','sold','r'],axis=1) for k,v in V.items()}
def mm(n,a,b): return ifvg.account(T,{n:1.},a,b).pipe(lambda r:r.groupby(r.index.to_period('M')).sum()).reindex(pd.period_range(a,b,freq='M')).fillna(0)
D=pd.DataFrame({n:mm(n,'2012-01-01','2022-12-31') for n in T}); 
print(D.corr().loc[['bounce','down3']].round(2).to_string()); w=.01/D.std(); print(w.round(2).to_dict())
def show(k,a,b):
    W={x:w[x] for x in k}; e=ifvg.describe(ifvg.account(T,W,a,b),a,b); q=pd.concat([T[x] for x in k]); q=q[(q.date>=a)&(q.date<=b)]; ww=ifvg.account(T,W,a,b); ww=ww.groupby(ww.index.to_period('W')).sum()
    return f"n {len(q)} win {100*(q.r>0).mean():.0f} weekswon {100*(ww>0).mean():.0f} | yr {float(e['per_year_pct'])} dd {float(e['worst_drop_pct'])} sh {float(e['sharpe'])} losing {list(e['losing_months'].values())}"
if __name__=="__main__":
    print('DEV 2012-2022')
    for n in V: print(f"{n:16s} alone  {show([n],'2012-01-01','2022-12-31')}"); print(f"{'':16s} +dips  {show([n,'bounce','down3'],'2012-01-01','2022-12-31')}")
    print('dips', show(['bounce','down3'],'2012-01-01','2022-12-31'))
