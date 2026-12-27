import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from rr import *
W={(w[0],w[1]):w for w in pd.read_pickle(S+'rr_w.pkl')}
def get(p,s,f1,f2,x):
    w=W[p,s]; nm=w[2]; r,e=w[4][x]; k=np.flatnonzero(w[3][:,nm.index(f1)]&w[3][:,nm.index(f2)]); k=seq(k,r,e); ix=w[5]; return pd.DataFrame({'in':ix[k+1],'out':ix[np.minimum(e[k],len(ix)-1)],'r':r[k]})
def st(r): r=np.asarray(r); return f"n {len(r):3d} win {100*(r>0).mean():3.0f} avg {r.mean():+.2f}R avg win {r[r>0].mean():.2f} avg loss {r[r<=0].mean() if (r<=0).any() else 0:.2f} t {r.mean()/r.std()*len(r)**.5:+.1f}"
def table(n,t):
    print('\n##',n); print('old',st(t.r[t.out<'2022']),'\nnew',st(t.r[t.out>='2022'])); m=t.groupby(t.out.dt.to_period('M')).r.sum(); y=t.groupby(t.out.dt.year).r.agg(['size',lambda v:round(100*(v>0).mean()),lambda v:round(v.sum(),1)]).set_axis(['n','win','R'],axis=1); y['losing']=(m<0).groupby(m.index.year).sum(); print(y.T.to_string()); return m['2022':]
A=pd.read_pickle(S+'hid.pkl'); A=A[A.v.str.startswith('core')&(A.tr=='crt_15m')&(A.side==1)&(A.p=='XAUUSD')].dropna(subset=['c']); ny=pd.to_datetime(A.t,utc=True).dt.tz_convert('America/New_York').dt.tz_localize(None)
flush=pd.DataFrame({'in':ny.values,'out':(ny+pd.to_timedelta(A.dur_c,unit='min')).values,'r':A.c.values})
tue=get('SPXUSD',1,'ibs<0.1','after mon','1.5:1 half'); aud=get('AUDUSD',1,'20d low','month start','1.5:1 day')
M=[table('gold flush 1:1',flush),table('US500 weak Monday 1.5:1',tue),table('AUDUSD 20d low month start 1.5:1',aud)]
for i in ('ibs<0.1','ibs<0.2'):
    for p in ('SPXUSD','NSXUSD'):
        for x in XR: t=get(p,1,i,'after mon',x); print(i,p,x,'| old',st(t.r[t.out<'2022']),'| new',st(t.r[t.out>='2022']))
for i,j in (('20d low','month start'),('10d low','month start'),('5d low','month start')):
    for p in list(MK)[2:]: t=get(p,1,i,j,'1.5:1 day'); print(i,j,p,'| old',st(t.r[t.out<'2022']),'| new',st(t.r[t.out>='2022']))
q=pd.concat([flush,tue]); m=table('flush + weak Monday',q); print(pd.DataFrame({y:[('' if pd.isna(v) else f'{v:+.1f}') for v in m.reindex(pd.period_range(f'{y}-01',f'{y}-12',freq='M'))] for y in range(2022,2027)}).T.to_string())
f=M[0]; print(pd.DataFrame({y:[('' if pd.isna(v) else f'{v:+.1f}') for v in f.reindex(pd.period_range(f'{y}-01',f'{y}-12',freq='M'))] for y in range(2022,2027)}).T.to_string())
