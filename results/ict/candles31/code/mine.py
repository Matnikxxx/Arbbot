import os; os.environ['OPENBLAS_NUM_THREADS']='1'; os.environ['OMP_NUM_THREADS']='1'
import sys,time; sys.path.insert(0,'/home/user/Arbbot'); import numpy as np,pandas as pd; from concurrent.futures import ProcessPoolExecutor
from arbbot.ict import candles
S='/tmp/claude-0/s/444826703270/scratchpad/'
def ev(p,ys=range(2011,2027)):
    E,B=[],[]
    for y in ys:
        z=np.load(S+f'ev/{p}_{y}.npz'); E.append(pd.read_pickle(S+f'ev/{p}_{y}.pkl')); B.append(np.unpackbits(z['F'],axis=1,count=int(z['n'])).astype(bool)); nm=list(z['names'])
    return pd.concat(E,ignore_index=True),np.vstack(B),nm
def job(a):
    p,tr,mode,null,last=a; E,B,nm=ev(p); k=(E.trigger==tr).to_numpy()&((E.side==mode).to_numpy() if mode else True); E,B=E[k].reset_index(drop=True),B[k]
    if mode==0: o=np.argsort(E.t.to_numpy(),kind='stable'); E,B=E.iloc[o].reset_index(drop=True),B[o]
    ok=np.isfinite(E[['a','b','c']]).all(axis=1).to_numpy(); E,B=E[ok].reset_index(drop=True),B[ok]
    y=pd.to_datetime(E.day).dt.year.to_numpy(); d,t=y<=last,y>last; out=[]
    for x in 'abc':
        r=E[x].to_numpy(); rd,rt=r[d],r[t]
        if null: rng=np.random.default_rng(null*1000+len(rd)); rd=np.roll(rd,rng.integers(len(rd)//10,len(rd)*9//10)); rt=np.roll(rt,rng.integers(len(rt)//10,len(rt)*9//10))
        m=candles.mine(B[d],rd,15*(last-2010)*(1 if mode else 2),60)
        Bt,Bd=B[t],B[d]; h=y[d]<=np.median(y[d])
        for z in m.itertuples(index=False):
            w=Bt[:,z.f1]&Bt[:,z.f2]&Bt[:,z.f3]; q=rt[w]; v=Bd[:,z.f1]&Bd[:,z.f2]&Bd[:,z.f3]
            out.append((p,tr,mode,x,null,*sorted({nm[z.f1],nm[z.f2],nm[z.f3]}|{'-'},reverse=True)[:0],'|'.join(sorted({nm[z.f1],nm[z.f2],nm[z.f3]})),z.n,z.avg,z.t,z.win,rd[v&h].mean() if (v&h).any() else np.nan,rd[v&~h].mean() if (v&~h).any() else np.nan,len(q),q.mean() if len(q) else np.nan,(q>0).mean() if len(q) else np.nan))
    return pd.DataFrame(out,columns='p trigger mode exit null facts n avg t win h1 h2 n_t avg_t win_t'.split())
if __name__=="__main__":
    TR='bos_5m crt_15m ifvg_1m ifvg_5m mss_after_sweep push push_down_faded tap_5m_gap turtle_soup unicorn'.split()
    for p in sys.argv[1].split(','):
        t0=time.time()
        with ProcessPoolExecutor(4) as ex: R=pd.concat(ex.map(job,[(p,tr,m,n,2022) for n in range(int(sys.argv[2])+1) for tr in TR for m in (1,-1,0)]),ignore_index=True)
        R.to_pickle(S+f'mine_{p}.pkl'); print(p,len(R),round(time.time()-t0),flush=True)
