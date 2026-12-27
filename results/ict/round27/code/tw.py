import numpy as np,pandas as pd,sys,glob,os
S='/tmp/claude-0/s/444826703270/scratchpad/'
ORD=list(range(40,48))+list(range(0,33))     # 20:00 to 16:00 New York, away from the 17:00 rollover
COST=lambda p:1e-4 if p in('XAUUSD','NSXUSD','EURUSD','GBPUSD','USDJPY','USDCAD','AUDUSD','USDCHF') else 1.5e-4
def feats(P,D):
    c=D.c; f={'all':np.ones(len(D),bool)}
    r=c.diff().shift(); ma=(c-c.rolling(50).mean()).shift(); lo=((c-D.l)/(D.h-D.l)).shift(); m5=(c-c.shift(5)).shift()
    f.update(yup=r>0,ydn=r<0,tup=ma>0,tdn=ma<0,weak=lo<.3,strong=lo>.7,w5up=m5>0,w5dn=m5<0)
    for i,n in enumerate(('mon','tue','wed','thu','fri')): f[n]=D.index.weekday==i
    return {k:np.asarray(v) for k,v in f.items()}
def scan(p,end='2022-12-31',start='2011'):
    P,D=pd.read_pickle(S+f'hh_{p}.pkl'); k=(D.index>=start)&(D.index<=end); f=feats(P,D); X=P[ORD].to_numpy()[k]; half=np.asarray(D.index[k]<'2017')
    rows=[]
    for n,m in f.items():
        m=m[k]
        for a in range(0,len(ORD)-2):
            for b in range(a+2,len(ORD)):
                r=(X[:,b]/X[:,a]-1)[m]; h=half[m]; ok=np.isfinite(r); r,h=r[ok],h[ok]
                if len(r)<300: continue
                mu=r.mean(); s=np.sign(mu); net=s*r-COST(p); T=lambda z:z.mean()/z.std()*len(z)**.5
                rows.append((p,n,ORD[a]/2,ORD[b]/2,int(s),len(r),1e4*net.mean(),T(net),T(net[h]),T(net[~h]),100*(net>0).mean()))
    return pd.DataFrame(rows,columns=['p','cond','in','out','side','n','bp','t','t1','t2','win'])
if __name__=="__main__":
    from concurrent.futures import ProcessPoolExecutor
    ps=sorted(os.path.basename(x)[3:-4] for x in glob.glob(S+'hh_*.pkl'))
    with ProcessPoolExecutor(3) as ex: A=pd.concat(ex.map(scan,ps))
    A.to_pickle(S+'tw.pkl'); print(len(A),'windows; share with net t>3:',(A.t>3).mean())
    pd.set_option('display.width',200)
    for p in ps:
        q=A[(A.p==p)&(A.t1>1)&(A.t2>1)].sort_values('t',ascending=False); print(q.head(5).round(2).to_string(index=False,header=p==ps[0]))
        q=q[(q.cond=='all')]; print('   all-days:',q.head(2).round(2).to_string(index=False,header=False) if len(q) else '-')
