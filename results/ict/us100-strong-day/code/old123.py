import pandas as pd; S='/tmp/claude-0/s/444826703270/scratchpad/'; V=pd.concat([pd.read_pickle(S+f)[['sell','R']] for f in ('cand2.pkl','base5.pkl','cand3.pkl')]).sort_values('sell').reset_index(drop=True); y=V.sell.dt.year
for k in (.01,.02): print(f'all three, risk {k:.0%}, by year',{int(a):float(round(100*((1+k*x.R).prod()-1),1)) for a,x in V.groupby(y)})
