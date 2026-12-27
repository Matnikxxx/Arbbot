import contextlib,io,sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad')
with contextlib.redirect_stdout(io.StringIO()): from stack import *
def marked(p,t):                                                     # daily marks at the close, on the position
    b=days(p); v=pd.Series(0.,b.index)
    for r in t.itertuples(): i=b.loc[r.date:r.sold]; e=b.o[r.date]; w=np.r_[(i.c.iloc[:-1]/e-1).values,r.r]; v.loc[i.index]+=np.diff(np.r_[0,w])
    return v
def replay(p,t,sig,filt,mult):                                        # exits walked again minute by minute from raw prices
    q=pd.read_pickle(S+p+'.pkl'); b=days(p); s,f,rsi,atr=sigs(b); ny=q.index.tz_convert('America/New_York').tz_localize(None); bad=[]
    if p in('NSXUSD','SPXUSD'): m=ny.hour*60+ny.minute; k=np.asarray((m>=570)&(m<960)&(ny.weekday<5)); dd=ny.normalize()
    else: m=ny.hour*60+ny.minute; k=np.asarray((m>=1200)|(m<1000)); dd=(ny+pd.Timedelta(hours=6)).normalize()
    q=q[k]; dd=dd[k]; g=dict(tuple(q.groupby(dd)))
    for r in t.itertuples():
        i=b.index.get_loc(r.date)-1; assert s[sig].iloc[i] and f[filt].iloc[i]; e=g[r.date].open.iloc[0]; A=atr.iloc[i]; tp,st_=e+.5*A,e-(mult*A if mult else 1e9); px=None
        for n in range(1,12):
            d=b.index[i+n]
            if n==11: px=g[d].open.iloc[0]; break
            x=g[d]; h=np.flatnonzero((x.high>tp)|(x.low<=st_))
            if len(h): z=x.iloc[h[0]]; px=min(st_,z.open) if z.low<=st_ else (tp if n==1 and h[0]==0 else max(tp,z.open)); break
        c,fn=MK[p]; bad.append((px/e-1-c-fn*(d-r.date).days/365)-r.r)
    return np.array(bad)
if __name__=="__main__":
    for p,sig,ex,stop in (('SPXUSD','rsi2<10','tp.5',3),('USDJPY','4 down','tp.5',3)):
        k=(p,1,sig,'any',ex,stop); t=T[k]; print('\n#####',k,'\nold',st(t[t.sold<'2022']),'\nnew',st(new(t)))
        y=t.groupby(t.sold.dt.year).r.agg(['size',lambda v:round(100*(v>0).mean()),lambda v:round(100*v.sum(),1),lambda v:round(100*v.min(),1)]).set_axis(['n','win','sum','worst'],axis=1); m=pm(t); v=marked(p,t); mm=v.groupby(v.index.to_period('M')).sum(); mm=mm[mm.abs()>1e-9]; y['lose_closed']=(m<0).groupby(m.index.year).sum(); y['lose_marked']=(mm<0).groupby(mm.index.year).sum(); print(y.T.to_string())
        e=v['2022':].cumsum(); eo=v[:'2021'].cumsum(); print('worst drop new',round(100*(e-e.cummax()).min(),1),'old',round(100*(eo-eo.cummax()).min(),1)); print('2026 closed',{str(a):round(100*b,2) for a,b in m['2026':].items()}); print('2025 closed',{str(a):round(100*b,2) for a,b in m['2025':'2025'].items()})
        for a,z in (('2012','2022'),('2022','2027')):
            tt=t[(t.sold>=a)&(t.sold<z)]; w=rand(p,1,ex,stop,'any',len(tt),a) if a=='2022' else None
            if w is not None: print('random days 2022+: win',w[:,0].mean().round(1),'avg',w[:,1].mean().round(3),'pattern beats',round(100*np.mean(w[:,1]<100*tt.r.mean()),1),'%')
        d=replay(p,t,sig,'any',stop); print('minute replay',len(d),'differ >0.01%:',(np.abs(d)>1e-4).sum(),'mean shift %',round(100*d.mean(),4)); c=MK[p][0]; print('costs x3 new',st(new(t).assign(r=lambda q:q.r-2*c)))
        print('neighbours (old | new):')
        for s2 in ('rsi2<5','rsi2<10','rsi2<15','3 down','4 down','ibs<.2','5d low'):
            for ex2 in ('tp.5','tp1','ma5'): 
                z=T[(p,1,s2 if s2 in {a[2] for a in T} else 'ibs<0.2','any',ex2,stop)]; print('  ',s2,ex2,st(z[z.sold<'2022']),'|',st(new(z)),ok(new(z)))
        print('other markets:'); 
        for p2 in MK: z=T.get((p2,1,sig,'any',ex,stop)); print('  ',p2,st(z[z.sold<'2022']),'|',st(new(z)),ok(new(z)))
