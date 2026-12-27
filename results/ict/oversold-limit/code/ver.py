import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); import two; from two import *; from tsc import S_,C
pd.set_option('display.width',250); A=pd.read_pickle(S+'tsc.pkl'); A=A[A.roll==0]
a=A[(A.win>=70)&(A.loss<=2.1)&(A.t>2)&(A.n>=198)&~((A.entry=='open')&~A.g.isin(['US100','US500','US100+US500']))]; b=a[a.up==a.yrs].sort_values('lm'); print('OLD-ONLY choice: every old year up, fewest losing months first:',len(b),'later gained',(b.avg2>0).mean().round(2),'win',b.win2.mean().round(1),'all 5 up',(b.up2==5).mean().round(2)); print(b.drop(columns='roll').head(12).round(2).to_string(index=False))
R=[x for x in pd.read_pickle(S+'two0.pkl') if x[0] in IDX and x[1:6]==(1,'vote3','any','lim.5',15)]
T=pd.concat([pd.DataFrame({'p':x[0],'buy':(x[6]*60).astype('datetime64[s]'),'sell':(x[7]*60).astype('datetime64[s]'),'R':x[8].astype(float)}) for x in R]).sort_values('buy').reset_index(drop=True); T.to_pickle(S+'cand.pkl')
# separate plain-python replay straight from the minute prices
def replay(p,cost=2e-4,thru=0.,frac=.5,sm=2.5,vote=3):
    q=pd.read_pickle(S+p+'.pkl')[['open','high','low','close']]; q.index=q.index.tz_convert('America/New_York').tz_localize(None); m=q.index.hour*60+q.index.minute; x=q[(m>=570)&(m<960)&(q.index.weekday<5)]; g=x.groupby(x.index.normalize()); d=pd.DataFrame({'h':g.high.max(),'l':g.low.min(),'c':g.close.last(),'n':g.size()}); d=d[d.n>200]; c=d.c; r=c.diff()
    u,v=r.clip(lower=0).ewm(alpha=.5).mean(),(-r).clip(lower=0).ewm(alpha=.5).mean(); atr=(d.h-d.l).rolling(14).mean()
    sg=(100*u/(u+v)<10)*1+((c-d.l)/(d.h-d.l)<.2)*1+((r<0)&(r.shift()<0)&(r.shift(2)<0))*1+(c<=c.rolling(10).min())*1+(c<c.rolling(20).mean()-1.5*c.rolling(20).std())*1+(r<-.75*atr)*1
    days_=d.index; busy=pd.Timestamp(0); out=[]
    for i in range(210,len(d)-7):
        if sg.iloc[i]<vote: continue
        t0=days_[i]+pd.Timedelta('16:05:00'); lim=c.iloc[i]-frac*atr.iloc[i]; w=q[t0:days_[i+1]+pd.Timedelta('16:04:00')]; tm=w.index.hour*60+w.index.minute; w=w[(tm<1000)|(tm>=1200)]; f=w[w.low<lim*(1-thru)]
        if not len(f): continue
        bt=f.index[0]
        if bt<=busy: continue
        en=min(lim,f.open.iloc[0]); sl=en-sm*atr.iloc[i]; ex=None
        for k in range(i+1,i+6):
            if c.iloc[k]>c.iloc[k-1] or k==i+5: break
        w=q[bt:]; w=w.iloc[:w.index.searchsorted(days_[k]+pd.Timedelta('16:05:00'))+1]; tm=w.index.hour*60+w.index.minute; s=w.iloc[:-1][((tm<1000)|(tm>=1200))[:-1]]; s=s[s.low<=sl]
        if len(s): et=s.index[0]; px=sl if et==bt else min(sl,s.open.iloc[0])
        else: et=w.index[-1]; px=w.open.iloc[-1]
        out.append((p,bt,et,(px-en)/en-cost-.06*(et-bt).total_seconds()/86400/365,en,en-sl,days_[i])); busy=et
    z=pd.DataFrame(out,columns='p buy sell r en risk sig'.split()); return z.assign(R=z.r*z.en/z.risk)
if __name__=="__main__":
    V=pd.concat([replay(p) for p in IDX]).sort_values(['buy','p']).reset_index(drop=True); V.to_pickle(S+'cand2.pkl'); T=T.sort_values(['buy','p']).reset_index(drop=True); print('trades',len(T),len(V)); j=T.merge(V,on=['p','buy'],how='outer',indicator=True); print(j._merge.value_counts().to_dict(),'max R gap',(j.R_x-j.R_y).abs().max())
    y=V.sell.dt.year; print(V.groupby(y).R.agg(n='count',win=lambda r:100*(r>0).mean(),sum='sum',best='max',worst='min').round(2).to_string()); m=V.groupby(V.sell.dt.to_period('M')).R.agg(['count','sum']); n=m[m.index>='2022-01']; print(n.assign(y=n.index.year,m=n.index.month).pivot(index='y',columns='m',values='sum').round(2).to_string()); print(n.assign(y=n.index.year,m=n.index.month).pivot(index='y',columns='m',values='count').to_string())
    e=V.sell>='2022'; P=lambda x,l:print(l,{'old':[round(float(z),2) for z in S_(x.R[x.sell<'2022'].to_numpy(),x.sell[x.sell<'2022'].to_numpy().astype('datetime64[m]').astype(int))],'new':[round(float(z),2) for z in S_(x.R[x.sell>='2022'].to_numpy(),x.sell[x.sell>='2022'].to_numpy().astype('datetime64[m]').astype(int))]})
    for l,k in (('base',{}),('cost x3',dict(cost=6e-4)),('must trade 0.05% through',dict(thru=5e-4))): P(pd.concat([replay(p,**k) for p in IDX]),l)
    for p in IDX: P(V[V.p==p],p)
    P(V[~V.sig.duplicated()],'first only when both signal same day')
