import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); sys.path.insert(0,'/home/user/Arbbot')
import pandas as pd,numpy as np; S='/tmp/claude-0/s/444826703270/scratchpad/'; from arbbot.ict import ifvg
A=pd.read_pickle(S+'hid.pkl'); A=A[A.v.str.startswith('core')&(A.tr=='crt_15m')&(A.side==1)&A.p.isin(['XAUUSD','NSXUSD'])].dropna(subset=['c'])
A['ny']=pd.to_datetime(A.t,utc=True).dt.tz_convert('America/New_York')
g=A[A.p=='XAUUSD']; print(g[g.y>=2023][['ny','c','dur_c']].round(2).to_string(index=False))
for p,d in A.groupby('p'): print(p,d.groupby('y').c.agg(['size','sum',lambda v:round(100*(v>0).mean())]).round(1).T.to_string())
# independent replay of the gold trades from raw minutes with plain pandas
q=pd.read_pickle(S+'XAUUSD.pkl'); ny=q.index.tz_convert('America/New_York').tz_localize(None); day=(ny+pd.Timedelta(hours=6)).normalize(); D=q.groupby(day).agg(h=('high','max'),l=('low','min')); R=(D.h-D.l); adr=R.rolling(14).mean().shift(); wild=((R.rolling(5).mean()/R.rolling(60).mean())>1.25).shift(); W=D.groupby(D.index.to_period('W')).l.min().shift()
b=q.resample('15min').agg({'high':'max','low':'min','close':'last'}).dropna(); b['e']=b.close.ewm(span=20).mean(); bad=0; df=[]
for r in g[g.y>=2023].itertuples():
    t=pd.Timestamp(r.t,tz='UTC'); d=pd.Timestamp(r.day); i=q.index.get_loc(t); b0=t.floor('15min'); j=b.index.get_loc(b0); c=q.close.iloc[i]
    ok=wild[d] and c<W[d.to_period('W')] and b.close.iloc[j]>b.e.iloc[j] and b.low.iloc[j]<b.low.iloc[j-1]<b.close.iloc[j]
    en=q.open.iloc[i+1]; k=adr[d]; z=q.iloc[i+1:i+1+6901]; lo=np.flatnonzero(z.low<=en-k); hi=np.flatnonzero(z.high>en+k); a,h=(lo[0] if len(lo) else 9**9),(hi[0] if len(hi) else 9**9)
    out=min(en-k,z.open.iloc[a]) if a<=h and a<9**9 else max(en+k,z.open.iloc[h]) if h<9**9 else z.open.iloc[-1]; e=min(a,h,len(z)-1); net=(out-en)/k-(1e-4+.06*(z.index[e]-z.index[0])/pd.Timedelta(days=365))*en/k
    df.append(abs(net-r.c)); bad+=not ok
print('replay: rule mismatches',bad,'largest result difference',round(max(df),4))
# account: dips half each + flush 1% risk
cash=ifvg.cash_days(pd.read_pickle(S+'NSXUSD.pkl')); T=ifvg.dips(cash); 
F=lambda d:pd.DataFrame({'date':pd.to_datetime(d.day).values,'sold':(d.ny+pd.to_timedelta(d.dur_c,unit='min')).dt.tz_localize(None).dt.normalize().values,'r':d.c.values})
T['gold']=F(g); T['us']=F(A[A.p=='NSXUSD'])
for w in ({'gold':.01},{'us':.01},{'gold':.01,'us':.01},{'bounce':.5,'down3':.5},{'bounce':.5,'down3':.5,'gold':.01},{'bounce':.5,'down3':.5,'gold':.01,'us':.01}):
    for a,z in (('2012-01-01','2022-12-31'),('2023-01-01','2026-11-13')):
        x=pd.concat([T[k][['date','sold','r']].assign(k=k,v=T[k].r*w[k]) for k in w]); x=x[(x.date>=a)&(x.date<=z)]; m=x.groupby(x.sold.dt.to_period('M')).v.sum(); yr=(x.groupby(x.sold.dt.year).v.sum()*100).round(1).to_dict(); wk=x.groupby(x.date.dt.to_period('W')).size(); n=(pd.Timestamp(z)-pd.Timestamp(a)).days/7
        print(w,a[:4],'n',len(x),'a week',round(len(x)/n,2),'win',round(100*(x.r>0).mean()),'year %',yr if a>'2020' else round(np.mean(list(yr.values())),1),'losing',(m<0).groupby(m.index.year).sum().to_dict())
        if len(w)==3 and a>'2020': print({str(k):round(100*v,1) for k,v in m['2025':].items()})
