import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from world import *; from world import _years
def rep(n,x,k=1,yrs=False):
    for a,z in (('2012','2022'),('2023','2026-11-13')):
        s=x[a:z]*k; e=(1+s).cumprod(); y=(e.groupby(e.index.year).last()/e.groupby(e.index.year).last().shift().fillna(1)-1)*100; m=s.groupby(s.index.to_period('M')).sum(); m=m[m!=0]
        print(f"{n:26s}{a} a year {100*(e.iloc[-1]**(252/len(e))-1):5.1f} drop {100*(e/e.cummax()-1).min():6.1f} sharpe {s.mean()/s.std()*252**.5:.2f} losing",(m<0).groupby(m.index.year).sum().tolist(),y.round(0).astype(int).tolist())
if __name__=="__main__":
    R={p:(o,v) for p,o,v,_ in pd.read_pickle(S+'world.pkl')}
    q=histdata.load('GRXEUR',_years({'start':'2011-01-01','end':'2020-06-30'}),Path('data/ict/histdata'),0,(3000,50000)); q[q.index<'2020-06-13'].to_pickle(S+'GRXEUR.pkl'); _,o,_,_=one('GRXEUR')
    for f in o: t=o[f][1].r; print('DAX 2011-2020-06 clean',f,len(t),round(100*t.mean(),3),'t',round(t.mean()/t.std()*len(t)**.5,2))
    ser=lambda p,f,scale=True:(R[p][0][f][0]*((.01/R[p][1]).clip(upper=2) if scale else 1)).fillna(0)
    for lab,ps,fs in (('US100 dips',['NSXUSD'],['bounce','down3']),('US100 mom',['NSXUSD'],['mom']),('US100 all 3',['NSXUSD'],['bounce','down3','mom']),('US100+US500 all 3',['NSXUSD','SPXUSD'],['bounce','down3','mom'])):
        for sc in (False,True):
            w={'bounce':.5,'down3':.5,'mom':1.}; x=pd.DataFrame({(p,f):ser(p,f,sc)*w[f]/len(ps) for p in ps for f in fs}).fillna(0).sum(axis=1); rep(lab+(' vol' if sc else ''),x)
    u=x
    d=x['2012':'2022']; 
    for k in (1.5,2,2.5,3): rep(f'last, leverage {k}',x,k)
