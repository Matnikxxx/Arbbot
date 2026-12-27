import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from nine import *
DL=(('USDJPY',1),('AUDUSD',-1)); fr={}
def run10(p,side,lb=20,calm=1.,ent=.25,sm=2.5,tm=9.,T=-110,cost=None,fin=None,every=False,cl=60):
    if p not in fr: b,q,mins,live,now,nxt,end=frame(p); fr[p]=(b,mins,live,nxt,end,*(q[x].to_numpy(float) for x in('open','high','low')))
    b,mins,live,nxt,end,O,H,L=fr[p]; z=b if side>0 else b.assign(h=-b.l,l=-b.h,c=-b.c); c=z.c; R=z.h-z.l; A=np.nan_to_num(R.rolling(14).mean().to_numpy()); q_=(R.rolling(5).mean()<calm*R.rolling(cl).mean()) if calm else c==c; s=(q_&(c<=c.rolling(lb).min() if not every else True)).to_numpy(bool); c0,f0=MK.get(p,(1.5e-4,.02)); o,h,l=(O,H,L) if side>0 else (-O,-L,-H)
    r,e,fi=outs3(o,h,l,live,mins,nxt,end,c.to_numpy(float),A,float(sm),float(tm),T,float(ent),c0 if cost is None else cost,f0 if fin is None else fin,s); nx=-1; w=[]
    for i in np.flatnonzero(s&np.isfinite(r)).tolist():
        if every or fi[i]>nx: w.append((p,side,mins[fi[i]],mins[e[i]],r[i],b.index[i])); nx=e[i]
    return pd.DataFrame(w,columns='p side buy sell R sig'.split())
def P(l,x):
    t,r=x.sell.to_numpy(),x.R.to_numpy(); o=[]
    for m in (t<C,t>=C): v=r[m]; w=v>0; o.append(f'n {len(v):3d} win {100*w.mean():.1f} avg {v.mean():+.3f} loss {-v[~w].mean()/v[w].mean() if (~w).any() else 0:.1f}')
    y=np.histogram(t,YR,weights=r)[0]; print(f'{l:24s} old',o[0],f'up {(y[:11]>0).sum()}/11 | new',o[1],'R',y[11:].round(1))
def plain(p,side):                                                       # separate plain replay from minute prices
    q=pd.read_pickle(S+p+'.pkl')[['open','high','low','close']]; q.index=q.index.tz_convert('America/New_York').tz_localize(None); m=q.index.hour*60+q.index.minute; q=q[(m>=1200)|(m<1000)]; g=q.groupby((q.index+pd.Timedelta('6h')).normalize()); d=pd.DataFrame({'h':g.high.max(),'l':g.low.min(),'c':g.close.last(),'n':g.size()}); d=d[(d.n>600)&(d.index.weekday<5)]; ix=q.index.to_numpy(); rg=d.h-d.l; atr=rg.rolling(14).mean().to_numpy(); c=d.c*side; go=((c<=c.rolling(20).min())&(rg.rolling(5).mean()<rg.rolling(60).mean())).to_numpy(); c=c.to_numpy(); o,l=(q.open.to_numpy(),q.low.to_numpy()) if side>0 else (-q.open.to_numpy(),-q.high.to_numpy()); busy=np.datetime64('1970'); out=[]
    at=lambda i,h: np.searchsorted(ix,np.datetime64(d.index[i]+pd.Timedelta(h)))
    for i in range(210,len(d)-12):
        if not go[i]: continue
        a,z=at(i+1,'-4h'),at(i+1,'16h39min'); lim=c[i]-.25*atr[i]; f=np.flatnonzero(l[a:z]<lim)
        if not len(f) or ix[a+f[0]]<=busy: continue
        b=a+f[0]; en=min(lim,o[b]); sl=en-2.5*atr[i]; k=next((k for k in range(i+1,i+11) if c[k]>en+3e-4*abs(en)),i+10); x=at(k,'16h39min'); s=np.flatnonzero(l[b:x]<=sl); j,px=(b+s[0],sl if s[0]==0 else min(sl,o[b+s[0]])) if len(s) else (x,o[x]); out.append((p,ix[b],((px-en)-abs(en)*(1.5e-4+.02*(ix[j]-ix[b])/np.timedelta64(1,'D')/365))/(2.5*atr[i]))); busy=ix[j]
    return pd.DataFrame(out,columns='p bt R'.split())
