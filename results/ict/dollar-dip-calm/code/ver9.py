import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from nine import *
MK3=('NSXUSD','SPXUSD','USDJPY'); fr={}
def run9(p,k=2.,ent=.5,sm=3.,tm=9.,T=-120,cost=None,every=False,trend=None):
    if p not in fr: b,q,mins,live,now,nxt,end=frame(p); fr[p]=(b,mins,live,now if p in two.IDX else nxt,end,*(q[x].to_numpy(float) for x in('open','high','low')))
    b,mins,live,nxt,end,O,H,L=fr[p]; c=b.c; A=np.nan_to_num((b.h-b.l).rolling(14).mean().to_numpy()); s=(c<c.rolling(20).mean()-k*c.rolling(20).std()).to_numpy() if not every else np.ones(len(c),bool); c0,fin=MK.get(p,(2e-4,.02))
    if trend is not None: s=s&((c>c.rolling(200).mean()).to_numpy()==trend)
    r,e,fi=outs3(O,H,L,live,mins,nxt,end,c.to_numpy(float),A,float(sm),float(tm),T,float(ent),c0 if cost is None else cost,fin,s); nx=-1; o=[]
    for i in np.flatnonzero(s&np.isfinite(r)).tolist():
        if every or fi[i]>nx: o.append((p,mins[fi[i]],mins[e[i]],r[i],b.index[i])); nx=e[i]
    return pd.DataFrame(o,columns='p buy sell R sig'.split())
def P(l,x):
    t,r=x.sell.to_numpy(),x.R.to_numpy(); o=[]
    for m in (t<C,t>=C): v=r[m]; w=v>0; o.append(f'n {len(v):3d} win {100*w.mean():.1f} avg {v.mean():+.3f} loss {-v[~w].mean()/v[w].mean() if (~w).any() else 0:.1f}')
    y=np.histogram(t,YR,weights=r)[0]; print(f'{l:24s} old',o[0],f'up {(y[:11]>0).sum()}/11 | new',o[1],'R',y[11:].round(1))
if __name__=="__main__":
    al=lambda **k: pd.concat([run9(p,**k) for p in MK3]); B=al(); P('base',B); B.to_pickle(S+'c4.pkl')
    for l,k in (('band 1.5',dict(k=1.5)),('band 1.75',dict(k=1.75)),('band 2.25',dict(k=2.25)),('band 2.5',dict(k=2.5)),('limit .1',dict(ent=.1)),('limit .25',dict(ent=.25)),('limit .75',dict(ent=.75)),('limit 1',dict(ent=1)),('no limit',dict(ent=-1)),('stop 2',dict(sm=2)),('stop 2.5',dict(sm=2.5)),('stop 3.5',dict(sm=3.5)),('stop 4',dict(sm=4)),('5 days',dict(T=-105)),('10 days',dict(T=-110)),('15 days',dict(T=-115)),('target .75, 10 days',dict(tm=.75,T=10)),('cost x3',dict(cost=6e-4)),('above 200-day',dict(trend=True)),('below 200-day',dict(trend=False)),('any day',dict(every=True))): P(l,al(**k))
    for p in MK3: P(p,B[B.p==p])
    for p in ('XAUUSD','EURUSD','GBPUSD','AUDUSD','USDCAD','EURJPY','AUDCAD','NZDCAD','EURGBP'): P(p+' same rule',run9(p))
    A1=pd.read_pickle(S+'cand2.pkl'); m=lambda x:x.to_numpy().astype('datetime64[m]').astype(int); a=A1.assign(b=m(A1.buy),s=m(A1.sell)); ov=B.apply(lambda x:((a.p==x.p)&(a.b<x.sell)&(a.s>x.buy)).any(),axis=1); print('trades that overlap strategy 1 in the same market',round(100*ov.mean()),'%, by market',ov.groupby(B.p).mean().round(2).to_dict()); P('not overlapping',B[~ov]); P('overlapping',B[ov])
