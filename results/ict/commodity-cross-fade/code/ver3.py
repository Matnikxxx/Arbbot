import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from three import *; from tsc import S_
PQ=('AUDCAD','NZDCAD'); Q={}
def rep3(p,frac,cost=2e-4,thru=0.,sm=1.5,N=10,vote=2,rule=True,every=False):      # separate plain replay from minute prices
    if p not in Q:
        q=pd.read_pickle(S+p+'.pkl')[['open','high','low','close']]; q.index=q.index.tz_convert('America/New_York').tz_localize(None); m=q.index.hour*60+q.index.minute; q=q[(m>=1200)|(m<1000)]; k=(q.index+pd.Timedelta('6h')).normalize(); g=q.groupby(k); d=pd.DataFrame({'h':g.high.max(),'l':g.low.min(),'c':g.close.last(),'n':g.size()}); d=d[(d.n>600)&(d.index.weekday<5)]; Q[p]=(q,d,q.index.to_numpy(),*(q[x].to_numpy() for x in('open','high','low')))
    q,d,ix,O,H,L=Q[p]; out=[]
    for side in (1,-1):
        c=d.c*side; hi,lo=(d.h,d.l) if side>0 else (-d.l,-d.h); r=c.diff(); u,v=r.clip(lower=0).ewm(alpha=.5).mean(),(-r).clip(lower=0).ewm(alpha=.5).mean(); atr=(d.h-d.l).rolling(14).mean().to_numpy()
        sg=(100*u/(u+v)<10)*1+((c-lo)/(hi-lo)<.2)*1+((r<0)&(r.shift()<0)&(r.shift(2)<0))*1+(c<=c.rolling(10).min())*1+(c<c.rolling(20).mean()-1.5*c.rolling(20).std())*1+(r<-.75*atr)*1; ok=((sg>=vote)&(c<c.rolling(200).mean() if rule else True)).to_numpy() if not every else np.ones(len(c),bool); C_=c.to_numpy(); busy=np.datetime64('1970'); o,l=(O,L) if side>0 else (-O,-H)
        for i in range(210,len(d)-N-2):
            if not ok[i]: continue
            a=np.searchsorted(ix,np.datetime64(d.index[i+1]-pd.Timedelta('4h'))); z=np.searchsorted(ix,np.datetime64(d.index[i+1]+pd.Timedelta('16h39min'))); lim=C_[i]-frac*atr[i]; f=np.flatnonzero(l[a:z]<lim*(1-side*thru) if thru else l[a:z]<lim)
            if not len(f): continue
            b=a+f[0]
            if not every and ix[b]<=busy: continue
            en=min(lim,o[b]); sl=en-sm*atr[i]
            for k in range(i+1,i+N+1):
                if C_[k]>en+2*cost*abs(en): break
            x=np.searchsorted(ix,np.datetime64(d.index[k]+pd.Timedelta('16h39min'))); s=np.flatnonzero(l[b:x]<=sl)
            if len(s): j=b+s[0]; px=sl if j==b else min(sl,o[j])
            else: j=x; px=o[x]
            net=(px-en)-abs(en)*(cost+.02*(ix[j]-ix[b])/np.timedelta64(1,'D')/365); out.append((p,side,ix[b],ix[j],net/(sm*atr[i]),sm*atr[i]/abs(en),d.index[i])); busy=ix[j]
    return pd.DataFrame(out,columns='p side buy sell R stop sig'.split())
def P(x,l): 
    f=lambda y:[round(float(z),2) for z in S_(y.R.to_numpy(),y.sell.to_numpy().astype('datetime64[m]').astype(int))]; print(f'{l:26s} old',f(x[x.sell<'2022']),'new',f(x[x.sell>='2022']))
if __name__=="__main__":
    T=pd.read_pickle(S+'three0.pkl'); print('order: trades, win, avg R, month t, loss in wins, years up, years, losing months a year')
    for fr,en in ((1.,'lim1'),(.75,'lim.75')):
        x=EX3.index((1.5,9,-110)); E=pd.concat([pd.DataFrame({'p':t[0],'side':t[1],'buy':(t[6]*60).astype('datetime64[s]'),'R0':t[8]}) for t in T if t[0] in PQ and t[2:6]==('vote2','against200',en,x)]); V=pd.concat([rep3(p,fr) for p in PQ]).sort_values('sell').reset_index(drop=True); V.to_pickle(S+f'nz_{en}.pkl'); V['buy']=V.buy.astype('datetime64[s]'); j=E.merge(V,on=['p','side','buy'],how='outer',indicator=True); print('\n##',en,'engine',len(E),'replay',len(V),j._merge.value_counts().to_dict(),'max gap',(j.R0-j.R).abs().max())
        P(V,'base'); [P(pd.concat([rep3(p,fr,**k) for p in PQ]),l) for l,k in (('cost x2',dict(cost=4e-4)),('cost x3',dict(cost=6e-4)),('0.03% through limit',dict(thru=3e-4)),('stop 2',dict(sm=2)),('stop 1.25',dict(sm=1.25)),('7 days',dict(N=7)),('3 signs',dict(vote=3)),('1 sign',dict(vote=1)),('no 200-day rule',dict(rule=False)))]
        [P(V[V.p==p],p) for p in PQ]; [P(V[V.side==s],'buys' if s>0 else 'sells') for s in (1,-1)]; P(V[~V.duplicated(['sig','side'])],'one when both signal')
        y=V.sell.dt.year; print(V.groupby(y).R.agg(n='count',win=lambda r:100*(r>0).mean(),sum='sum',worst='min').round(2).T.to_string()); n=V[V.sell>='2022']; m=n.groupby([n.sell.dt.year,n.sell.dt.month]).R; print(m.sum().unstack().round(2).to_string()); print(m.count().unstack().to_string()); mb=n.groupby([n.buy.dt.year,n.buy.dt.month]).size(); print('months with 2+ entries',(mb>=2).groupby(level=0).sum().to_dict())
        for risk in (.01,.02): e=(1+risk*V.R).cumprod(); print(f'risk {risk:.0%}',{k:round(100*((1+risk*v.R).prod()-1),1) for k,v in n.groupby(n.sell.dt.year)},'worst closed drop since 2011',round(100*(e/e.cummax().clip(lower=1)-1).min(),1))
        print('stop % of price',round(100*V.stop.mean(),2),'days held',round((V.sell-V.buy).dt.total_seconds().mean()/86400,1),'worst R',round(V.R.min(),2)); g=np.random.default_rng(5); W=pd.concat([rep3(p,fr,every=True) for p in PQ])
        for l,u in (('old',lambda f:f.sell<'2022'),('new',lambda f:f.sell>='2022')): w,v=W[u(W)].R.to_numpy(),V[u(V)].R; s=g.choice(w,(20000,len(v))); print(l,'any day, either side: win',round(100*(w>0).mean(),1),'avg',round(w.mean(),3),'random as good: avg',(s.mean(1)>=v.mean()).mean(),'win',((s>0).mean(1)>=(v>0).mean()).mean())
