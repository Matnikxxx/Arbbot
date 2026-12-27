import sys,time; import numpy as np,pandas as pd; from sklearn.ensemble import HistGradientBoostingClassifier as G
S='/tmp/claude-0/s/444826703270/scratchpad/'; MK=['NSXUSD','XAUUSD','SPXUSD','EURUSD','GBPUSD','USDJPY','AUDUSD']; TR='bos_5m crt_15m ifvg_1m ifvg_5m mss_after_sweep push push_down_faded tap_5m_gap turtle_soup unicorn'.split()
src,xx=sys.argv[1],sys.argv[2]; n_tr=int(sys.argv[3]); t0=time.time(); E,B=[],[]; rng=np.random.default_rng(0)
for p in MK:
    for y in range(2011,2027):
        e=pd.read_pickle(S+f'{src}/{p}_{y}.pkl'); z=np.load(S+f'{src}/{p}_{y}.npz'); f=np.unpackbits(z['F'],axis=1,count=int(z['n'])); k=np.isfinite(e[xx].to_numpy())
        if y<2020: k&=rng.random(len(e))<.35                              # the older years are thinned for speed
        e=e[k]; E.append(pd.DataFrame({'p':MK.index(p),'y':y,'t':e.t,'day':e.day,'side':e.side,'r':e[xx],'dur':e['dur_'+xx]})); B.append(np.column_stack([f[k],e.side.to_numpy()>0,np.full(k.sum(),MK.index(p)),e.trigger.map(TR.index),e.m//60]).astype(np.uint8))
E=pd.concat(E,ignore_index=True); B=np.vstack(B); print(src,xx,len(E),round(time.time()-t0),flush=True); out=[]
hold=5 if src=='evs' else 1
for Y in range(2021,2027):
    tr=np.flatnonzero(((E.y<Y)&(E.day<pd.Timestamp(f'{Y}-01-01').value-hold*2*86400*10**9)).to_numpy()); tr=rng.choice(tr,min(n_tr,len(tr)),False); te=np.flatnonzero(E.y==Y)
    m=G(max_iter=120,learning_rate=.05,max_leaf_nodes=16,min_samples_leaf=1000,l2_regularization=20,random_state=0).fit(B[tr],E.r.to_numpy()[tr]>0); out.append(E.iloc[te].assign(q=m.predict_proba(B[te])[:,1])); print(Y,round(time.time()-t0),flush=True)
pd.concat(out).to_pickle(S+f'conf_{src}_{xx}.pkl')
