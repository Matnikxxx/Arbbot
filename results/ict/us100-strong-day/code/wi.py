import sys,time; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from three import *; from world import M as WM; from tsc import S_,C
PW=('JPXJPY','UKXGBP','FRXEUR','AUXAUD','HKXHKD')
ENW={'now':-1.,'lim.25':.25,'lim.5':.5,'lim.75':.75}; EXW=EX3+[(2.5,9,-5),(1.5,.75,2),(1.5,1,5),(2,1,5)]
def framew(p):
    tz,a,b_,cost,_=WM[p]; q=pd.read_pickle(S+p+'.pkl'); lt=q.index.tz_convert(tz).tz_localize(None); ny=q.index.tz_convert('America/New_York').tz_localize(None); n=np.asarray(ny.hour*60+ny.minute); m=np.asarray(lt.hour*60+lt.minute); live=~((n>=1000)&(n<1200)); k=(m>=a)&(m<b_)&np.asarray(lt.weekday<5); x=q[k]; g=x.groupby(lt[k].normalize()); b=pd.DataFrame({'o':g.open.first(),'h':g.high.max(),'l':g.low.min(),'c':g.close.last(),'n':g.size()}); b=b[b.n>.6*(b_-a)]
    mins=lt.as_unit('ns').asi8//(60*10**9); d=b.index.as_unit('ns').asi8//(60*10**9); end=np.searchsorted(mins,d+b_+5).clip(max=len(q)-1); return b,q,mins,live,end
def onew(p,roll=0):
    b,q,mins,live,end=framew(p); O,H,L=(q[k].to_numpy(float) for k in('open','high','low')); cost,fin=2e-4,.06; T=[]
    for side in (1,-1):
        z=b if side>0 else b.assign(o=-b.o,h=-b.l,l=-b.h,c=-b.c); B,F,A=base(z); A=np.nan_to_num(A); B={k:B[k] for k in ('rsi<5','rsi<10','ibs<.1','ibs<.2','3down','10low','band1.5','band2','drop1','vote2','vote3','vote4')}; F={k:F[k] for k in ('any','t200')}|{'against200':~F['t200']}
        o,h,l=(O,H,L) if side>0 else (-O,-L,-H); c=z.c.to_numpy(float); need=np.ones(len(c),bool)
        for en,ev in ENW.items():
            for x,(sm,tm,TT) in enumerate(EXW):
                r,e,fi=outs3(o,h,l,live,mins,end,end,c,A,float(sm),float(tm),TT,ev,cost,fin,need); g=np.isfinite(r)
                for sn,sv in B.items():
                    for fn,fv in F.items():
                        s=sv&fv; s=np.roll(s,roll) if roll else s; nx=-1; keep=[]
                        for i in np.flatnonzero(s&g).tolist():
                            if fi[i]>nx: keep.append(i); nx=e[i]
                        if keep: k=np.array(keep); T.append((p,side,sn,fn,en,x,mins[fi[k]],mins[e[k]],r[k].astype('f4')))
    return T
if __name__=="__main__":
    t0=time.time(); roll=int(sys.argv[1]) if len(sys.argv)>1 else 0
    with ProcessPoolExecutor(4) as ex: R=[x for r in ex.map(onew,PW,[roll]*len(PW)) for x in r]
    pd.to_pickle(R,S+f'wi{roll}.pkl'); print(len(R),round(time.time()-t0))
    if not roll:
        for ex_,en in (((2.5,9,-5),'lim.5'),((1.5,9,-110),'lim.5')):
            for p in PW:
                x=[t for t in R if t[:6]==(p,1,'vote3','any',en,EXW.index(ex_))][0]; r,t=x[8].astype(float),x[7]; print(p,ex_,'old',[round(float(v),2) for v in S_(r[t<C],t[t<C])],'new',[round(float(v),2) for v in S_(r[t>=C],t[t>=C])])
