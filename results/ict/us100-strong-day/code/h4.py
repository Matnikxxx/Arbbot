import sys,time; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from three import *; from tsc import S_,C
PH=('NSXUSD','SPXUSD','XAUUSD','EURUSD','GBPUSD','USDJPY','AUDUSD','USDCAD','USDCHF','AUDCAD','NZDCAD','EURGBP','AUDNZD','EURCHF','GBPCHF','EURJPY')
ENH={'now':-1.,'lim.5':.5,'lim1':1.,'lim1.5':1.5}
EXH=[(1.5,.75,6),(1.5,1,12),(2,1,12),(2,1.5,12),(3,1,12),(3,1.5,24),(2,9,-112),(3,9,-112),(3,9,-130),(2.5,9,-12),(3,9,-12),(4,9,-130)]
def frame4(p):
    q=pd.read_pickle(S+p+'.pkl'); ny=q.index.tz_convert('America/New_York').tz_localize(None); wd=np.asarray(ny.hour*60+ny.minute); k=(wd>=1200)|(wd<1000); q=q[k]; ny=ny[k]; wd=wd[k]
    blk=np.where(wd>=1200,0,np.minimum(wd//240,3)+1); day=(ny+pd.Timedelta(hours=6)).normalize(); key=day.as_unit('ns').asi8//(60*10**9)*10+blk; s=np.flatnonzero(np.r_[True,key[1:]!=key[:-1]]); O,H,L,C_=(q[x].to_numpy(float) for x in('open','high','low','close')); e=np.r_[s[1:],len(q)]
    b=pd.DataFrame({'o':O[s],'h':np.maximum.reduceat(H,s),'l':np.minimum.reduceat(L,s),'c':C_[e-1],'n':e-s},index=ny[s]); ok=(b.n>100).to_numpy(); b=b[ok]; s=s[ok]; e=e[ok]; mins=ny.as_unit('ns').asi8//(60*10**9)
    return b,O,H,L,mins,np.ones(len(q),bool),np.r_[s[1:],len(q)-1],e.clip(max=len(q)-1)      # next candle's first minute; first minute after this candle
def one5(p,roll=0):
    b,O,H,L,mins,live,nxt,end=frame4(p); cost,fin=MK.get(p,(2e-4,.02)); T=[]
    for side in (1,-1):
        z=b if side>0 else b.assign(o=-b.o,h=-b.l,l=-b.h,c=-b.c); B,F,A=base(z); A=np.nan_to_num(A); B={k:B[k] for k in ('rsi<5','rsi<10','3down','20low','band2','drop1','vote2','vote3','vote4')}; m=z.c.rolling(1000).mean(); lo=z.c<=z.c.rolling(60).min(); B['60low']=lo.to_numpy(); x=(z.c-z.c.rolling(60).mean())/z.c.rolling(60).std(); B['far2']=(x<-2).to_numpy(); B['far2.5']=(x<-2.5).to_numpy(); B['drop2']=(z.c.diff()<-2*z.h.sub(z.l).rolling(14).mean()).to_numpy()
        F={'any':F['any'],'t200':F['t200'],'against200':~F['t200'],'day up':(z.c>m).to_numpy(),'day down':(z.c<m).to_numpy()}
        o,h,l=(O,H,L) if side>0 else (-O,-L,-H); c=z.c.to_numpy(float); need=np.ones(len(c),bool) if roll else np.logical_or.reduce(list(B.values()))
        for en,ev in ENH.items():
            for x,(sm,tm,TT) in enumerate(EXH):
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
    with ProcessPoolExecutor(4) as ex: R=[x for r in ex.map(one5,PH,[roll]*len(PH)) for x in r]
    pd.to_pickle(R,S+f'h4{roll}.pkl'); print(len(R),round(time.time()-t0))
