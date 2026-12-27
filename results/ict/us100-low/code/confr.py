import sys,pandas as pd,numpy as np; S='/tmp/claude-0/s/444826703270/scratchpad/'
def take(d,c):
    d=d[d.q>=c].sort_values('t'); out=[]; free={}
    for r in d.itertuples():
        if r.t>=free.get(r.p,0) and r.day!=free.get((r.p,'d')): out.append(r); free[r.p]=r.t+r.dur*60*10**9; free[r.p,'d']=r.day
    return pd.DataFrame(out)
def cutoff(d,n):                                                      # threshold that gave n trades in the year before
    lo,hi=0.,1.; 
    for _ in range(14):
        mid=(lo+hi)/2; lo,hi=(mid,hi) if len(take(d,d.q.quantile(mid)))>n else (lo,mid)
    return d.q.quantile(hi)
if __name__=="__main__":
    for f in sys.argv[1:]:
        A=pd.read_pickle(S+f'conf_{f}.pkl'); a=A[A.y>=2022]; dec=pd.qcut(a.q.rank(method='first'),[0,.5,.9,.99,.999,1]); g=a.groupby(dec,observed=True).r; print('\n##',f,'all setups win',round(100*(a.r>0).mean(),1),'| confidence buckets win',[round(100*(v>0).mean(),1) for _,v in g],'avg R',[round(v.mean(),3) for _,v in g])
        for n in (30,60,150):
            T=pd.concat([take(A[A.y==Y],cutoff(A[A.y==Y-1],n)).assign(Y=Y) for Y in range(2022,2027)]); m=T.groupby(pd.to_datetime(T.t).dt.to_period('M')).r.sum(); y=T.groupby('Y').r
            print(n,'a year:',len(T),'win',round(100*(T.r>0).mean(),1),'avg',round(T.r.mean(),3),'t',round(T.r.mean()/T.r.std()*len(T)**.5,1),'n',y.size().tolist(),'win',(y.apply(lambda r:100*(r>0).mean())).round(0).astype(int).tolist(),'R',y.sum().round(1).tolist(),'losing',(m<0).groupby(m.index.year).sum().tolist(),'markets',T.p.value_counts().to_dict())
