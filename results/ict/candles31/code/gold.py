import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from pf import pick,S; import pandas as pd,numpy as np
A=pd.read_pickle(S+'wfs_0.pkl'); k=A[(A.win>=.52)&(A.h1>0)&(A.h2>0)&(A.recent>0)&(A.group=='gold')]
base={}
for y in range(2023,2027):
    e=pd.read_pickle(S+f'evs/XAUUSD_{y}.pkl'); 
    for s in (1,-1): 
        for x in 'abc': base[y,s,x]=e.loc[e.side==s,x].mean()
def run(n,show=False):
    T=[]
    for L in (2022,2023,2024,2025):
        for z in pick(k[k.L==L],n):
            if show: print(L+1,z.trigger,z.mode,z.exit,z.facts,'| old',round(z.avg,2),'t',round(z.t,1),'| new',z.n_o,round(z.avg_o,2))
            T+=[(L+1,z.exit,*x) for x in z.trades]
    T=pd.DataFrame(T,columns='y x p t side r dur'.split()).dropna(); T['b']=[base[y,s,x] for y,s,x in zip(T.y,T.side,T.x)]; w=pd.to_datetime(T.t).dt.to_period('W')
    c=lambda v:(lambda g:round(g.sum()/(g**2).sum()**.5,2))(v.groupby(w).sum()); m=T.groupby(pd.to_datetime(T.t).dt.to_period('M')).r.sum()
    print(n,'trades',len(T),'avg',round(T.r.mean(),3),'win',round(100*(T.r>0).mean(),1),'week t',c(T.r),'| any gold entry same side',round(T.b.mean(),3),'excess t',c(T.r-T.b),'long share',round((T.side>0).mean(),2),'long',round(T.r[T.side>0].mean(),3),'short',round(T.r[T.side<0].mean(),3),'losing',(m<0).groupby(m.index.year).sum().to_dict())
run(10,True)
for n in (5,20,40): run(n)
