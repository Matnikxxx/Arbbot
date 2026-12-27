import contextlib,io,sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad')
with contextlib.redirect_stdout(io.StringIO()): from mid2 import *; from rr3 import flush
k=('NSXUSD',1,'10d low','up200',2,.75,2); U=T[k]; fl=flush.rename(columns={'in':'date','out':'sold'}); fl=fl.assign(r=fl.r*.01); J=[x[6] for x in pd.read_pickle(S+'hw.pkl') if x[:6]==('USDJPY',1,'4 down','any','tp.5',3)][0]
show('US100 low + gold flush',pd.concat([U,fl])); show('US100 low + gold flush + USDJPY four down',pd.concat([U,fl,J]))
for c in (2,3): x=U.assign(r=U.r-2e-4*(c-1)); print('US100 costs x',c,F(x[x.sold<'2022']),'|',F(x[x.sold>='2022']))
# random uptrend days, same exits, walked on minutes
q=pd.read_pickle(S+'NSXUSD.pkl'); ny=q.index.tz_convert('America/New_York').tz_localize(None); stamp=ny.as_unit('ns').asi8; st_=(b.index+pd.Timedelta(minutes=570)).as_unit('ns').asi8; at=np.searchsorted(stamp,st_); O,H,L=(q[c].to_numpy() for c in('open','high','low')); wd=np.asarray(ny.hour*60+ny.minute); live=~((wd>=1000)&(wd<1200)); A_=atr.to_numpy(); n=len(b); r=np.full(n,np.nan); e=np.zeros(n,int); chk={}
for i in np.flatnonzero(up[:n-12]):
    a,z=at[i+1],at[i+3]; en=O[a]; sl,tp=en-2*A_[i],en+.75*A_[i]; px,j=O[z],z
    for m in range(a,z):
        if live[m] and L[m]<=sl: px,j=min(sl,O[m]),m; break
        if live[m] and H[m]>tp: px,j=(tp if m==a else max(tp,O[m])),m; break
    r[i]=px/en-1-2e-4-.06*(stamp[j]-stamp[a])/(1440*60e9)/365; e[i]=np.searchsorted(st_,stamp[j],side='right')-1; chk[b.index[i+1]]=r[i]
d=np.array([chk[t]-v for t,v in zip(U.date,U.r)]); print('separate walk of',len(U),'trades, largest difference %',round(100*np.abs(d).max(),4))
for a,z in (('2011','2022'),('2022','2027')):
    pool=np.flatnonzero(up&np.isfinite(r)&np.asarray((b.index>=a)&(b.index<z))); u=U[(U.sold>=a)&(U.sold<z)]; W=[]
    for _ in range(3000): x=r[rng.choice(pool,len(u),False)]; W.append((100*(x>0).mean(),100*x.mean()))
    W=np.array(W); print(a,'random uptrend days win',W[:,0].mean().round(1),'avg',W[:,1].mean().round(3),'| rule beats',round(100*np.mean(W[:,1]<100*u.r.mean()),1),'%')
print(U[U.sold>='2026'].assign(r=lambda q:(100*q.r).round(2)).to_string(index=False))
