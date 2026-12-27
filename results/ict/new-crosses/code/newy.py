# wide search on markets never read before; choice on 2011-2021 only. n = later period is saved but NOT printed.
import sys,time; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from nine import *; from newx import N1,N2,N3
SG=('rsi<5','rsi<10','rsi<20','ibs<.1','ibs<.2','2down','3down','10low','20low','band1.5','band2','drop.75','drop1','vote2','vote3','vote4')
def onen(a):
    p,roll=a; two.MK=MK; b,q,mins,live,now,nxt,end=frame(p); O,H,L=(q[k].to_numpy(float) for k in('open','high','low')); cost,fin=(5e-4,.02) if p in N3 else (2e-4,.02); T=[]
    fl=lambda s: b if s>0 else b.assign(o=-b.o,h=-b.l,l=-b.h,c=-b.c)
    for side in (1,-1):
        z=fl(side); B,F,A=base(z); A=np.nan_to_num(A); M=base(fl(-side))[0]; B={'dip '+k:B[k] for k in SG}|{'up '+k:M[k] for k in SG}
        F={k:F[k] for k in ('any','t200','t50')}|{'against200':~F['t200'],'calm':((z.h-z.l).rolling(5).mean()<(z.h-z.l).rolling(60).mean()).to_numpy()}; o,h,l=(O,H,L) if side>0 else (-O,-L,-H); c=z.c.to_numpy(float); need=np.ones(len(c),bool)
        for en in ('now','lim.25','lim.5','lim1'):
            for x,(sm,tm,TT) in enumerate(EX9):
                r,e,fi=outs3(o,h,l,live,mins,nxt,end,c,A,float(sm),float(tm),TT,EN9[en],cost,fin,need); g=np.isfinite(r)
                for sn,sv in B.items():
                    for fn,fv in F.items():
                        s=sv&fv; s=np.roll(s,roll) if roll else s; nx=-1; keep=[]
                        for i in np.flatnonzero(s&g).tolist():
                            if fi[i]>nx: keep.append(i); nx=e[i]
                        if keep: k=np.array(keep); T.append(((p,side,sn,fn,en,x),(mins[fi[k]],mins[e[k]],r[k].astype('f4'))))
    pd.to_pickle(T,S+f"ny{'r' if roll else ''}_{p}.pkl"); return p
GN=lambda ps:{p:[p] for p in ps}|{k:v for k,v in {'main':[p for p in ps if p in N1],'CAD':[p for p in ps if 'CAD' in p and 'JPY' not in p],'CHF':[p for p in ps if 'CHF' in p],'GBP':[p for p in ps if 'GBP' in p],'EUR':[p for p in ps if 'EUR' in p],'AUD':[p for p in ps if 'AUD' in p and 'JPY' not in p],'NZD':[p for p in ps if 'NZD' in p and 'JPY' not in p],'yen':[p for p in ps if 'JPY' in p],'metal+oil':[p for p in ps if p in N3],'all':list(ps)}.items() if len(v)>1}
def scn(a):
    g,ps,pre=a; D=dict(x for p in ps for x in pd.read_pickle(S+pre+p+'.pkl')); out=[]
    for k in dict.fromkeys(k[2:] for k in D):
        for sd in ((1,-1),(1,),(-1,)):
            L_=[D[(p,s,*k)] for p in ps for s in sd if (p,s,*k) in D]
            if not L_: continue
            t=np.concatenate([x[1] for x in L_]); r=np.concatenate([x[2] for x in L_]).astype(float); m=t<C
            if m.sum()<150 or (r[m]>0).mean()<.77: continue
            out.append((g,len(sd)*sd[0],*k[:-1],str(EX9[k[-1]]),*S_(r[m],t[m])))      # old period only
    return out
if __name__=="__main__":
    t0=time.time(); ps=sys.argv[1:]; n='n win avg t loss up yrs lm'.split(); pd.set_option('display.width',250)
    with ProcessPoolExecutor(4) as ex:
        list(ex.map(onen,[(p,ro) for ro in (0,61) for p in ps])); G_=GN(ps)
        Z={l:pd.DataFrame([x for r in ex.map(scn,[(g,v,pre) for g,v in G_.items()]) for x in r],columns=['g','side','sig','f','entry','ex']+n) for l,pre in (('REAL','ny_'),('SHIFTED','nyr_'))}
    Z['REAL'].to_pickle(S+'newy.pkl'); Z['SHIFTED'].to_pickle(S+'newyr.pkl')
    for l,A in Z.items(): print(l,len(A),{f't>{t}':int(((A.win>=80)&(A.loss<=4)&(A.t>t)).sum()) for t in (1.65,2,2.5,3,3.5)})
    A=Z['REAL']; q=A[(A.win>=79)&(A.loss<=4)&(A.t>2)]; print(q.groupby(['g','side',q.sig.str[:3]]).agg(k=('t','size'),n=('n','mean'),win=('win','mean'),avg=('avg','mean'),t=('t','max'),up=('up','mean')).sort_values('k',ascending=False).round(2).head(25).to_string()); print(q.sort_values('t',ascending=False).round(2).head(30).to_string(index=False)); print(round(time.time()-t0),'s')
