import sys; sys.path.insert(0,'/home/user/Arbbot'); import numpy as np,pandas as pd,itertools; from concurrent.futures import ProcessPoolExecutor
from arbbot.ict import ifvg
S='/tmp/claude-0/s/444826703270/scratchpad/'
MK={'NSXUSD':(2e-4,.06),'SPXUSD':(2e-4,.06),'XAUUSD':(2e-4,.06),'EURUSD':(1.5e-4,.02),'GBPUSD':(1.5e-4,.02),'USDJPY':(1.5e-4,.02),'AUDUSD':(1.5e-4,.02)}
def days(p):
    q=pd.read_pickle(S+p+'.pkl')
    if p in('NSXUSD','SPXUSD'): return ifvg.cash_days(q)
    ny=q.index.tz_convert('America/New_York').tz_localize(None); k=((ny+pd.Timedelta(hours=6)).normalize()); m=ny.hour*60+ny.minute; u=(m>=1200)|(m<1000)      # 20:00 to 16:40: no rollover prices
    q=q[u]; k=k[u]; b=q.groupby(k).agg(o=('open','first'),h=('high','max'),l=('low','min'),c=('close','last'),n=('close','size')); return b[(b.n>600)&(b.index.weekday<5)]
def sigs(b):
    c=b.c; r=c.diff(); up,dn=r.clip(lower=0),-r.clip(upper=0); rsi=100*up.ewm(alpha=.5).mean()/(up.ewm(alpha=.5).mean()+dn.ewm(alpha=.5).mean()); ibs=(c-b.l)/(b.h-b.l); atr=(b.h-b.l).rolling(14).mean(); sd=c.rolling(20).std(); d=r<0
    s={f'rsi2<{x}':rsi<x for x in (5,10,15)}|{f'ibs<{x}':ibs<x for x in (.1,.2)}|{'3 down':d&d.shift(1,fill_value=False)&d.shift(2,fill_value=False),'4 down':d&d.shift(1,fill_value=False)&d.shift(2,fill_value=False)&d.shift(3,fill_value=False),'below band':c<c.rolling(20).mean()-2*sd,'5d low':c<=c.rolling(5).min(),'10d low':c<=c.rolling(10).min(),'big drop':r<-1.0*atr,'3d drop 2atr':c.diff(3)<-2*atr}
    s|={'rsi2<10+ibs<.2':(rsi<10)&(ibs<.2),'10d low+ibs<.2':(c<=c.rolling(10).min())&(ibs<.2),'3 down+ibs<.2':s['3 down']&(ibs<.2)}
    f={'any':c>0,'up200':c>c.rolling(200).mean(),'up50':c>c.rolling(50).mean(),'down200':c<c.rolling(200).mean()}; return s,f,rsi,atr
X=['upclose','ma5','rsi65','tp.5','tp1']
def run(p):
    b=days(p); out=[]
    for side in (1,-1):
        z=b.copy()
        if side<0:
            z['o'],z['h'],z['l'],z['c']=-b.o,-b.l,-b.h,-b.c
        s,f,rsi,atr=sigs(z); cost,fin=MK[p]
        for (sn,sv),(fn,fv),ex,stop in itertools.product(s.items(),f.items(),X,(0,3)):
            t=tr(z,sv&fv,ex,rsi,atr,cost,fin,stop)
            if len(t): out.append((p,side,sn,fn,ex,stop,t))
    return out
def tr(z,sig,ex,rsi,atr,cost,fin,stop):
    o,h,l,c=(z[k].to_numpy() for k in 'ohlc'); ma=z.c.rolling(5).mean().to_numpy(); R=rsi.to_numpy(); A=atr.to_numpy(); d=z.index; D=d.values.astype('datetime64[D]').astype(int); out=[]; n=len(c); sg=np.flatnonzero(sig.to_numpy()); i=210; q=0
    while True:
        q=np.searchsorted(sg,i)
        if q>=len(sg) or sg[q]>=n-2: break
        i=sg[q]; e=o[i+1]; j=i+1; st=e-stop*A[i] if stop else -1e18; tp=e+float(ex[2:])*A[i] if ex[:2]=='tp' else 1e18
        while True:
            if l[j]<=st: px,k=min(st,o[j]),j; break
            if h[j]>tp: px,k=(tp if j==i+1 else max(tp,o[j])),j; break
            if (ex=='upclose' and c[j]>c[j-1]) or (ex=='ma5' and c[j]>ma[j]) or (ex=='rsi65' and R[j]>65) or j-i>=10 or j>=n-2: px,k=o[j+1],j+1; break
            j+=1
        out.append((d[i+1],d[k],(px-e)/abs(e)-cost-fin*(D[k]-D[i+1])/365)); i=max(j,i+1)
    return pd.DataFrame(out,columns=['date','sold','r'])
if __name__=="__main__":
    with ProcessPoolExecutor(4) as ex: L=[x for r in ex.map(run,MK) for x in r]
    pd.to_pickle(L,S+'hw.pkl'); rows=[]
    for p,side,sn,fn,ex,stop,t in L:
        a=t[t.sold<'2022']
        if len(a)<20: continue
        y=a.groupby(a.sold.dt.year).r.sum(); rows.append((p,side,sn,fn,ex,stop,len(a),100*(a.r>0).mean(),100*a.r.mean(),a.r.mean()/a.r.std()*len(a)**.5,100*a.r.min(),(y>0).sum(),len(y)))
    A=pd.DataFrame(rows,columns='p side sig filt exit stop n win avg t worst yrs_up yrs'.split()); A.to_pickle(S+'hw_dev.pkl'); print('versions',len(L),'enough trades',len(A)); g=A[(A.win>=75)&(A.t>=2)]; print('win>=75 & t>=2 before 2022:',len(g)); print(g.groupby(['p','side']).size().to_dict(),g.groupby('sig').size().to_dict())
    print(g.sort_values('t',ascending=False).head(40).round(2).to_string(index=False))
