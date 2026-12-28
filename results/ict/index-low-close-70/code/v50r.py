import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); exec(open('/tmp/claude-0/s/444826703270/scratchpad/frw.py').read().split("IX['NSXUSD']=")[0]); import v50 as v12,two
from arbbot.ict import ifvg
def go(sd):
    p=f'rwz{sd}'; q=world(sd,15000.,.012,900); f=Path(S+p+'.pkl'); q.to_pickle(f); import g85,v46; v46.IDX=v12.IDX=g85.IDX=two.IDX=(p,); two.days=lambda _:ifvg.cash_days(q); x=v12.rn2(p,sm=1.5,cost=0.,fin=0.); f.unlink(); v12.FR.clear(); return len(x),x.R.sum(),(x.R>0).sum()
if __name__=="__main__":
    with ProcessPoolExecutor(3) as ex: X=np.array(list(ex.map(go,range(700,736))))
    print('random prices: trades',int(X[:,0].sum()),'win',round(X[:,2].sum()/X[:,0].sum(),3),'avg R',round(X[:,1].sum()/X[:,0].sum(),4),'t',round(X[:,1].mean()/X[:,1].std()*36**.5,2))
