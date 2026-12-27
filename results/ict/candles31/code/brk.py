import contextlib,io,sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad')
with contextlib.redirect_stdout(io.StringIO()): from flush import *
import warnings; warnings.filterwarnings('ignore')
w={'bounce':.5,'down3':.5,'gold':.01,'us':.01}; px={}
for p in ('NSXUSD','XAUUSD'):
    q=pd.read_pickle(S+p+'.pkl'); ny=q.index.tz_convert('America/New_York').tz_localize(None); s=pd.Series(q.close.values,ny); s=s[(s.index.hour<16)]; px[p]=s.groupby(s.index.normalize()).last()
days=px['NSXUSD'].index.union(px['XAUUSD'].index)
def daily(mult=1,ex=(),sh=None):
    out=pd.Series(0.,days); 
    for k,z in w.items():
        if k in ex: continue
        if k in('bounce','down3'):
            c=cash; o=c.o; 
            for r in T[k].itertuples():
                i=c.loc[r.date:r.sold]; e=o[r.date]; v=np.r_[(i.c.iloc[:-1]/e-1).values,0]; end=o[r.sold]/e-1-(o[r.sold]/e-1-r.r)*mult; v[-1]=end; d=np.diff(np.r_[0,v]); out.loc[i.index]+=d*z
        else:
            p='XAUUSD' if k=='gold' else 'NSXUSD'; a=A[A.p==p]; q=raw[p]
            for r in a.itertuples():
                i=q.index.get_loc(pd.Timestamp(r.t,tz='UTC')); en=q.open.iloc[i+1]; t0=(r.ny+pd.Timedelta(minutes=1)).tz_localize(None); t1=q.index[min(i+1+int(r.dur_c),len(q)-1)].tz_convert('America/New_York').tz_localize(None)
                k_=r.risk; cl=px[p]; ds=cl[(cl.index+pd.Timedelta(hours=16)>t0)&(cl.index+pd.Timedelta(hours=16)<t1)]; v=((ds-en)/k_); x0=min(t1.normalize(),days[-1]); x0=days[days.searchsorted(x0)]; ex_=(1e-4*en/k_)*(mult-1); v[x0]=r.c-ex_; v=v.sort_index(); d=v.diff(); d.iloc[0]=v.iloc[0]; out=out.add(d*z,fill_value=0)
    return out
raw={}
for p in ('NSXUSD','XAUUSD'):
    raw[p]=pd.read_pickle(S+p+'.pkl'); s=raw[p]; ny=s.index.tz_convert('America/New_York').tz_localize(None); D=s.groupby((ny+pd.Timedelta(hours=6)).normalize()).agg(h=('high','max'),l=('low','min')); adr=(D.h-D.l).rolling(14).mean().shift(); A.loc[A.p==p,'risk']=adr.reindex(pd.to_datetime(A[A.p==p].day)).values
def rep(n,s):
    for a,z in (('2012','2022'),('2023','2026')):
        x=s[a:z]; m=x.groupby(x.index.to_period('M')).sum()*100; e=x.cumsum(); y=x.groupby(x.index.year).sum()*100
        print(f"{n:22s} {a}-{z} a year {y.mean():.1f} worst drop {100*(e-e.cummax()).min():.1f} sharpe {x.mean()/x.std()*252**.5:.2f} worst month {m.min():.1f} losing",(m<0).groupby(m.index.year).sum().to_dict(),y.round(1).to_dict() if a=='2023' else '')
    return m
m=rep('all four, marked daily',daily()); print({str(k):round(v,1) for k,v in m.items()})
rep('costs doubled',daily(2)); rep('without US100 flush',daily(ex=('us',))); rep('without gold flush',daily(ex=('gold',)))
n=pd.concat([T[k][['date']] for k in w]); n=n[(n.date>='2023')&(n.date<='2026-11-13')]; ww=n.date.dt.to_period('W').nunique(); print('weeks with a new trade 2023+',ww,'of 202')
x=pd.concat([T[k].assign(k=k) for k in w]); x=x[x.date>='2023']; print(x.groupby([x.date.dt.year,'k']).r.agg(['size',lambda v:round(100*(v>0).mean())]).unstack().to_string()); print('win by year',(x.r>0).groupby(x.date.dt.year).mean().round(2).to_dict())
# luck: the same number of random buy moments, same exits, same markets (gold+us100), clusters kept by picking whole weeks
rng=np.random.default_rng(1)
for p in ('XAUUSD','NSXUSD'):
    E=pd.concat([pd.read_pickle(S+f'evs/{p}_{y}.pkl') for y in range(2023,2027)]); E=E[(E.side==1)&(E.trigger=='crt_15m')].dropna(subset=['c']); E['w']=pd.to_datetime(E.day).dt.to_period('W'); a=A[(A.p==p)&(A.y>=2023)]; g=[d.drop_duplicates('day').c.values for _,d in E.groupby('w')]; nw=pd.to_datetime(a.day).dt.to_period('W').nunique(); R=[np.concatenate([rng.permutation(g[i])[:max(1,round(len(a)/nw))] for i in rng.choice(len(g),nw,False)]).mean() for _ in range(5000)]
    print(p,'pattern',round(a.c.mean(),3),'random buy weeks average',round(np.mean(R),3),'share of random as good',round(np.mean(np.array(R)>=a.c.mean()),3),'weeks',nw)
