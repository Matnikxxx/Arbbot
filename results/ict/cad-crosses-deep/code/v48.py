import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from nzc import *
from pathlib import Path
R=dict(sg='vote3',f='against200',ent=1.,sm=1.5,T=-120); PS=('AUDCAD','NZDCAD')
if not Path(S+'AUCsynA.pkl').exists():
    x,y=(pd.concat([pd.read_pickle(S+p+'old.pkl'),pd.read_pickle(S+p+'.pkl').loc['2011':'2011-12-31']]) for p in ('AUDUSD','USDCAD')); x=x[~x.index.duplicated()]; y=y[~y.index.duplicated()]; i=x.index.union(y.index); i=i[i>=max(x.index[0],y.index[0])]
    f=lambda q:q.reindex(i)[['open','close']].assign(k=q.close.reindex(i).ffill(limit=15)); u,v=f(x),f(y); o=u.open.fillna(u.k)*v.open.fillna(v.k); c=u.k*v.k; pd.DataFrame({'open':o,'high':np.maximum(o,c),'low':np.minimum(o,c),'close':c}).dropna().assign(volume=0,spread=0.).to_pickle(S+'AUCsynA.pkl')
def st(l,x):
    r=x.R.to_numpy(); w=r>0; s=S_(r,x.sell.to_numpy()); y=(x.sell*60).astype('datetime64[s]').dt.year; print(f'{l:22s} n {len(r)} win {100*w.mean():.1f} avg {r.mean():+.3f} t {s[3]:+.2f} loss {s[4]:.2f}',x.groupby(y).R.sum().round(2).to_dict() if len(r)<400 else '')
d=days('AUCsynA'); print('AUDCAD built',d.index[0].date(),d.index[-1].date(),'largest move %',round(100*d.c.pct_change().abs().max(),1))
B=pd.concat([rn(p,**R) for p in PS]); P('known',B); [P(p,B[B.p==p]) for p in PS]
old=lambda **k:(lambda a:a[a.sig<'2011-01-01'])(pd.concat([rn(p,**{**R,**k}) for p in ('AUCsynA','NZCsynA')])); A=old(); print('TEST'); st('before 2011',A); [st('  '+p,A[A.p==p]) for p in ('AUCsynA','NZCsynA')]
E_=old(every=True); g=np.random.default_rng(48); s=g.choice(E_.R.to_numpy(),(20000,len(A))); st('any day',E_); print('random as good avg',(s.mean(1)>=A.R.mean()).mean(),'win',((s>0).mean(1)>=(A.R>0).mean()).mean())
for l,k in (('rsi<10',dict(sg='rsi<10')),('stop 2',dict(sm=2.)),('limit .75',dict(ent=.75)),('10 days',dict(T=-110))): st('old '+l,old(**k)); P('known '+l,pd.concat([rn(p,**{**R,**k}) for p in PS]))
two=pd.read_pickle(S+'base5.pkl'); mi=lambda x:x.to_numpy().astype('datetime64[m]').astype(int); two=two.assign(b=mi(two.buy),s=mi(two.sell)); ov=B.apply(lambda x:((two.p==x.p)&(two.b<x.sell)&(two.s>x.buy)).any(),axis=1); print('overlap with strategy 2',round(ov.mean(),2))
