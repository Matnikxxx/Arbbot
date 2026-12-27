import sys,time; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from three import *; from tsc import S_,C
PH=('NSXUSD','SPXUSD','XAUUSD','EURUSD','GBPUSD','USDJPY','AUDUSD','USDCAD','USDCHF','AUDCAD','NZDCAD','EURGBP','AUDNZD','EURCHF','GBPCHF','EURJPY')
@njit
def outs3(o,h,l,live,mins,nxt,end,c,A,sm,tm,T,ent,cost,fin,sg):
    n=len(c); r=np.full(n,np.nan); e=np.zeros(n,np.int64); fi=np.zeros(n,np.int64); pr=T<-100; N=abs(T)-(100 if pr else 0)
    for i in range(60,n-N-2):
        if not sg[i] or not A[i]>0: continue
        a=nxt[i]
        if ent>0:
            lim=c[i]-ent*A[i]; b=a; z=end[i+1]
            while b<z and not (live[b] and l[b]<lim): b+=1
            if b>=z: continue
            en=min(lim,o[b]); a=b
        else: en=o[a]
        sl=en-sm*A[i]; tp=en+tm*A[i]; k=i+1; j=a; px=0.; first=ent>0
        while True:
            if live[j]:
                if l[j]<=sl: px=sl if (first or j==a) else min(sl,o[j]); break
                if h[j]>tp and not first: px=tp if j==a else max(tp,o[j]); break
            first=False
            if j>=end[k]:
                if k-i>=N or (T<0 and not pr and c[k]>c[k-1]) or (pr and c[k]>en+2*cost*abs(en)): px=o[j]; break
                k+=1
            j+=1
        r[i]=((px-en)-abs(en)*(cost+fin*(mins[j]-mins[a])/525600.))/(sm*A[i]); e[i]=j; fi[i]=a
    return r,e,fi
ENH={'now':-1.,'lim.25':.25,'lim.5':.5,'lim.75':.75}
EXH=[(1,.5,2),(1,.5,4),(1.5,.75,4),(1,1,4),(1.5,1,4),(2,1,8),(1,.35,3),(1,9,-103),(1.5,9,-103),(1.5,9,-106),(2,9,-106),(1.5,9,-3),(2,9,-4)]
W=int(sys.argv[2]) if len(sys.argv)>2 else 5
def frame4(p):
    q=pd.read_pickle(S+p+'.pkl'); ny=q.index.tz_convert('America/New_York').tz_localize(None); wd=np.asarray(ny.hour*60+ny.minute); k=(wd>=1200)|(wd<1000); q=q[k]; ny=ny[k]; wd=wd[k]
    day=(ny+pd.Timedelta(hours=6)).normalize(); dn=np.asarray(day.as_unit('ns').asi8)//(86400*10**9); wk=(dn+3)//7; wd_=(dn+3)%7; key=wk if W==5 else wk*10+np.minimum(wd_//W,5//W-1 if 5%W==0 else 5//W); s=np.flatnonzero(np.r_[True,key[1:]!=key[:-1]]); O,H,L,C_=(q[x].to_numpy(float) for x in('open','high','low','close')); e=np.r_[s[1:],len(q)]
    b=pd.DataFrame({'o':O[s],'h':np.maximum.reduceat(H,s),'l':np.minimum.reduceat(L,s),'c':C_[e-1],'n':e-s},index=ny[s]); ok=(b.n>(3000 if W==5 else 1200)).to_numpy(); b=b[ok]; s=s[ok]; e=e[ok]; mins=ny.as_unit('ns').asi8//(60*10**9)
    return b,O,H,L,mins,np.ones(len(q),bool),np.r_[s[1:],len(q)-1],e.clip(max=len(q)-1)      # next candle's first minute; first minute after this candle
def one5(p,roll=0):
    b,O,H,L,mins,live,nxt,end=frame4(p); cost,fin=MK.get(p,(2e-4,.02)); T=[]
    for side in (1,-1):
        z=b if side>0 else b.assign(o=-b.o,h=-b.l,l=-b.h,c=-b.c); B,F,A=base(z); A=np.nan_to_num(A); B={k:B[k] for k in ('rsi<5','rsi<10','3down','20low','band2','drop1','vote2','vote3','vote4')}; m=z.c.rolling(52).mean(); lo=z.c<=z.c.rolling(26).min(); B['60low']=lo.to_numpy(); x=(z.c-z.c.rolling(26).mean())/z.c.rolling(26).std(); B['far2']=(x<-2).to_numpy(); B['far2.5']=(x<-2.5).to_numpy(); B['drop2']=(z.c.diff()<-2*z.h.sub(z.l).rolling(14).mean()).to_numpy()
        F={'any':F['any'],'t20':(z.c>z.c.rolling(20).mean()).to_numpy(),'day up':(z.c>m).to_numpy(),'day down':(z.c<m).to_numpy()}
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
    pd.to_pickle(R,S+f'wk{W}_{roll}.pkl'); print(len(R),round(time.time()-t0))
