import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from ver3 import *; import ver10
g=np.random.default_rng(7); fix=lambda x:x.assign(sell=(x.sell*60).astype('datetime64[s]')); P2=('AUDCADold','NZDCADold','EURGBPold'); D4=(('USDJPYold',1),('AUDUSDold',-1))
def st(l,x):
    r=x.R.to_numpy(); w=r>0; s=S_(r,pd.to_datetime(x.sell).to_numpy().astype('datetime64[m]').astype(int)); print(f'{l:22s} n {len(r):4d} win {100*w.mean():.1f} avg {r.mean():+.3f} t {s[3]:+.2f} worst {r.min():.2f}')
bad={}
for p in (*P2,'USDJPYold','AUDUSDold'):
    d=days(p); m=d.c.rolling(5,center=True,min_periods=3).median(); b=d.index[((d.h/m-1).abs()>.06)|((d.l/m-1).abs()>.06)|((d.h-d.l)<=.0005*d.c)]; bad[p]=b; print(p,'suspect days',len(b),[str(x.date()) for x in b[:12]])
def clean(x):                                                            # leave out trades whose signal is within 14 sessions (30 days) after a suspect day, or ten days before it
    return x[[not any(-15<=(s-b).days<=30 for b in bad[p]) for p,s in zip(x.p,x.sig)]]
for l,V,E in (('card 39',pd.concat([rep3(p,.5,vote=3) for p in P2]),pd.concat([rep3(p,.5,every=True,rule=False) for p in P2])),('card 41',fix(pd.concat([ver10.run10(p,s,cost=1.5e-4,fin=.02) for p,s in D4])),fix(pd.concat([ver10.run10(p,s,cost=1.5e-4,fin=.02,every=True) for p,s in D4])))):
    print(l); st('all trades',V); st('any day',E); V,E=clean(V),clean(E); st('without suspect days',V); st('any day, without',E); st('any day, R above -2',E[E.R>-2])
    E=E[E.R>-2]; s=np.concatenate([g.choice(E[(E.p==p)&(E.side==d)].R.to_numpy(),(20000,n)) for (p,d),n in V.groupby(['p','side']).size().items()],1); print('  random days as good: avg',(s.mean(1)>=V.R.mean()).mean(),'win',((s>0).mean(1)>=(V.R>0).mean()).mean(),'random avg',round(s.mean(),3),'win',round(100*(s>0).mean(),1))
