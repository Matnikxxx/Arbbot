import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); import mom; from mom import *; import two,day4; from pathlib import Path; from arbbot.ict import ifvg
V={'base':{},'mirror sell':dict(side=-1),'now':dict(ent=0.),'stop 9':dict(sm=9.),'now stop 9':dict(ent=0.,sm=9.),'every bar':dict(every=True),'every now':dict(every=True,ent=0.,sm=9.),'shuffled':dict(roll=61)}
def world2(sd,n=1100,K=20):                                     # plain walk, no drift, constant size, 20 steps a minute, same sessions as `world`
    exec(open(S+'frw.py').read().split("IX['NSXUSD']=")[0],globals()); q=world(sd,15000.,.012,n); g=np.random.default_rng(sd+5); x=np.cumsum(g.normal(0,.012/(1380*K)**.5,len(q)*K)); P=15000*np.exp(x).reshape(-1,K); o=np.r_[15000.,P[:-1,-1]]
    return pd.DataFrame({'open':o,'high':np.maximum(o,P.max(1)),'low':np.minimum(o,P.min(1)),'close':P[:,-1]},index=q.index)
def go(a):
    w,sd=a; exec(open(S+'frw.py').read().split("IX['NSXUSD']=")[0],globals()); q=world(sd,15000.,.012,1100) if w=='world' else world2(sd); f=f'rwd{w}{sd}'; q.to_pickle(S+f+'.pkl'); two.IDX=day4.IDX=(f,); two.days=lambda p:ifvg.cash_days(q); mom.PP.clear(); mom.PP[f]=prep(f,15); o={k:tr(ps=[f],cm=0,**v).R.to_numpy() for k,v in V.items()}; Path(S+f+'.pkl').unlink()
    r=np.log(q.close).diff().to_numpy()[1:]; h=q.close.to_numpy()[::240]; h=np.diff(np.log(h)); return w,o,np.corrcoef(h[1:],h[:-1])[0,1],np.corrcoef(r[1:],r[:-1])[0,1],r.mean()*1e6
if __name__=="__main__":
    with ProcessPoolExecutor(4) as ex: R=list(ex.map(go,[(w,s) for w in ('world','plain') for s in range(950,960)]))
    for w in ('world','plain'):
        q=[x for x in R if x[0]==w]; print(w,'4h corr',round(np.mean([x[2] for x in q]),4),'1m corr',round(np.mean([x[3] for x in q]),4),'drift',round(np.mean([x[4] for x in q]),3))
        for k in V: r=np.concatenate([x[1][k] for x in q]); print('  ',k,len(r),round(100*(r>0).mean(),1),round(r.mean(),4),'t',round(r.mean()/r.std()*len(r)**.5,2))
