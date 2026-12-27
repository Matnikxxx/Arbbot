import os; os.environ['OPENBLAS_NUM_THREADS']='1'; os.environ['OMP_NUM_THREADS']='1'
import sys,time; sys.path.insert(0,'/home/user/Arbbot'); sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); import numpy as np,pandas as pd; from concurrent.futures import ProcessPoolExecutor
S='/tmp/claude-0/s/444826703270/scratchpad/'
MK=['NSXUSD','XAUUSD','SPXUSD','EURUSD','GBPUSD','USDJPY','AUDUSD']
GR={'us100':MK[:1],'gold':MK[1:2],'index':['NSXUSD','SPXUSD'],'fx':MK[3:],'fxgold':MK[3:]+['XAUUSD'],'all':MK}
TR='bos_5m crt_15m ifvg_1m ifvg_5m mss_after_sweep push push_down_faded tap_5m_gap turtle_soup unicorn'.split()
CUT=(2022,2023,2024,2025)
def load(p,tr):
    E,B=[],[]
    for y in range(2011,2027):
        e=pd.read_pickle(S+f'evs/{p}_{y}.pkl'); z=np.load(S+f'evs/{p}_{y}.npz'); k=(e.trigger==tr).to_numpy()&np.isfinite(e[['a','b','c']]).all(axis=1).to_numpy()
        E.append(e[k].assign(year=y)); B.append(np.unpackbits(z['F'][k],axis=1,count=int(z['n'])).astype(bool))
    return pd.concat(E,ignore_index=True),np.vstack(B),list(z['names'])
def cubes(B,R):
    f=B.shape[1]; X0=B.astype(np.float32); out=[[] for _ in range(1+2*R.shape[1])]
    for a in range(f):
        w=B[:,a]; X=X0[w][:,a:]; iu=np.triu_indices(f-a); out[0].append((X.T@X)[iu])
        for j in range(R.shape[1]):
            q=R[w,j][:,None]; out[1+2*j].append((X.T@(X*q))[iu]); out[2+2*j].append((X.T@(X*q*q))[iu])
    return np.stack([np.concatenate(o) for o in out])
def first(d): return d.drop_duplicates(['p','day'])                      # one trade a day for each pattern and market
def cl(d,x):
    g=d.groupby(d.day//(7*86400*10**9))[x].sum().to_numpy(); return g.sum()/max((g**2).sum(),1e-9)**.5
def work(a):
    tr,null=a; D={}; C={}; eras=[(2011,2022),(2023,2023),(2024,2024),(2025,2025)]
    for p in MK:
        E,B,nm=load(p,tr); E['p']=p
        if null:
            rng=np.random.default_rng(null*77+MK.index(p))
            for s in (1,-1):
                i=np.flatnonzero(E.side==s); v=E.loc[i,['a','b','c']].to_numpy(); E.loc[i,['a','b','c']]=np.roll(v,rng.integers(len(i)//10,len(i)*9//10),axis=0)
        D[p]=(E,B)
        for s in (1,-1): C[p,s]=[cubes(B[k],E.loc[k,['a','b','c']].to_numpy(np.float32)) for lo,hi in eras for k in [((E.side==s)&E.year.between(lo,hi)).to_numpy()]]
    f=len(nm); idx=np.concatenate([np.stack([np.full(len(i),a),i+a,j+a],1) for a in range(f) for i,j in [np.triu_indices(f-a)]]); out=[]
    for g,ps in GR.items():
        for mode in (1,-1,0):
            ss=(mode,) if mode else (1,-1)
            for ci,L in enumerate(CUT):
                c=sum(C[p,s][e] for p in ps for s in ss for e in range(ci+1)); n=c[0]
                for xi,x in enumerate('abc'):
                    with np.errstate(all='ignore'): m=c[1+2*xi]/n; t=np.where(n>=25*(L-2010)*len(ps)**.5,m/np.sqrt(np.maximum(c[2+2*xi]/n-m*m,1e-9)/n),-9)
                    top=np.argsort(-t)[:250]; seen=set(); k=0
                    for z in top:
                        if t[z]<2 or (n[z],round(float(m[z]),5)) in seen: continue
                        seen.add((n[z],round(float(m[z]),5))); k+=1
                        if k>60: break
                        fs=idx[z]; q=[]
                        for p in ps:
                            E,B=D[p]; w=B[:,fs[0]]&B[:,fs[1]]&B[:,fs[2]]&(E.year<=L+1).to_numpy()
                            if mode: w=w&(E.side==mode).to_numpy()
                            q.append(E.loc[w,['p','day','t','side','year',x,'dur_'+x]])
                        q=first(pd.concat(q).sort_values(['t','p'])); d=q[q.year<=L]; o=q[q.year==L+1]; h=d.year<=(2010+L)/2
                        out.append((null,g,mode,tr,x,L,'|'.join(sorted({nm[i] for i in fs})),len(d),d[x].mean(),(d[x]>0).mean(),cl(d,x),d[x][h].mean(),d[x][~h].mean(),d[x][d.year>L-4].mean(),len(o),o[x].mean(),(o[x]>0).mean(),o[['p','t','side',x,'dur_'+x]].to_numpy().tolist()))
    return pd.DataFrame(out,columns='null group mode trigger exit L facts n avg win t h1 h2 recent n_o avg_o win_o trades'.split())
if __name__=="__main__":
    for null in map(int,sys.argv[1].split(',')):
        t0=time.time()
        with ProcessPoolExecutor(3) as ex: R=pd.concat(ex.map(work,[(t,null) for t in (['tap_5m_gap']+[t for t in TR if t!='tap_5m_gap'])]),ignore_index=True)
        R.to_pickle(S+f'wfs_{null}.pkl'); print('WALK',null,len(R),round(time.time()-t0),flush=True)
