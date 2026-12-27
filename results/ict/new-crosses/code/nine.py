import sys,time; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from three import *; from tsc import S_,C
P9=('NSXUSD','SPXUSD',*PM3); EN9={'now':-1.,'lim.25':.25,'lim.5':.5,'lim.75':.75,'lim1':1.,'lim1.5':1.5}
EX9=[(s,t,d) for s,t in ((1,.25),(1.5,.25),(1.5,.35),(2,.35),(2,.5),(2.5,.5),(3,.5),(3,.75)) for d in (5,10)]+[(s,9,d) for s in (1.5,2,2.5,3,4) for d in (-105,-110,-120)]
YR=np.array([pd.Timestamp(f'{y}-01-01').value//(60*10**9) for y in range(2011,2028)])
def one9(a):
    p,roll=a; b,q,mins,live,now,nxt,end=frame(p); nxt=now if p in IDX else nxt; O,H,L=(q[k].to_numpy(float) for k in('open','high','low')); cost,fin=MK.get(p,(2e-4,.02)); T=[]
    for side in (1,-1):
        z=b if side>0 else b.assign(o=-b.o,h=-b.l,l=-b.h,c=-b.c); B,F,A=base(z); A=np.nan_to_num(A); d=z.c.diff()<0; B={k:B[k] for k in ('rsi<5','rsi<10','rsi<20','ibs<.1','ibs<.2','2down','3down','10low','20low','band1.5','band2','drop.75','drop1','vote2','vote3','vote4','band1.5+ibs','5low+ibs')}; B['4down']=(d&d.shift(fill_value=False)&d.shift(2,fill_value=False)&d.shift(3,fill_value=False)).to_numpy()
        F={k:F[k] for k in ('any','t200','t50')}|{'against200':~F['t200'],'calm':((z.h-z.l).rolling(5).mean()<(z.h-z.l).rolling(60).mean()).to_numpy()}; o,h,l=(O,H,L) if side>0 else (-O,-L,-H); c=z.c.to_numpy(float); need=np.ones(len(c),bool) if roll else np.logical_or.reduce(list(B.values()))
        for en,ev in EN9.items():
            for x,(sm,tm,TT) in enumerate(EX9):
                r,e,fi=outs3(o,h,l,live,mins,nxt,end,c,A,float(sm),float(tm),TT,ev,cost,fin,need); g=np.isfinite(r)
                for sn,sv in B.items():
                    for fn,fv in F.items():
                        s=sv&fv; s=np.roll(s,roll) if roll else s; nx=-1; keep=[]
                        for i in np.flatnonzero(s&g).tolist():
                            if fi[i]>nx: keep.append(i); nx=e[i]
                        if keep: k=np.array(keep); T.append(((p,side,sn,fn,en,x),(mins[fi[k]],mins[e[k]],r[k].astype('f4'))))
    return T
FXM=['EURUSD','GBPUSD','USDJPY','AUDUSD','USDCAD','USDCHF']
G={p:[p] for p in P9}|{'US100+US500':list(IDX),'gold+indexes':[*IDX,'XAUUSD'],'majors':FXM,'gold+majors':['XAUUSD',*FXM],'linked3':['AUDCAD','NZDCAD','EURGBP'],'AUD+NZD/CAD':['AUDCAD','NZDCAD'],'indexes+linked3':[*IDX,'AUDCAD','NZDCAD','EURGBP'],'indexes+USDJPY':[*IDX,'USDJPY'],'gold+USDJPY':['XAUUSD','USDJPY'],'forex':list(PM3[1:]),'all':list(P9)}
def sc(a):
    f,gs,roll=a; D=dict(x for q in f for x in pd.read_pickle(S+q)); ks=list(dict.fromkeys(k[2:] for k in D)); out=[]
    for g in gs:
        for k in ks:
            for sd in ((1,-1),(1,),(-1,)):
                L_=[D[(p,s,*k)] for p in G[g] for s in sd if (p,s,*k) in D]
                if not L_: continue
                t=np.concatenate([x[1] for x in L_]); r=np.concatenate([x[2] for x in L_]).astype(float); m=t<C
                if m.sum()<66 or (r[m]>0).mean()<.85: continue
                y=np.histogram(t,YR,weights=r)[0]; out.append((g,len(sd)*sd[0],*k[:-1],str(EX9[k[-1]]),*S_(r[m],t[m]),*S_(r[~m],t[~m]),(r[~m]>0).mean()*100 if (~m).any() else np.nan,r[~m].mean() if (~m).any() else np.nan,*y[11:],roll))
    return out
if __name__=="__main__":
    t0=time.time(); rows=[]; n='n win avg t loss up yrs lm'.split()
    with ProcessPoolExecutor(4) as ex:
        for ro in (0,61,137):
            for p,T in zip(P9,ex.map(one9,[(p,ro) for p in P9])): pd.to_pickle(T,S+f'n9_{p}.pkl' if ro==0 else S+f'n9r_{p}.pkl')
            pre='n9_' if ro==0 else 'n9r_'; rows+=[x for r in ex.map(sc,[([pre+p+'.pkl' for p in G[g]],[g],ro) for g in G]) for x in r]; print(ro,round(time.time()-t0),flush=True)
    A=pd.DataFrame(rows,columns=['g','side','sig','f','entry','ex']+n+[a+'2' for a in n]+['w2','a2','y22','y23','y24','y25','y26','roll']); A['lo']=A[['y22','y23','y24','y25','y26']].min(axis=1); A.to_pickle(S+'nine.pkl')
