# cross code on 24 new random prices, cost and financing both removed: must be zero
import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); exec(open('/tmp/claude-0/s/444826703270/scratchpad/frw.py').read().split("IX['NSXUSD']=")[0])
t=open('/tmp/claude-0/s/444826703270/scratchpad/fresh.py').read(); c=t[t.index('def cross'):t.index('def st(')]; assert c.count('-cost-.02*')==1; exec(c.replace('-cost-.02*','-0*'))
def go(sd): globals()['raw']=lambda p,pr: world(sd,.85,.006); return cross('EURGBP').assign(sd=sd)
if __name__=="__main__":
    with ProcessPoolExecutor(4) as ex: X=pd.concat(ex.map(go,range(100,124)))
    for k,v in X.groupby(['sm','tm']): u=v.groupby('sd').R.sum(); print(k,len(v),'avg R',round(v.R.mean(),4),'t by random world',round(u.mean()/u.std()*len(u)**.5,2))
