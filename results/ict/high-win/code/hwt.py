import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from hw import *
L=pd.read_pickle(S+'hw.pkl'); D=pd.read_pickle(S+'hw_dev.pkl'); T={x[:6]:x[6] for x in L}
def st(t): return f"n {len(t):3d} win {100*(t.r>0).mean():3.0f} avg {100*t.r.mean():+.2f}% t {t.r.mean()/t.r.std()*len(t)**.5:+.2f} worst {100*t.r.min():+.1f}% total {100*t.r.sum():+.1f}%" if len(t)>1 else f'n {len(t)}'
new=lambda t:t[t.sold>='2022']; pm=lambda t:t.groupby(t.sold.dt.to_period('M')).r.sum()
g=D[(D.win>=75)&(D.t>=2)]; z=[(k:=tuple(r[:6]),new(T[tuple(r[:6])])) for r in g.values.tolist()]; q=[(k,t) for k,t in z if len(t)>=5]
print('all chosen on old data:',len(q),'profitable new %',round(100*np.mean([t.r.sum()>0 for _,t in q])),'median new win',round(np.median([100*(t.r>0).mean() for _,t in q])),'win>=75 %',round(100*np.mean([(t.r>0).mean()>=.75 for _,t in q])))
print('by market profitable:',{m:(len(v),round(100*np.mean(v))) for m in sorted({k[:2] for k,_ in q}) for v in [[t.r.sum()>0 for k,t in q if k[:2]==m]]})
print('\nFROZEN and its sisters'); 
for p in ('NSXUSD','SPXUSD'):
    for ex in X:
        for s in (0,3): t=T[(p,1,'10d low+ibs<.2','up200',ex,s)]; print(p,ex,s,'| old',st(t[t.sold<'2022']),'| new',st(new(t)))
t=T[('NSXUSD',1,'10d low+ibs<.2','up200','tp.5',0)]; y=t.groupby(t.sold.dt.year).r.agg(['size',lambda v:round(100*(v>0).mean()),lambda v:round(100*v.sum(),2)]); m=pm(t); y['losing']=(m<0).groupby(m.index.year).sum(); print(y.to_string()); print(new(t).assign(r=lambda d:(100*d.r).round(2)).to_string())
b=days('NSXUSD'); s,f,rsi,atr=sigs(b); rng=np.random.default_rng(0); up=f['up200'].to_numpy()
for a,z in (('2012','2021'),('2022','2026')):
    k=np.flatnonzero(up&np.asarray((b.index>=a)&(b.index<str(int(z)+1)))); n=len(t[(t.sold>=a)&(t.sold<str(int(z)+1))]); W=[]
    for _ in range(300):
        sg=pd.Series(False,b.index); sg.iloc[rng.choice(k,n,False)]=True; r=tr(b,sg,'tp.5',rsi,atr,2e-4,.06,0).r; W.append((100*(r>0).mean(),100*r.mean()))
    W=np.array(W); print(a,z,'random uptrend days, same exit: win',W[:,0].mean().round(1),'avg',W[:,1].mean().round(3),'95th pct avg',np.percentile(W[:,1],95).round(3))
