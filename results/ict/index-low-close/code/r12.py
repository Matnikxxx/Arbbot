# fixed 1:2: target twice the stop. Chosen on 2011-2021, read on 2022-2026
import sys,time; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from nine import *; from newy import SG
MS=(*P9,'EURCAD','EURAUD','CADCHF','GBPCAD','GBPAUD','AUDCHF','NZDCHF','EURNZD','GBPNZD','CADJPY','AUDJPY','NZDJPY','NZDUSD','XAGUSD')
EXR=[(s,2*s,d) for s in (.25,.5,.75,1.,1.5) for d in (5,10,20)]
GR={p:[p] for p in MS}|{'US100+US500':list(IDX),'gold+indexes':[*IDX,'XAUUSD'],'majors':FXM,'linked3':['AUDCAD','NZDCAD','EURGBP']}
def one(a):
    p,roll=a; b,q,mins,live,now,nxt,end=frame(p); nxt=now if p in IDX else nxt; O,H,L=(q[k].to_numpy(float) for k in('open','high','low')); cost,fin=(5e-4,.02) if p=='XAGUSD' else MK.get(p,(2e-4,.02)); T=[]
    fl=lambda s: b if s>0 else b.assign(o=-b.o,h=-b.l,l=-b.h,c=-b.c)
    for side in (1,-1):
        z=fl(side); B,F,A=base(z); A=np.nan_to_num(A); M=base(fl(-side))[0]; B={'dip '+k:B[k] for k in SG}|{'up '+k:M[k] for k in SG}
        F={k:F[k] for k in ('any','t200','t50')}|{'against200':~F['t200'],'calm':((z.h-z.l).rolling(5).mean()<(z.h-z.l).rolling(60).mean()).to_numpy()}; o,h,l=(O,H,L) if side>0 else (-O,-L,-H); c=z.c.to_numpy(float); need=np.ones(len(c),bool)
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
            if m.sum()<44 or (~m).sum()<15: continue                    # four trades a year or more
            y=np.histogram(t,YR,weights=r)[0]; out.append((len(sd)*sd[0],*k[:-1],str(EXR[k[-1]]),*S_(r[m],t[m]),*S_(r[~m],t[~m]),*y[11:]))
    return out
def job(a):
    g,ro=a; return [(g,*x,ro) for x in sco([y for p in GR[g] for y in one((p,ro))],GR[g])]
if __name__=="__main__":
    t0=time.time(); n='n win avg t loss up yrs lm'.split(); pd.set_option('display.width',250)
    with ProcessPoolExecutor(4) as ex: A=pd.DataFrame([x for r in ex.map(job,[(g,ro) for ro in (0,61) for g in GR]) for x in r],columns=['g','side','sig','f','entry','ex']+n+[a+'2' for a in n]+['y22','y23','y24','y25','y26','roll'])
    A.to_pickle(S+'r12.pkl'); print(len(A),round(time.time()-t0),'s')
    for ro in (0,61):
        a=A[A.roll==ro]; q=a.nlargest(100,'win'); print('REAL' if ro==0 else 'SHUFFLED',len(a),'mean win',a.win.mean().round(1),'| best before 2022',a.win.max().round(1),'| >=70:',(a.win>=70).sum(),'>=60:',(a.win>=60).sum(),'>=50:',(a.win>=50).sum(),'| top 100 before',q.win.mean().round(1),'after',q.win2.mean().round(1),'avg R after',q.avg2.mean().round(3),'loss in wins',q.loss2.mean().round(2))
        z=a[(a.t>2.5)&(a.n>=110)]; print('   t>2.5, 10+ a year:',len(z),'later gained',(z.avg2>0).mean().round(2),'avg',z.avg2.mean().round(3),'win',z.win2.mean().round(1))
    a=A[A.roll==0]; z=a[(a.t>2.5)&(a.n>=110)]; print(z.groupby(['g','side',z.sig.str[:3]]).agg(k=('t','size'),win=('win','mean'),w2=('win2','mean'),old=('avg','mean'),new=('avg2','mean'),up=('up2','mean'),n2=('n2','mean')).query('k>=4').sort_values('new',ascending=False).round(2).head(14).to_string())
    q=z[(z.avg2>0)&(z.up2>=4)&(z.t2>1.5)]; print(q.sort_values('t',ascending=False).drop(columns=['roll','yrs','yrs2']).round(2).head(20).to_string(index=False)); print('highest win rates'); print(a.nlargest(8,'win')[['g','side','sig','f','entry','ex','n','win','avg','n2','win2','avg2']].round(2).to_string(index=False))
