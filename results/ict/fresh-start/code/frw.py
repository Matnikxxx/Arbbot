import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); import fresh; from fresh import *
def world(seed,price,vol,days_=520):
    rng=np.random.default_rng(seed); idx=pd.date_range('2015-01-04 17:00',periods=days_*1440*7//5,freq='1min',tz='America/New_York'); m=idx.hour*60+idx.minute; idx=idx[((idx.weekday<4)|((idx.weekday==4)&(m<1020))|((idx.weekday==6)&(m>=1080)))&((m<1020)|(m>=1080))]; rows=[]; q=0.
    for a in range(0,len(idx),20000):
        z=q+np.cumsum(rng.standard_normal((min(20000,len(idx)-a),200)),axis=None).reshape(-1,200); q=z[-1,-1]; rows.append(np.c_[z.max(1),z.min(1),z[:,-1]])
    p=np.vstack(rows)*vol/(200*1440)**.5; p=price*np.exp(p); o=np.r_[price,p[:-1,2]]; return pd.DataFrame({'open':o,'high':np.maximum(o,p[:,0]),'low':np.minimum(o,p[:,1]),'close':p[:,2]},index=idx.tz_convert('UTC'))
IX['NSXUSD']=(*IX['NSXUSD'][:3],0.,IX['NSXUSD'][4]); g,x=[],[]
for sd in range(6):
    fresh.raw=lambda p,pr,sd=sd: world(sd,15000. if p=='NSXUSD' else .85,.012 if p=='NSXUSD' else .006)
    a=gaps('NSXUSD'); g.append(a.assign(sd=sd)); b=cross('EURGBP'); x.append(b.assign(sd=sd))
G,X=pd.concat(g),pd.concat(x); 
for n,d,by,add in (('gap',G,['part','sm'],0),('cross',X,['sm','tm'],2e-4)):
    d=d.assign(e=d.R if not add else d.R*(d.r+add)/d.r.where(d.r!=0))   # the cross cost is added back
    for k,v in d.groupby(by): u=v.groupby(['sd',v.date.dt.to_period('W')]).e.sum(); print(n,k,len(v),'avg R',round(v.e.mean(),4),'by-week t',round(u.sum()/(u**2).sum()**.5,2))
