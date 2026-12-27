# the same code on random prices, no costs: must be about zero
import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); exec(open('/tmp/claude-0/s/444826703270/scratchpad/frw.py').read().split("IX['NSXUSD']=")[0]); import ver10
def go(sd):
    p=f'rwq{sd}'; f=Path(S+p+'.pkl'); world(sd,.85,.006,900).to_pickle(f); ver10.MK={p:(0.,0.)}; x=pd.concat([ver10.run10(p,s) for s in (1,-1)]); f.unlink(); ver10.fr.clear(); return len(x),x.R.sum(),(x.R>0).sum()
if __name__=="__main__":
    with ProcessPoolExecutor(4) as ex: X=np.array(list(ex.map(go,range(500,540))))
    print('random prices: trades',int(X[:,0].sum()),'win',round(X[:,2].sum()/X[:,0].sum(),3),'avg R',round(X[:,1].sum()/X[:,0].sum(),4),'t',round(X[:,1].mean()/X[:,1].std()*40**.5,2))
