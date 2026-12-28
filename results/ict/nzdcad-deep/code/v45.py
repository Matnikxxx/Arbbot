import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from nzc import *; import two; from arbbot.ict import histdata
from pathlib import Path
def ld(p,a,b): return histdata.load(p,[y for y in range(a,b) if Path(f'data/ict/histdata/{p}/{y}.zip').exists()],Path('data/ict/histdata'),0,(0,1e6))
def syn(a,b):
    x,y=ld('NZDUSD',a,b),ld('USDCAD',a,b); i=x.index.union(y.index); i=i[(i>=max(x.index[0],y.index[0]))]
    f=lambda q:q.reindex(i)[['open','close']].assign(k=q.close.reindex(i).ffill(limit=15)); u,v=f(x),f(y)
    o=u.open.fillna(u.k)*v.open.fillna(v.k); c=u.k*v.k; r=pd.DataFrame({'open':o,'high':np.maximum(o,c),'low':np.minimum(o,c),'close':c}).dropna(); return r.assign(volume=0,spread=0.)
def put(n,q): q.to_pickle(S+n+'.pkl'); return n
R=dict(sg='10low',ent=1.,sm=2.,T=-5)
def st(l,x):
    r=x.R.to_numpy(); w=r>0; s=S_(r,x.sell.to_numpy()); y=(x.sell*60).astype('datetime64[s]').dt.year; print(f'{l:26s} n {len(r)} win {100*w.mean():.1f} avg {r.mean():+.3f} t {s[3]:+.2f} loss {s[4]:.2f}',x.groupby(y).R.agg(['count','sum']).round(2).T.to_dict('list') if len(r)<300 else '',y.min(),y.max())
if __name__=="__main__":
    a=put('NZCsynA',syn(2005,2012)); chk=put('NZCsynB',syn(2012,2017)); g=np.random.default_rng(45)
    d=days(a); print('built days by year',d.groupby(d.index.year).size().to_dict(),'largest move %',round(100*d.c.pct_change().abs().max(),1))
    m=days('NZDCAD')[['h','l','c']].join(days(chk)[['h','l','c']],rsuffix='s',how='inner'); print('built vs real 2012-16: close corr of moves',round(m.c.pct_change().corr(m.cs.pct_change()),3),'range ratio',round(((m.hs-m.ls)/(m.h-m.l)).mean(),3))
    st('real 2012-16',(x:=rn('NZDCAD',**R))[(x.sig>='2012-11-01')&(x.sig<'2016-12-15')]); st('built 2012-16',(x:=rn(chk,**R))[(x.sig>='2012-11-01')&(x.sig<'2016-12-15')])
    A=rn(a,**R); A=A[A.sig<'2011-01-01']; O=rn('NZDCADold',**R); first=pd.Timestamp(days('NZDCADold').index[0]); cut=max(first,pd.Timestamp('2008-01-01')); 
    print('\nreal file starts',first.date()); print('CLEAN TEST'); st('built, all before 2011',A); st('  buys',A[A.side==1]); st('  sells',A[A.side==-1]); st('real file 2008-10',O); 
    T=pd.concat([A[A.sig<(O.sig.min() if len(O) else cut)],O]); st('locked test: built then real',T)
    E_=rn(a,ent=1.,sm=2.,T=-5,every=True); E_=E_[E_.sig<'2011-01-01']; s=g.choice(E_.R.to_numpy(),(20000,len(T))); v=T.R; st('any day',E_); print('random as good: avg',(s.mean(1)>=v.mean()).mean(),'win',((s>0).mean(1)>=(v>0).mean()).mean(),'both',((s.mean(1)>=v.mean())&((s>0).mean(1)>=(v>0).mean())).mean())
    for l,k in (('cost x2',dict(cost=4e-4)),('stop 1.5',dict(sm=1.5)),('stop 3',dict(sm=3.)),('limit .75',dict(ent=.75)),('vote3',dict(sg='vote3')),('20low',dict(sg='20low'))): x=rn(a,**{**R,**k}); st('built '+l,x[x.sig<'2011-01-01'])
