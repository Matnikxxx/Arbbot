# the same code on random prices, no costs: must be about zero
import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); exec(open('/tmp/claude-0/s/444826703270/scratchpad/frw.py').read().split("IX['NSXUSD']=")[0]); import ver3
def go(sd):
    p=f'rwz{sd}'; f=Path(S+p+'.pkl'); world(sd,.85,.006,900).to_pickle(f); out=[(sd,fr,x.R.sum(),len(x),(x.R>0).sum()) for fr in (1.,.75) for x in [ver3.rep3(p,fr,cost=0.)]]; f.unlink(); ver3.Q.clear(); return out
if __name__=="__main__":
    with ProcessPoolExecutor(4) as ex: A=pd.DataFrame([y for r in ex.map(go,range(300,340)) for y in r],columns='sd fr s n w'.split())
    for fr,g in A.groupby('fr'): print('limit',fr,'trades',g.n.sum(),'win',round(g.w.sum()/g.n.sum(),3),'avg R (only financing charged)',round(g.s.sum()/g.n.sum(),4),'t',round(g.s.mean()/g.s.std()*len(g)**.5,2))
