import sys,time,json; sys.path.insert(0,'/home/user/Arbbot'); from pathlib import Path
import numpy as np,pandas as pd; from concurrent.futures import ProcessPoolExecutor
from arbbot.ict import candles,histdata; from arbbot.ict.run import _years
S='/tmp/claude-0/s/444826703270/scratchpad/'; Path(S+'evs').mkdir(exist_ok=True)
MK={'NSXUSD':('SPXUSD',1e-4,(1000,60000)),'SPXUSD':('NSXUSD',1e-4,(500,20000)),'XAUUSD':('EURUSD',1e-4,(500,9000)),'EURUSD':('GBPUSD',1e-4,(.8,1.7)),'GBPUSD':('EURUSD',1e-4,(.9,2.2)),'USDJPY':('EURJPY',1e-4,(60,250)),'AUDUSD':('EURUSD',1e-4,(.4,1.3)),'EURJPY':('USDJPY',1.5e-4,(80,250)),'USDCAD':('EURUSD',1e-4,(.8,1.7))}
def get(p):
    f=Path(S+f'{p}.pkl')
    if not f.exists():
        d=histdata.load(p,_years({'start':'2011-01-01','end':'2026-12-31'}),Path('data/ict/histdata'),0,MK[p][2]); d.to_pickle(f)
    return p
def one(a):
    p,y=a; f=Path(S+f'evs/{p}_{y}.npz')
    if f.exists(): return a
    s,c,_=MK[p]; lo,hi=pd.Timestamp(f'{y-1}-08-15',tz='UTC'),pd.Timestamp(f'{y+1}-01-15',tz='UTC'); cut=lambda q:(lambda d:d[(d.index>=lo)&(d.index<hi)][['open','high','low','close']])(pd.read_pickle(S+f'{q}.pkl'))
    E,B=[],[]
    for ev,F,n in candles.table(cut(p),c,cut(s),.06 if p in('NSXUSD','SPXUSD','XAUUSD') else .02):
        k=(pd.to_datetime(ev.day).dt.year==y).to_numpy(); E.append(ev[k]); B.append(F[k])
    E=pd.concat(E,ignore_index=True); E.to_pickle(S+f'evs/{p}_{y}.pkl'); np.savez_compressed(f,F=np.packbits(np.vstack(B),axis=1),n=len(n),names=np.array(n)); return a
if __name__=="__main__":
    ms=sys.argv[1].split(',')
    with ProcessPoolExecutor(3) as ex:
        t=time.time(); need=sorted(set(ms)|{MK[m][0] for m in ms})
        for p in ex.map(get,need): print('data',p,round(time.time()-t),flush=True)
        for a in ex.map(one,[(m,y) for m in ms for y in range(2011,2027)]): print(a,round(time.time()-t),flush=True)
