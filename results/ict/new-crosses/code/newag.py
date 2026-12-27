import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from newz import *
fa={}
def runa(p='XAGUSD',side=-1,ib=.2,ent=.25,sm=2.,tm=9.,T=-105,cost=5e-4,fin=.02,trend=None,every=False):
    if p not in fa: b,q,mins,live,now,nxt,end=frame(p); fa[p]=(b,mins,live,now if p in IDX else nxt,end,*(q[x].to_numpy(float) for x in('open','high','low')))
    b,mins,live,nxt,end,O,H,L=fa[p]; z=b if side>0 else b.assign(o=-b.o,h=-b.l,l=-b.h,c=-b.c); c=z.c; A=np.nan_to_num((z.h-z.l).rolling(14).mean().to_numpy()); s=((z.h-c)/(z.h-z.l)<ib).to_numpy() if not every else np.ones(len(c),bool)
    if trend: s=s&(c>c.rolling(trend).mean()).to_numpy()
    o,h,l=(O,H,L) if side>0 else (-O,-L,-H); r,e,fi=outs3(o,h,l,live,mins,nxt,end,c.to_numpy(float),A,float(sm),float(tm),T,float(ent),cost,fin,s); nx=-1; w=[]
    for i in np.flatnonzero(s&np.isfinite(r)).tolist():
        if every or fi[i]>nx: w.append((p,side,mins[fi[i]],mins[e[i]],r[i],b.index[i])); nx=e[i]
    return pd.DataFrame(w,columns='p side buy sell R sig'.split())
if __name__=="__main__":
    new=len(sys.argv)>1; P('base',runa(),new)
    for l,k in (('close in lowest tenth',dict(ib=.1)),('lowest 15%',dict(ib=.15)),('lowest 30%',dict(ib=.3)),('no limit',dict(ent=-1)),('limit .15',dict(ent=.15)),('limit .5',dict(ent=.5)),('stop 1.5',dict(sm=1.5)),('stop 2.5',dict(sm=2.5)),('stop 3',dict(sm=3)),('10 days',dict(T=-110)),('3 days',dict(T=-103)),('below 50-day',dict(trend=50)),('below 200-day',dict(trend=200)),('cost x2',dict(cost=1e-3)),('cost x3',dict(cost=1.5e-3)),('financing 6%',dict(fin=.06)),('mirror: buys',dict(side=1)),('any day',dict(every=True))): P(l,runa(**k),new)
    P('gold same rule',runa('XAUUSD',cost=2e-4,fin=.06),new)
