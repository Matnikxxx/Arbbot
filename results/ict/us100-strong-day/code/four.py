import sys,time; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from three import *; from fresh import raw,FX; from tsc import S_,C

PM4=('XAUUSD','NSXUSD','SPXUSD','EURUSD','GBPUSD','USDJPY','AUDUSD','USDCAD','USDCHF','EURJPY','GBPCHF')
EN4={'now':-1.,'lim.25':.25,'lim.5':.5,'lim.75':.75}
EX4=[(1,.5,3),(1,.5,8),(1,1,5),(1.5,.75,3),(1.5,.75,8),(1.5,1,5),(1.5,1.5,10),(2,1,5),(2,1,10),(2,1.5,10),(2,2,10),(1.5,9,-105),(1.5,9,-110),(2,9,-105),(2,9,-110),(1.5,9,-5),(2,9,-5)]
def go_with(z):                                                       # signs of strength for a buy; sells use the mirrored prices
    c=z.c; r=c.diff(); R=z.h-z.l; atr=R.rolling(14).mean(); top=(c-z.l)/R; up=r>0; sd=c.rolling(20).std(); m=c.rolling(20).mean(); hh=lambda n:c>=c.rolling(n).max()
    B={'10high':hh(10),'20high':hh(20),'55high':hh(55),'top':top>.8,'3up':up&up.shift(fill_value=False)&up.shift(2,fill_value=False),'bigup':r>.75*atr,'band':c>m+1.5*sd,'breaks week':c>z.h.rolling(5).max().shift(),'inside':(z.h<z.h.shift())&(z.l>z.l.shift()),'narrow':R<=R.rolling(7).min(),'outside':(z.l<z.l.shift())&(c>z.h.shift()),'20day up':c>c.shift(20)+2*atr,'dip in run':(c.rolling(3).max()>=c.rolling(20).max())&~hh(3)&~up,'first down':(~up)&up.shift(fill_value=False)&up.shift(2,fill_value=False)}
    v=sum(B[k].astype(int) for k in ('20high','top','3up','bigup','band','breaks week')); B|={f'strong{k}':v>=k for k in (2,3,4)}
    F={'any':c==c,'t200':c>c.rolling(200).mean(),'t50':c>c.rolling(50).mean(),'both':(c>c.rolling(200).mean())&(c.rolling(50).mean()>c.rolling(200).mean()),'against200':c<c.rolling(200).mean(),'calm':R.rolling(5).mean()<R.rolling(60).mean()}
    return {k:x.fillna(False).to_numpy(bool) for k,x in B.items()},{k:x.to_numpy(bool) for k,x in F.items()},atr.to_numpy()
def one4(p,roll=0):
    raw(p,FX.get(p)) if not Path(S+p+'.pkl').exists() else None
    b,q,mins,live,now,nxt,end=frame(p); nxt=now if p in IDX else nxt; O,H,L=(q[k].to_numpy(float) for k in('open','high','low')); cost,fin=MK.get(p,(2e-4,.02)); T=[]
    for side in (1,-1):
        z=b if side>0 else b.assign(o=-b.o,h=-b.l,l=-b.h,c=-b.c); B,F,A=go_with(z); o,h,l=(O,H,L) if side>0 else (-O.copy(),-L,-H); c=z.c.to_numpy(float); need=np.ones(len(c),bool)
        for en,ev in EN4.items():
            for x,(sm,tm,TT) in enumerate(EX4):
                r,e,fi=outs3(o,h,l,live,mins,nxt,end,c,A,float(sm),float(tm),TT,ev,cost,fin,need); g=np.isfinite(r)
                for sn,sv in B.items():
                    for fn,fv in F.items():
                        s=sv&fv; s=np.roll(s,roll) if roll else s; nx=-1; keep=[]
                        for i in np.flatnonzero(s&g).tolist():
                            if fi[i]>nx: keep.append(i); nx=e[i]
                        if keep: k=np.array(keep); T.append((p,side,sn,fn,en,x,mins[fi[k]],mins[e[k]],r[k].astype('f4')))
    return T
if __name__=="__main__":
    t0=time.time(); roll=int(sys.argv[1]) if len(sys.argv)>1 else 0
    with ProcessPoolExecutor(4) as ex: R=[x for r in ex.map(one4,PM4,[roll]*len(PM4)) for x in r]
    pd.to_pickle(R,S+f'four{roll}.pkl'); print(len(R),round(time.time()-t0))
