import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from four import *; from fill import mon,base_,no
YR=np.array([pd.Timestamp(f'{y}-01-01').value//(60*10**9) for y in range(2011,2028)]); fr={}
def run(p,vote=4,sm=1.5,tm=.75,T=8,ent=-1.,cost=None,trend='both',late=False,sides=(1,-1),every=False,ex_n=None):
    if p not in fr: b,q,mins,live,now,nxt,end=frame(p); fr[p]=(b,mins,live,now,np.searchsorted(mins,np.r_[(d:=b.index.as_unit('ns').asi8//(60*10**9))[1:],d[-1]+1440]-240) if p in IDX else nxt,end,*(q[k].to_numpy(float) for k in('open','high','low')))
    b,mins,live,now,nx8,end,O,H,L=fr[p]; c0,fin=MK.get(p,(2e-4,.02)); out=[]
    for side in sides:
        z=b if side>0 else b.assign(o=-b.o,h=-b.l,l=-b.h,c=-b.c); B,F,A=go_with(z); A=np.nan_to_num(A); v=sum(B[k].astype(int) for k in ('20high','top','3up','bigup','band','breaks week')); s=(v>=vote)&F[trend] if not every else F[trend]; o,h,l=(O,H,L) if side>0 else (-O,-L,-H)
        r,e,fi=outs3(o,h,l,live,mins,nx8 if late or p not in IDX else now,end,z.c.to_numpy(float),A,float(sm),float(tm),T,ent,c0 if cost is None else cost,fin,s|every); nx=-1
        for i in np.flatnonzero(s&np.isfinite(r)).tolist():
            if every or fi[i]>nx: out.append((p,side,mins[fi[i]],mins[e[i]],r[i],b.index[i])); nx=e[i]
    return pd.DataFrame(out,columns='p side buy sell R sig'.split())
def P(l,x):
    t,r=x.sell.to_numpy(),x.R.to_numpy(); m=t<C; f=lambda k:[round(float(v),2) for v in S_(r[k],t[k])]; a=base_+mon(t,r); print(f'{l:26s} old',f(m),'new',f(~m),'new years R',np.histogram(t,YR,weights=r)[0][11:].round(1),'lose months with 1+2',(a[no:].reshape(-1,12)<-.005).sum(1))
if __name__=="__main__":
    print('trades, win, avg, month t, loss in wins, years up, years, losing months a year'); P('base',run('NSXUSD'))
    for l,k in (('2 signs',dict(vote=2)),('3 signs',dict(vote=3)),('5 signs',dict(vote=5)),('stop 1 target .5',dict(sm=1,tm=.5)),('stop 1.25/.75',dict(sm=1.25)),('stop 2/.75',dict(sm=2)),('1.5/.6',dict(tm=.6)),('1.5/1',dict(tm=1)),('2/1',dict(sm=2,tm=1)),('1/1',dict(sm=1,tm=1)),('5 days',dict(T=5)),('12 days',dict(T=12)),('first close in profit',dict(tm=9,T=-108)),('20:00 entry',dict(late=True)),('dip .1',dict(ent=.1)),('dip .25',dict(ent=.25)),('trend 200',dict(trend='t200')),('trend 50',dict(trend='t50')),('any trend',dict(trend='any')),('buys',dict(sides=(1,))),('sells',dict(sides=(-1,))),('cost x3',dict(cost=6e-4)),('every trend day',dict(every=True))): P(l,run('NSXUSD',**k))
    for p in PM4[:1]+PM4[2:]: P(p+' same rule',run(p))
