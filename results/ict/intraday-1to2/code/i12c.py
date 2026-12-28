import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from i12 import *
def rp(a):
    sd,st=a; g=np.random.default_rng(sd); n=20000; x0=1e6; O=[]
    for _ in range(0,n,2000): x=(x0+np.cumsum(g.normal(0,st**-.5,2000*st))).reshape(2000,st); x0=x[-1,-1]; O.append(np.c_[x[:,0],x.max(1),x.min(1),x[:,-1]])
    o,h,l,c=np.concatenate(O).T; o,h,l,c=(v.copy() for v in (o,h,l,c)); a_=pd.Series(h-l).rolling(14).mean().to_numpy(); s=pd.Series(c).diff().to_numpy()<0
    return [eng(o,h,l,c,a_,np.arange(float(n)),s,lim,1.,rr,48,0.,0.)[0].mean() for lim,rr in ((0.,2.),(.5,2.),(0.,3.))]
if __name__=="__main__":
    for st in (60,600,3000):
        with ProcessPoolExecutor(3) as ex: X=np.array(list(ex.map(rp,[(s,st) for s in range(60)])))
        print(st,'steps a bar: avg R market 1:2, limit 1:2, market 1:3',X.mean(0).round(4),'standard error',(X.std(0)/60**.5).round(4),flush=True)
