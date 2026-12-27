import sys; sys.path.insert(0,'/home/user/Arbbot')
exec(open('/tmp/claude-0/s/444826703270/scratchpad/b1.py').read().split('if __name__=="__main__":\n    for f,g')[0])
exec(open('/tmp/claude-0/s/444826703270/scratchpad/an.py').read().split("print(len(A)")[0])
R=dict(tfs=(15,30),until=720,sweep='',strong=0,pos=0,bias=('ema15',),ex='swing_20.0_1.0',per=2)
f=lambda r:f"n {len(r)} avg {r.mean():+.3f} t {r.mean()/r.std()*len(r)**.5:+.2f} win {100*(r>0).mean():.0f} notlosing {100*(r>-.3).mean():.0f}"
Q={}
for nm,fs in (('US100',('dev.pkl','sealed.pkl')),('US500',('SPXUSD_dev.pkl','SPXUSD_sealed.pkl')),('GOLD',('XAUUSD_dev.pkl','XAUUSD_sealed.pkl'))):
    G=pd.concat([load(x) for x in fs],ignore_index=True); q=ifvg.pick(G[mask(G,R)],R['ex'],2); Q[nm]=q
    i=G.set_index(['t','tf','side']); fee=np.array([1e-4*abs(i.close.get((t,tf,s)))/(i.close.get((t,tf,s))-i.ext.get((t,tf,s))) for t,tf,s in zip(q.t,q.tf,q.side)]); q['r2']=q.r-fee
    for a,b in (('2011','2022-12-31'),('2023','2026-12-31'),('2026','2026-12-31')):
        z=q[(q.date>=a)&(q.date<=b)]; print(nm,a,f(z.r),'| costs x2',f(z.r2),'| long',round(z.r[z.side>0].mean(),3),'short',round(z.r[z.side<0].mean(),3))
q=Q['US100']; y=q.groupby(q.date.dt.year).r.agg(['size','sum',lambda v:100*(v>0).mean()]); mo=q.groupby(q.date.dt.to_period('M')).r.sum(); y['losing']=(mo<0).groupby(mo.index.year).sum(); print(y.round(1).to_string()); print(mo['2025-01':].round(1).to_dict())
m=A[(A.fam=='T2')&(A.tfs=='(15, 30)')&A.ex.str.startswith('swing_20')&(A.n>=100)]; print('neighbours (15/30m, runner):',len(m),'profitable old %',100*(m.avg_old>0).mean(),'later %',100*(m.avg>0).mean(),'median later avg',m.avg.median(),'median 2026 losing',m.lose26.median())
T={'g':q.assign(sold=q.date)[['date','sold','r']]}; T|=ifvg.dips(ifvg.cash_days(pd.read_pickle(S+'NSXUSD.pkl')))
for w in ({'g':.005},{'g':.005,'bounce':.5,'down3':.5}):
    for a,b in (('2012-01-01','2022-12-31'),('2023-01-01','2026-11-13'),('2026-01-01','2026-11-13')): z=pd.concat([T[k] for k in w]); z=z[(z.date>=a)&(z.date<=b)]; print(w,a[:4],{k:(float(v) if not isinstance(v,dict) else v) for k,v in ifvg.describe(ifvg.account(T,w,a,b),a,b).items()},'win',round(100*(z.r>0).mean()))
