import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); import mo; from mo import *
def plain(p='NSXUSD',cost=2e-4,fin=.06):                                 # separate plain replay from minute prices
    q=pd.read_pickle(S+p+'.pkl')[['open','high','low','close']]; q.index=q.index.tz_convert('America/New_York').tz_localize(None); m=q.index.hour*60+q.index.minute; g=q[(m>=570)&(m<960)&(q.index.weekday<5)]; g=g.groupby(g.index.normalize()); d=pd.DataFrame({'h':g.high.max(),'l':g.low.min(),'c':g.close.last(),'n':g.size()}); d=d[d.n>200]; tm=np.asarray(m); ok=(tm<1000)|(tm>=1200); ix=q.index.to_numpy(); O,H,L=(q[x].to_numpy() for x in('open','high','low')); out=[]
    for s in (1,-1):
        c=d.c*s; hi,lo=(d.h,d.l) if s>0 else (-d.l,-d.h); r=c.diff(); a=(d.h-d.l).rolling(14).mean(); n=(c>=c.rolling(20).max())*1+((c-lo)/(hi-lo)>.8)*1+((r>0)&(r.shift()>0)&(r.shift(2)>0))*1+(r>.75*a)*1+(c>c.rolling(20).mean()+1.5*c.rolling(20).std())*1+(c>hi.rolling(5).max().shift())*1; go=((n>=4)&(c>c.rolling(200).mean())&(c.rolling(50).mean()>c.rolling(200).mean())).to_numpy(); o,h,l=(O,H,L) if s>0 else (-O,-L,-H); busy=np.datetime64('1970'); a=a.to_numpy()
        for i in range(210,len(d)-10):
            j=np.searchsorted(ix,np.datetime64(d.index[i]+pd.Timedelta('16h5min')))
            if not go[i] or ix[j]<=busy: continue
            x=np.searchsorted(ix,np.datetime64(d.index[i+8]+pd.Timedelta('16h5min'))); en=o[j]; sl,tp=en-1.5*a[i],en+.75*a[i]; hit=np.flatnonzero(ok[j:x]&((l[j:x]<=sl)|(h[j:x]>tp)))
            if len(hit): e=j+hit[0]; px=min(sl,o[e]) if l[e]<=sl else max(tp,o[e]); px=sl if e==j and l[e]<=sl else tp if e==j else px
            else: e=x; px=o[x]
            out.append((s,ix[j],ix[e],(px-en-abs(en)*(cost+fin*(ix[e]-ix[j])/np.timedelta64(1,'D')/365))/(1.5*a[i]))); busy=ix[e]
    return pd.DataFrame(out,columns='side buy sell R'.split())
def rnd(sd):
    exec(open(S+'frw.py').read().split("IX['NSXUSD']=")[0],globals()); q=world(sd,15000.,.012,1100); f=f'rwm{sd}'; q.to_pickle(S+f+'.pkl'); from arbbot.ict import ifvg; import two,four; two.IDX=four.IDX=mo.IDX=(f,); two.days=lambda p:ifvg.cash_days(q); mo.MK={f:(0.,0.)}; mo.fr.clear(); x=mo.run(f); Path(S+f+'.pkl').unlink(); return len(x),x.R.sum(),(x.R>0).sum()
if __name__=="__main__":
    V=run('NSXUSD'); W=plain(); V['bt']=(V.buy*60).astype('datetime64[s]'); W['bt']=W.buy.astype('datetime64[s]'); j=V.merge(W,on=['side','bt'],how='outer',indicator=True); print('replay',j._merge.value_counts().to_dict(),'results that differ',((j.R_x-j.R_y).abs()>1e-4).sum(),'largest',(j.R_x-j.R_y).abs().max())
    E_=run('NSXUSD',every=True); g=np.random.default_rng(4)
    for l,u in (('old',lambda x:x.sell<C),('new',lambda x:x.sell>=C)): w,v=E_[u(E_)].R.to_numpy(),V[u(V)].R; s=g.choice(w,(20000,len(v))); print(l,'random trend days as good: avg',(s.mean(1)>=v.mean()).mean(),'win',((s>0).mean(1)>=(v>0).mean()).mean())
    V['sell']=(V.sell*60).astype('datetime64[s]'); V['buy']=V.bt; V=V.sort_values('sell').reset_index(drop=True); V.to_pickle(S+'cand3.pkl'); src=open(S+'pair12.py').read(); exec(src[src.index('def show'):src.index("show('strategy 2 alone'")])
    c=['buy','sell','R']; A,B=(pd.read_pickle(S+f)[c] for f in ('cand2.pkl','base5.pkl')); show('strategy 3',V[c]); show('1+2+3',pd.concat([A,B,V[c]]))
    print('by year at 2%',{int(k):float(round(100*((1+.02*x.R).prod()-1),1)) for k,x in V.groupby(V.sell.dt.year)}); print('hold days',round((V.sell-V.buy).dt.total_seconds().mean()/86400,1),'worst R',round(V.R.min(),2)); mt=lambda x:x.groupby(x.sell.dt.to_period('M')).R.sum(); z=pd.concat([mt(pd.concat([A,B])),mt(V)],axis=1).fillna(0); print('monthly correlation with 1+2',round(z.corr().iloc[0,1],2)); z=z[z.index<'2022']; print('old losing months a year: 1+2',round((z.iloc[:,0]<0).sum()/11,1),'all three',round((z.sum(axis=1)<0).sum()/11,1))
    with ProcessPoolExecutor(4) as ex: X=np.array(list(ex.map(rnd,range(400,432))))
    print('random prices, no costs: trades',int(X[:,0].sum()),'win',round(X[:,2].sum()/X[:,0].sum(),3),'avg R',round(X[:,1].sum()/X[:,0].sum(),4),'t',round(X[:,1].mean()/X[:,1].std()*32**.5,2))
