import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); import fresh; from fresh import *
PR={'US100/US500':('NSXUSD','SPXUSD'),'Gold/US500':('XAUUSD','SPXUSD'),'EURUSD/GBPUSD':('EURUSD','GBPUSD'),'AUDUSD/Gold':('AUDUSD','XAUUSD')}
def build(n):                                                         # both legs' prices at the same minute close, so no mixed highs and lows
    a,b=(pd.read_pickle(S+x+'.pkl').close for x in PR[n]); c=pd.concat([a,b],axis=1,join='inner').dropna(); r=c.iloc[:,0]/c.iloc[:,1]; o=r.shift().fillna(r.iloc[0]); return pd.DataFrame({'open':o,'high':np.maximum(o,r),'low':np.minimum(o,r),'close':r})
def one(n):
    q=build(n); fresh.raw=lambda p,pr:q; fresh.FX[n]=None; d=cross(n); return d.assign(R=d.R*(d.r-2e-4)/d.r.where(d.r!=0),r=d.r-2e-4).dropna()      # second leg's cost: 0.04% in all
if __name__=="__main__":
    with ProcessPoolExecutor(4) as ex: X=pd.concat(ex.map(one,PR),ignore_index=True)
    X.to_pickle(S+'ratio.pkl'); rows=[]
    for sgn in ('fade','follow'):
        if sgn=='follow': continue
        for k,d in X.groupby(['p','lb','z','turn','sm','tm','T']):
            a,b=d[d.sold<'2022'],d[d.sold>='2022']
            if len(a)>=60: rows.append((k,st(a.R),st(b.R)))
    A=pd.DataFrame([{**{f'k{i}':v for i,v in enumerate(k)},**a,**{x+'2':y for x,y in b.items()}} for k,a,b in rows if a and b]); print('versions',len(A),A.groupby('k0').agg(old=('avg','mean'),new=('avg2','mean'),pos=('avg',lambda v:(v>0).mean()),pos2=('avg2',lambda v:(v>0).mean())).round(3).to_string()); g=A[(A.t>2)&(A.win>=60)&(A.lossw<=2.1)]; print('pass',len(g)); print(A.sort_values('t',ascending=False).head(10).to_string(index=False))
