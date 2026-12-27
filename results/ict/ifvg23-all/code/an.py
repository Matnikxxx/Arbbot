import pandas as pd,numpy as np
S='/tmp/claude-0/s/444826703270/scratchpad/'; K=['tfs','until','sweep','bias','ex','per']; X=[]
for n in('T1','T2','T3'):
    a=pd.read_pickle(S+f'all_{n}.pkl'); d=pd.read_pickle(S+f'grid_{n}.pkl'); k=[c for c in ('tfs','until','sweep','tap','A','stack','strong','pos','bias','ex','per') if c in a]
    for c in k: a[c]=a[c].astype(str); d[c]=d[c].astype(str)
    m=a.merge(d[k+['n','avg','t','win','losem','perwk']],on=k,how='left',suffixes=('','_old')); m['fam']=n
    daily=m.bias.str.contains('sma200|dhalf|drsi|dd1|dd2'); m['daily']=daily; m['top']=daily|m.bias.str.contains('ema')|((m.get('tap','0')=='1')); X.append(m)
A=pd.concat(X,ignore_index=True); print(len(A),'with daily bias',A.daily.sum(),'any higher-timeframe filter',A.top.sum())
N=A[A.n>=20]; print('profit 2023-26 %',round(100*(N.avg>0).mean(),1),'t>1.65 %',round(100*(N.t>1.65).mean(),1), 'both old t>1.65 and new t>1.65',((N.t_old>1.65)&(N.t>1.65)).sum(),'old t>1.65',(N.t_old>1.65).sum())
g=N[N.t_old>1.65]; print('old good: profitable later %',round(100*(g.avg>0).mean(),1)); g=N[N.t_old>2.5]; print('old t>2.5',len(g),'profitable later %',round(100*(g.avg>0).mean(),1),'later t>1.65',(g.t>1.65).sum())
c=A[(A.lose26<=2)&(A.win26>=50)&(A.sum26>0)&(A.n26>=45)]; print('\nmeets ALL in 2026 (<=2 losing, 50% wins, weekly, profit):',len(c), 'distinct results',len(c.drop_duplicates(['n26','sum26'])))
c2=c[c.avg>0]; print('and profitable 2023-26',len(c2),'and win>=50 2023-26',(c2.win>=50).sum(),'and old data profitable',((c2.win>=50)&(c2.avg_old>0)).sum(), 'old t>1.65',((c2.win>=50)&(c2.t_old>1.65)).sum())
print('<=2 losing, profit, >=45 trades, any win rate:',len(A[(A.lose26<=2)&(A.sum26>0)&(A.n26>=45)]))
print('<=2 losing every year 2023-26:',((A[['lose26','lose2023','lose2024','lose2025']].max(axis=1)<=2)&(A.n>=180)).sum())
pd.set_option('display.width',300,'display.max_columns',40); s=['fam','tfs','until','sweep','bias','ex','per','n','avg','t','win','lose2023','lose2024','lose2025','lose26','n26','win26','sum26','avg_old','t_old','win_old','losem']
print(c.sort_values('t',ascending=False)[s].head(12).round(2).to_string(index=False))
z=N[(N.t_old>1.65)&(N.t>1.65)&(N.n>=180)]; print('\npassed both, weekly',len(z)); print(z.sort_values('lose26')[s].head(12).round(2).to_string(index=False))