if __name__=="__main__":
    al=lambda **k: pd.concat([run10(p,s,**k) for p,s in DL]); B=al(); P('base',B)
    for l,k in (('10-day low',dict(lb=10)),('15-day low',dict(lb=15)),('30-day low',dict(lb=30)),('40-day low',dict(lb=40)),('calm .9',dict(calm=.9)),('calm 1.1',dict(calm=1.1)),('calm vs 40 days',dict(cl=40)),('calm vs 100 days',dict(cl=100)),('no calm rule',dict(calm=0)),('no limit',dict(ent=-1)),('limit .15',dict(ent=.15)),('limit .5',dict(ent=.5)),('stop 2',dict(sm=2)),('stop 3',dict(sm=3)),('stop 1.5',dict(sm=1.5)),('5 days',dict(T=-105)),('7 days',dict(T=-107)),('20 days',dict(T=-120)),('cost x2',dict(cost=3e-4)),('cost x3',dict(cost=4.5e-4)),('financing 5%',dict(fin=.05)),('any calm day',dict(every=True))): P(l,al(**k))
    [P(p,B[B.p==p]) for p,_ in DL]; P('mirror: sell the dollar',pd.concat([run10(p,-s) for p,s in DL]))
    for p,s in (('EURUSD',-1),('GBPUSD',-1),('USDCAD',1),('USDCHF',1)): P(p+' buy dollar',run10(p,s))
    W=pd.concat([plain(*x) for x in DL]); V=B.assign(bt=(B.buy*60).astype('datetime64[s]')); W['bt']=W.bt.astype('datetime64[s]'); j=V.merge(W,on=['p','bt'],how='outer',indicator=True); print('replay',j._merge.value_counts().to_dict(),'differ',((j.R_x-j.R_y).abs()>1e-4).sum(),'largest',(j.R_x-j.R_y).abs().max())
    E_=al(every=True); g=np.random.default_rng(6)
    for l,u in (('old',lambda x:x.sell<C),('new',lambda x:x.sell>=C)):
        n=[(x.p==p).sum() for x in [B[u(B)]] for p,_ in DL]; s=np.concatenate([g.choice(E_[u(E_)&(E_.p==p)].R.to_numpy(),(20000,k)) for (p,_),k in zip(DL,n)],1); v=B[u(B)].R; print(l,'random calm days, same buys and exits, as good: avg',(s.mean(1)>=v.mean()).mean(),'win',((s>0).mean(1)>=(v>0).mean()).mean())
    V['sell']=(V.sell*60).astype('datetime64[s]'); V['buy']=V.bt; V=V.sort_values('sell').reset_index(drop=True); V.to_pickle(S+'cand4.pkl'); src=open(S+'pair12.py').read(); exec(src[src.index('def show'):src.index("show('strategy 2 alone'")]); c=['buy','sell','R']; Q=[pd.read_pickle(S+f)[c] for f in ('cand2.pkl','base5.pkl','cand3.pkl')]; show('strategy 4',V[c]); show('1+2+3+4',pd.concat([*Q,V[c]]).reset_index(drop=True))
    yy=lambda x:{int(k):float(round(100*((1+.02*v.R).prod()-1),1)) for k,v in x.groupby(x.sell.dt.year)}; print('4 by year at 2%',yy(V)); print('all four by year at 2%',yy(pd.concat([*Q,V[c]]).sort_values('sell').reset_index(drop=True))); mt=lambda x:x.groupby(x.sell.dt.to_period('M')).R.sum(); print('monthly correlation with 1-3',[round(pd.concat([mt(q),mt(V)],axis=1).fillna(0).corr().iloc[0,1],2) for q in Q]); print('days held',round((V.sell-V.buy).dt.total_seconds().mean()/86400,1),'losers since 2022',V[(V.sell>='2022')&(V.R<=0)][['p','buy','sell','R']].round(2).values.tolist(),'losers before',V[(V.sell<'2022')&(V.R<=0)].R.round(2).tolist())
