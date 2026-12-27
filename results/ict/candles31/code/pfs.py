# the yearly account, rule fixed before reading: per year take the 10 highest clustered-t patterns learned before it (max 2 a trigger, Jaccard of facts < .67)
import pandas as pd,numpy as np; S='/tmp/claude-0/s/444826703270/scratchpad/'
def pick(k,n=10):
    ch=[]
    for z in k.sort_values('t',ascending=False).itertuples():
        f=set(z.facts.split('|'))|{z.trigger}
        if sum(c.trigger==z.trigger for c in ch)>=2 or any(len(f&g)/len(f|g)>=.67 for g in [set(c.facts.split('|'))|{c.trigger} for c in ch]): continue
        ch.append(z)
        if len(ch)==n: break
    return ch
if __name__=="__main__":
    for nl in (0,1):
        A=pd.read_pickle(S+f'wfs_{nl}.pkl'); k=A[(A.win>=.52)&(A.h1>0)&(A.h2>0)&(A.recent>0)]
        for name,gs in (('any',list(A.group.unique())),('us100',['us100']),('gold',['gold']),('fx',['fx']),('pooled',['index','fx','fxgold','all'])):
            T=[]
            for L in (2022,2023,2024,2025):
                for z in pick(k[(k.L==L)&k.group.isin(gs)]): T+=[(z.trigger,z.facts,L+1,*x) for x in z.trades]
            T=pd.DataFrame(T,columns='trigger facts y p t side r dur'.split()); m=T.groupby(pd.to_datetime(T.t).dt.to_period('M')).r.sum()
            print('REAL' if nl==0 else 'LUCK',name,len(T),'avg',round(T.r.mean(),3),'win',round(100*(T.r>0).mean(),1),'R by year',T.groupby('y').r.sum().round(0).to_dict(),'losing months',(m<0).groupby(m.index.year).sum().to_dict())
