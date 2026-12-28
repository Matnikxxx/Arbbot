import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from i12 import *
def rp(sd):
    g=np.random.default_rng(sd); x=np.cumsum(g.normal(0,1,(60000,60)).ravel()).reshape(60000,60)+1e6; o,h,l,c=x[:,0],x.max(1),x.min(1),x[:,-1]; a=pd.Series(h-l).rolling(14).mean().to_numpy(); s=pd.Series(c).diff().to_numpy()<0
    return [eng(o,h,l,c,a,np.arange(60000.),s,lim,1.,rr,48,0.,0.)[0].mean() for lim,rr in ((0.,2.),(.5,2.),(0.,3.))]
def rule(p,sg='rsi<10',f='against200',e_=(.5,2.,2.,48),kind='up',cost=2e-4):
    d=bars(p,240); z=d[['o','h','l','c']]; mi=pd.DataFrame({'o':-z.o,'h':-z.l,'l':-z.h,'c':-z.c}); s=L.signals(mi if kind=='up' else z)[sg]; c,rg=z.c,z.h-z.l; F={'any':c==c,'against200':c<c.rolling(200).mean(),'t200':c>c.rolling(200).mean()}; tm=d.end.to_numpy().astype('datetime64[m]').astype(np.int64)
    r,e=eng(*(z[k].to_numpy(float) for k in 'ohlc'),rg.rolling(14).mean().to_numpy(),tm/1440.,(s&F[f]).to_numpy(bool),*e_,cost,.06); t=tm[e]; o=[]
    for m in (t<C,t>=C): v=r[m]; w=v>0; o.append(f'n {len(v)} win {100*w.mean():.1f} avg {v.mean():+.3f} t {S_(v,t[m])[3]:+.2f} loss {-v[~w].mean()/v[w].mean():.2f}')
    return f'old {o[0]} | new {o[1]} R {np.histogram(t,YR,weights=r)[0][11:].round(1)}'
if __name__=="__main__":
    with ProcessPoolExecutor(4) as ex: X=np.array(list(ex.map(rp,range(100,140))))
    print('random prices, 40 paths: avg R',X.mean(0).round(4),'t',(X.mean(0)/X.std(0)*40**.5).round(2))
    print('base US100   ',rule('NSXUSD'))
    for l,k in (('US500',dict(p='SPXUSD')),('gold',dict(p='XAUUSD')),('rsi<5',dict(sg='rsi<5')),('rsi<20',dict(sg='rsi<20')),('vote3',dict(sg='vote3')),('10low',dict(sg='10low')),('no filter',dict(f='any')),('above 200',dict(f='t200')),('limit 0',dict(e_=(0.,2.,2.,48))),('limit .25',dict(e_=(.25,2.,2.,48))),('limit .75',dict(e_=(.75,2.,2.,48))),('limit 1',dict(e_=(1.,2.,2.,48))),('stop 1.5',dict(e_=(.5,1.5,2.,48))),('stop 2.5',dict(e_=(.5,2.5,2.,48))),('1:3',dict(e_=(.5,2.,3.,48))),('cost x3',dict(cost=6e-4))): print(f'{l:13s}',rule(**{'p':'NSXUSD',**k}))
