import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from newy import *
PS=('EURNZD','GBPNZD','NZDCHF'); fr={}
def runz(p,side=1,vote=3,ent=.25,sm=3.,tm=.5,T=10,cost=2e-4,fin=.02,trend='below',every=False,ma=200):
    if p not in fr: b,q,mins,live,now,nxt,end=frame(p); fr[p]=(b,mins,live,nxt,end,*(q[x].to_numpy(float) for x in('open','high','low')))
    b,mins,live,nxt,end,O,H,L=fr[p]; z,m=(b,b.assign(o=-b.o,h=-b.l,l=-b.h,c=-b.c))[::side]; B=base(m)[0]; c=z.c; A=np.nan_to_num((z.h-z.l).rolling(14).mean().to_numpy())
    v=sum(B[k].astype(int) for k in ('rsi<10','ibs<.2','3down','10low','band1.5','drop.75'))>=vote if not every else np.ones(len(c),bool); u=(c>c.rolling(ma).mean()).to_numpy(); s=v&(~u if trend=='below' else u if trend=='above' else True); o,h,l=(O,H,L) if side>0 else (-O,-L,-H)
    r,e,fi=outs3(o,h,l,live,mins,nxt,end,c.to_numpy(float),A,float(sm),float(tm),T,float(ent),cost,fin,s); nx=-1; w=[]
    for i in np.flatnonzero(s&np.isfinite(r)).tolist():
        if every or fi[i]>nx: w.append((p,side,mins[fi[i]],mins[e[i]],r[i],b.index[i])); nx=e[i]
    return pd.DataFrame(w,columns='p side buy sell R sig'.split())
def P(l,x,new=False):
    t,r=x.sell.to_numpy(),x.R.to_numpy(); o=[]
    for m in ((t<C,t>=C) if new else (t<C,)): v=r[m]; w=v>0; o.append(f'n {len(v):4d} win {100*w.mean():.1f} avg {v.mean():+.3f} t {S_(v,t[m])[3]:+.2f} loss {-v[~w].mean()/v[w].mean() if (~w).any() else 0:.1f}')
    y=np.histogram(t,YR,weights=r)[0]; print(f'{l:26s} old',o[0],f'up {(y[:11]>0).sum()}/11',*(('| new',o[1],'R',y[11:].round(1)) if new else ()))
def allv(new):
    al=lambda **k: pd.concat([runz(p,**k) for p in PS]); B=al(); P('base',B,new)
    for l,k in (('2 signs',dict(vote=2)),('4 signs',dict(vote=4)),('no limit',dict(ent=-1)),('limit .15',dict(ent=.15)),('limit .4',dict(ent=.4)),('limit .5',dict(ent=.5)),('stop 2',dict(sm=2)),('stop 2.5',dict(sm=2.5)),('stop 4',dict(sm=4)),('target .35',dict(tm=.35)),('target .75',dict(tm=.75)),('target 1',dict(tm=1)),('5 days',dict(T=5)),('7 days',dict(T=7)),('15 days',dict(T=15)),('below 150-day',dict(ma=150)),('below 100-day',dict(ma=100)),('above 200-day',dict(trend='above')),('any trend',dict(trend='')),('cost x2',dict(cost=4e-4)),('cost x3',dict(cost=6e-4)),('financing 5%',dict(fin=.05)),('mirror: sells',dict(side=-1)),('any day below 200-day',dict(every=True))): P(l,al(**k),new)
    [P(p,B[B.p==p],new) for p in PS]; [P(p+' same rule',runz(p),new) for p in ('EURAUD','GBPAUD','EURCAD','GBPCAD','AUDCHF','CADCHF','NZDUSD')]
if __name__=="__main__": allv(len(sys.argv)>1)
