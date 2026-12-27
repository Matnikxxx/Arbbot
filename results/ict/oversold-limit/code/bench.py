import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from two import *
V=pd.read_pickle(S+'cand2.pkl'); g=np.random.default_rng(3); P={}
for p in IDX:                                                             # same limit order and exits after every day, not only signal days
    b,q,mins,live,now,nxt,end=frame(p); O,H,L=(q[k].to_numpy(float) for k in('open','high','low')); B,F,A=base(b); r,e,fi=outs(O,H,L,live,mins,now,nxt,end,b.c.to_numpy(float),A,2.5,9.,-5,.5,2e-4,.06,np.ones(len(b),bool)); P[p]=pd.Series(r,b.index).dropna()
for l,a,z in (('2011-2021','2011','2021'),('2022-2026','2022','2026')):
    W=[P[p][a:z].to_numpy() for p in IDX]; v=V[(V.sig>=a)&(V.sig<str(int(z)+1))]; n=[(v.p==p).sum() for p in IDX]; sim=np.concatenate([g.choice(w,(20000,k)) for w,k in zip(W,n)],1); print(l,'any day: trades',sum(map(len,W)),'win',round(100*np.concatenate(W).__gt__(0).mean(),1),'avg R',round(np.concatenate(W).mean(),3),'| rule',round(100*(v.R>0).mean(),1),round(v.R.mean(),3),'| random picks as good:',(sim.mean(1)>=v.R.mean()).mean(),'win',((sim>0).mean(1)>=(v.R>0).mean()).mean())
V=V.sort_values('sell'); V['y']=V.sell.dt.year
for risk in (.01,.02):
    s=V[V.y>=2022]; eq=(1+risk*s.R).cumprod(); print(f'risk {risk:.0%} a trade: by year',{y:round(100*((1+risk*x.R).prod()-1),1) for y,x in s.groupby('y')},'worst closed drop',round(100*(eq/eq.cummax().clip(lower=1)-1).min(),1)); s=V; eq=(1+risk*s.R).cumprod(); print('   since 2011 worst',round(100*(eq/eq.cummax().clip(lower=1)-1).min(),1),'avg year',round(100*(eq.iloc[-1]**(1/15.1)-1),1))
print('stop distance % of price',(V.risk/V.en*100).describe().round(2).to_dict()); print('hold days',((V.sell-V.buy).dt.total_seconds()/86400).describe().round(2).to_dict(),'open together',sum((V.buy<x.sell)&(V.sell>x.buy)&(V.p!=x.p)).__class__ if 0 else '')
m=V[V.y>=2022]; mo_=m.groupby([m.buy.dt.year,m.buy.dt.month]).size(); print('months with 2+ entries',(mo_>=2).groupby(level=0).sum().to_dict(),'with any',(mo_>0).groupby(level=0).sum().to_dict()); w=m.groupby('y').R.agg(lambda r:-r[r<=0].mean()/r[r>0].mean()); print('loss in wins by year',w.round(2).to_dict())
