import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from us3 import *
R={p:(o,v) for p,o,v,_ in pd.read_pickle(S+'world.pkl')}; o,v=R['NSXUSD']; sc=(.01/v).clip(upper=2); W={'bounce':.5,'down3':.5,'mom':1.}
def acct(cost=0): 
    x=0
    for f,w in W.items():
        t=o[f][1]; c=t.groupby('t').size().reindex(v.index).fillna(0)*cost*(1 if f=='mom' else 2); x=x+(o[f][0]-c)*sc*w
    return x.fillna(0)
x=acct(); print('scale: median',round(sc.median(),2),'max',round(sc.max(),2),'2026 median',round(sc['2026':].median(),2))
for k in (1,1.5,2,2.5): rep(f'leverage {k}',x,k)
y=acct(1e-4); rep('leverage 2, costs doubled',y,2)
for f in W: rep('2x without '+f,(x-(o[f][0]*sc*W[f]).fillna(0)),2)
T=pd.concat([t.assign(f=f) for f,(_,t) in o.items()]); 
for a,z in (('2012','2023'),('2023','2027'),('2026','2027')): q=T[(T.t>=a)&(T.t<z)]; s=x[a:str(int(z)-1)]; w=s.groupby(s.index.to_period('W')).sum(); w=w[w!=0]; print(a,'trades',len(q),'a week',round(len(q)/max(1,s.index.to_period('W').nunique()),1),'win trades',round(100*(q.r>0).mean()),q.groupby('f').r.apply(lambda r:round(100*(r>0).mean())).to_dict(),'winning weeks',round(100*(w>0).mean()),'corr dips/mom',round((o['bounce'][0]+o['down3'][0])[a:].corr(o['mom'][0][a:]),2))
m=(x['2023':]*2).groupby(x['2023':].index.to_period('M')).sum()*100; print({str(k):round(q,1) for k,q in m.items()}); print('worst day 2x',round(200*x.min(),1),x.idxmin().date(),'since 2023',round(200*x['2023':].min(),1))
# next years by resampling whole months of 2012-2026 at 2x
al=(x['2012':]*2); mo_=al.groupby(al.index.to_period('M')).sum().to_numpy(); rng=np.random.default_rng(0); st=rng.integers(0,len(mo_)-3,(20000,4)); yr=np.concatenate([mo_[st+i] for i in range(3)],axis=1); g=np.prod(1+yr,axis=1)-1; l=(yr<0).sum(1); print('resampled year at 2x: median',round(100*np.median(g)),'chance >=25%',round(np.mean(g>=.25),2),'chance of a losing year',round(np.mean(g<0),2),'losing months median',np.median(l),'<=3',round(np.mean(l<=3),2))
b=pd.read_pickle(S+'NSXUSD.pkl').close.resample('D').last().dropna(); r=b.pct_change(); z=x.reindex(r.index.tz_localize(None)).fillna(0); print('t of the whole account 2012-22',round(x['2012':'2022'].mean()/x['2012':'2022'].std()*len(x['2012':'2022'])**.5,2),'2023+',round(x['2023':].mean()/x['2023':].std()*len(x['2023':])**.5,2),'corr with US100',round(np.corrcoef(z['2012':],r['2012':])[0,1],2))
