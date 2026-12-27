# step 1: card 39's rule unchanged on crosses never read before; prints 2011-2021 only
import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from ver3 import *; from fresh import raw
N1='EURCAD EURAUD CADCHF GBPCAD GBPAUD AUDCHF NZDCHF EURNZD GBPNZD'.split(); N2='CADJPY AUDJPY NZDJPY NZDUSD'.split(); N3='XAGUSD WTIUSD'.split()
def go(p):
    if not Path(S+p+'.pkl').exists(): raw(p,(0,1e6))
    c=5e-4 if p in N3 else 2e-4; return p,rep3(p,.5,cost=c,vote=3),rep3(p,.5,cost=c,every=True,rule=False)
def st(x):
    r=x.R.to_numpy(); w=r>0; y=x.groupby(x.sell.dt.year).R.sum(); s=S_(r,x.sell.to_numpy().astype('datetime64[m]').astype(int)); return f'n {len(r):4d} win {100*w.mean():.1f} avg {r.mean():+.3f} t {s[3]:+.2f} loss {s[4]:.1f} up {(y>0).sum()}/{len(y)}'
if __name__=="__main__":
    ps=sys.argv[1:] or [p for p in N1+N2+N3]
    with ProcessPoolExecutor(3) as ex: R=list(ex.map(go,ps))
    pd.to_pickle({p:(a,b) for p,a,b in R},S+'newx.pkl')
    for p,a,b in R: o,e=a[a.sell<'2022'],b[b.sell<'2022']; print(f'{p} {st(o)} | any day win {100*(e.R>0).mean():.1f} avg {e.R.mean():+.3f}')
    for l,g in (('main group',N1),('yen and NZDUSD',N2),('silver, oil',N3)):
        x=[a for p,a,b in R if p in g]
        if x: x=pd.concat(x); print(l,st(x[x.sell<'2022']))
