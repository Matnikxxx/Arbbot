# profit-threshold exit on every market except index dips. Chosen on 2011-2021, read on 2022-2026
import sys,time,itertools; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from r12 import *
@njit
def outq(o,h,l,live,mins,nxt,end,c,A,sm,N,ent,th,cost,fin,sg):
    n=len(c); r=np.full(n,np.nan); e=np.zeros(n,np.int64); fi=np.zeros(n,np.int64)
    for i in range(210,n-N-2):
        if not sg[i] or not A[i]>0: continue
        a=nxt[i]; first=ent>0
        if first:
            lim=c[i]-ent*A[i]; b=a; z=end[i+1]
            while b<z and not (live[b] and l[b]<lim): b+=1
            if b>=z: continue
            en=min(lim,o[b]); a=b
        else: en=o[a]
        sl=en-sm*A[i]; k=i+1; j=a; px=0.
        while True:
            if live[j] and l[j]<=sl: px=sl if (first or j==a) else min(sl,o[j]); break
            first=False
            if j>=end[k]:
                if k-i>=N or c[k]>en+2*cost*abs(en)+th*A[i]: px=o[j]; break
                k+=1
            j+=1
        r[i]=((px-en)-abs(en)*(cost+fin*(mins[j]-mins[a])/525600.))/(sm*A[i]); e[i]=j; fi[i]=a
    return r,e,fi
XQ=list(itertools.product((1.5,2,3),(5,10),(0.,.25,.5))); EQ=(-1.,.5,.75,1.)
def one47(p,roll,keepkeys=None):
    b,q,mins,live,now,nxt,end=frame(p); nxt=now if p in IDX else nxt; O,H,L=(q[k].to_numpy(float) for k in('open','high','low')); cost,fin=(5e-4,.02) if p=='XAGUSD' else MK.get(p,(2e-4,.02)); T=[]
    fl=lambda s: b if s>0 else b.assign(o=-b.o,h=-b.l,l=-b.h,c=-b.c)
    for side in (1,-1):
        z=fl(side); B,F,A=base(z); A=np.nan_to_num(A); M=base(fl(-side))[0]; B={'dip '+k:B[k] for k in SG}|{'up '+k:M[k] for k in SG}
        if p in IDX and side>0: B={k:v for k,v in B.items() if k[:2]=='up'}
        F={k:F[k] for k in ('any','t200')}|{'against200':~F['t200'],'calm':((z.h-z.l).rolling(5).mean()<(z.h-z.l).rolling(60).mean()).to_numpy()}; o,h,l=(O,H,L) if side>0 else (-O,-L,-H); c=z.c.to_numpy(float); need=np.ones(len(c),bool)
        for en in EQ:
            for x,(sm,N,th) in enumerate(XQ):
                r,e,fi=outq(o,h,l,live,mins,nxt,end,c,A,float(sm),N,en,th,cost,fin,need); g=np.isfinite(r)
                for sn,sv in B.items():
                    for fn,fv in F.items():
                        s=sv&fv; s=np.roll(s,roll) if roll else s; nx=-1; keep=[]
                        for i in np.flatnonzero(s&g).tolist():
                            if fi[i]>nx: keep.append(i); nx=e[i]
                        if len(keep)>10: k=np.array(keep); T.append(((p,side,sn,fn,en,x),(mins[fi[k]],mins[e[k]],r[k].astype('f4'))))
    return T
GR={p:[p] for p in MS}|{'US100+US500':list(IDX),'majors':FXM,'linked3':['AUDCAD','NZDCAD','EURGBP'],'gold+silver':['XAUUSD','XAGUSD'],'gold+USDJPY':['XAUUSD','USDJPY'],'AUD+NZD':['AUDUSD','NZDUSD'],'CAD crosses':['AUDCAD','NZDCAD','GBPCAD','EURCAD'],'yen':['USDJPY','EURJPY','AUDJPY','NZDJPY','CADJPY'],'CHF':['USDCHF','EURCHF','GBPCHF','CADCHF','AUDCHF','NZDCHF'],'EUR+GBP':['EURUSD','GBPUSD'],'AUD+NZD crosses':['AUDNZD','EURAUD','EURNZD','GBPAUD','GBPNZD']}
def sco47(T,ps):
    D=dict(T); out=[]
    for k in dict.fromkeys(k[2:] for k in D):
        for sd in ((1,-1),(1,),(-1,)):
            L_=[D[(p,s,*k)] for p in ps for s in sd if (p,s,*k) in D]
            if len(L_)<len(ps)*len(sd)*.6: continue
            t=np.concatenate([x[1] for x in L_]); r=np.concatenate([x[2] for x in L_]).astype(float); m=t<C
            if m.sum()<55 or (~m).sum()<20 or (r[m]>0).mean()<.72: continue
            out.append((len(sd)*sd[0],*k[:-1],str(XQ[k[-1]]),*S_(r[m],t[m]),*S_(r[~m],t[~m]),*np.histogram(t,YR,weights=r)[0][11:]))
    return out
def job47(a): g,ro=a; return [(g,*x,ro) for x in sco47([y for p in GR[g] for y in one47(p,ro)],GR[g])]
if __name__=="__main__":
    t0=time.time(); ro=int(sys.argv[1]); n='n win avg t loss up yrs lm'.split()
    with ProcessPoolExecutor(4) as ex: A=pd.DataFrame([x for r in ex.map(job47,[(g,ro) for g in sorted(GR,key=lambda g:-len(GR[g]))]) for x in r],columns=['g','side','sig','f','entry','ex']+n+[a+'2' for a in n]+['y22','y23','y24','y25','y26','roll'])
    A.to_pickle(S+f'f47_{ro}.pkl'); print(ro,len(A),round(time.time()-t0),'s',flush=True)
