# small losses: leave on the first better close, or after one or two days. Chosen on 2011-2021, read on 2022-2026
import sys,time; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from nine import *; from newy import SG
MS=(*P9,'EURCAD','EURAUD','CADCHF','GBPCAD','GBPAUD','AUDCHF','NZDCHF','EURNZD','GBPNZD','CADJPY','AUDJPY','NZDJPY','NZDUSD','XAGUSD')
EXR=[(s,9,d) for s in (1.5,2,2.5,3) for d in (-5,-10)]+[(s,9,d) for s in (1.5,3) for d in (1,2)]+[(s,s*k,5) for s in (1,1.5) for k in (.8,1)]
GR={p:[p] for p in MS}|{'US100+US500':list(IDX),'gold+indexes':[*IDX,'XAUUSD'],'majors':FXM,'linked3':['AUDCAD','NZDCAD','EURGBP']}
def one(a):
    p,roll=a; b,q,mins,live,now,nxt,end=frame(p); nxt=now if p in IDX else nxt; O,H,L=(q[k].to_numpy(float) for k in('open','high','low')); cost,fin=(5e-4,.02) if p=='XAGUSD' else MK.get(p,(2e-4,.02)); T=[]
    fl=lambda s: b if s>0 else b.assign(o=-b.o,h=-b.l,l=-b.h,c=-b.c)
    for side in (1,-1):
        z=fl(side); B,F,A=base(z); A=np.nan_to_num(A); M=base(fl(-side))[0]; B={'dip '+k:B[k] for k in SG}|{'up '+k:M[k] for k in SG}
        F={k:F[k] for k in ('any','t200','t50')}|{'not37':~base(z)[0]['vote3']}|{'against200':~F['t200'],'calm':((z.h-z.l).rolling(5).mean()<(z.h-z.l).rolling(60).mean()).to_numpy()}; o,h,l=(O,H,L) if side>0 else (-O,-L,-H); c=z.c.to_numpy(float); need=np.ones(len(c),bool)
        for en in ('now','lim.25','lim.5','lim1'):
            for x,(sm,tm,TT) in enumerate(EXR):
                r,e,fi=outs3(o,h,l,live,mins,nxt,end,c,A,float(sm),float(tm),TT,EN9[en],cost,fin,need); g=np.isfinite(r)
                for sn,sv in B.items():
                    for fn,fv in F.items():
                        s=sv&fv; s=np.roll(s,roll) if roll else s; nx=-1; keep=[]
                        for i in np.flatnonzero(s&g).tolist():
                            if fi[i]>nx: keep.append(i); nx=e[i]
                        if len(keep)>10: k=np.array(keep); T.append(((p,side,sn,fn,en,x),(mins[fi[k]],mins[e[k]],r[k].astype('f4'))))
    return T
def sco(T,ps):
    D=dict(T); out=[]
    for k in dict.fromkeys(k[2:] for k in D):
        for sd in ((1,-1),(1,),(-1,)):
            L_=[D[(p,s,*k)] for p in ps for s in sd if (p,s,*k) in D]
            if not L_: continue
            t=np.concatenate([x[1] for x in L_]); r=np.concatenate([x[2] for x in L_]).astype(float); m=t<C
            if m.sum()<88 or (~m).sum()<30 or (r[m]>0).mean()<.6: continue                    # four trades a year or more
            y=np.histogram(t,YR,weights=r)[0]; out.append((len(sd)*sd[0],*k[:-1],str(EXR[k[-1]]),*S_(r[m],t[m]),*S_(r[~m],t[~m]),*y[11:]))
    return out
def job(a):
    g,ro=a; return [(g,*x,ro) for x in sco([y for p in GR[g] for y in one((p,ro))],GR[g])]
if __name__=="__main__":
    t0=time.time(); n='n win avg t loss up yrs lm'.split(); ro=int(sys.argv[1])
    with ProcessPoolExecutor(4) as ex: A=pd.DataFrame([x for r in ex.map(job,[(g,ro) for g in sorted(GR,key=lambda g:-len(GR[g]))]) for x in r],columns=['g','side','sig','f','entry','ex']+n+[a+'2' for a in n]+['y22','y23','y24','y25','y26','roll'])
    A.to_pickle(S+f'r65_{ro}.pkl'); print(ro,len(A),round(time.time()-t0),'s')
