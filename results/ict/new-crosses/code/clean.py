import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); sys.path.insert(0,'/home/user/Arbbot'); from pathlib import Path; from arbbot.ict import histdata; from ver3 import *; import ver10
Y={p:sorted(int(f.stem) for f in Path('data/ict/histdata/'+p).glob('20??.zip') if int(f.stem)<2011) for p in 'USDJPY AUDUSD EURGBP AUDCAD NZDCAD'.split()}
for p,y in Y.items():
    q=histdata.load(p,y,Path('data/ict/histdata'),0,(0,1e6)); q.to_pickle(S+p+'old.pkl'); d=days(p+'old'); m=q.index.tz_convert('America/New_York'); print(p,y[0],y[-1],'bars',len(q),'full days',len(d),'by year',d.groupby(d.index.year).size().to_dict(),'largest daily close move %',round(100*d.c.pct_change().abs().max(),1))
def st(l,x):
    r=x.R.to_numpy(); w=r>0; t=pd.to_datetime(x.sell); s=S_(r,t.to_numpy().astype('datetime64[m]').astype(int)); print(f'{l:34s} n {len(r):4d} win {100*w.mean():.1f} avg {r.mean():+.3f} t {s[3]:+.2f} loss {s[4]:.1f} by year',x.groupby(t.dt.year).R.sum().round(1).to_dict())
g=np.random.default_rng(7)
def rnd(x,e,k):
    s=np.concatenate([g.choice(e[(e[k]==a).all(axis=1)].R.to_numpy(),(20000,n)) for a,n in ((list(a),n) for a,n in x.groupby(k).size().items())],1); print('   random days: win',round(100*(s>0).mean(),1),'avg',round(s.mean(),3),'| as good: avg',(s.mean(1)>=x.R.mean()).mean(),'win',((s>0).mean(1)>=(x.R>0).mean()).mean())
P2=('AUDCADold','NZDCADold','EURGBPold')
print('\nCARD 39 (number 2)')
for c in (2e-4,4e-4): V=pd.concat([rep3(p,.5,cost=c,vote=3) for p in P2]); st(f'cost {c:.2%}',V); [st('  '+p,V[V.p==p]) for p in P2]; rnd(V,pd.concat([rep3(p,.5,cost=c,every=True,rule=False) for p in P2]),['p','side'])
print('\nCARD 41 (number 4)')
fix=lambda x:x.assign(sell=(x.sell*60).astype('datetime64[s]')); D4=(('USDJPYold',1),('AUDUSDold',-1))
for c in (1.5e-4,3e-4): V=fix(pd.concat([ver10.run10(p,s,cost=c,fin=.02) for p,s in D4])); st(f'cost {c:.3%}',V); [st('  '+p,V[V.p==p]) for p,_ in D4]; rnd(V,fix(pd.concat([ver10.run10(p,s,cost=c,fin=.02,every=True) for p,s in D4])),['p','side'])
st('mirror (sell the dollar)',fix(pd.concat([ver10.run10(p,-s,cost=1.5e-4,fin=.02) for p,s in D4])))
