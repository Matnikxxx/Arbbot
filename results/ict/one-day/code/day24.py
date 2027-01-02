# one order a day (at the market, or a limit below the close), out within 24 hours and before the weekend. Chosen on 2011-2019, read on 2020-2026
import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from day4 import *
EX6=list(itertools.product((.5,1.,2.,3.),(.05,.1,.15,.2,.35,.5))); DX6=(-9.,.1,.25,.5,.75,1.,1.25,1.5)          # -9: bought at the market
@njit
def simd(o,h,l,mins,live,last,nxt,end,c,A,ent,sm,tm,cost,fin,hold):
    n=len(c); r=np.full(n,np.nan,np.float32); e=np.zeros(n,np.int64); fi=np.zeros(n,np.int64)
    for i in range(210,n-2):
        if not A[i]>0: continue
        lim=c[i]-ent*A[i]; b=nxt[i]; z=end[i+1]
        while b<z and not (live[b] and l[b]<lim): b+=1
        if b>=z: continue
        en=min(lim,o[b]); sl=en-sm*A[i]; tp=en+tm*A[i]; j=b; t2=mins[b]+hold; z2=last[b]
        if z2-b<30: continue
        while True:
            if j>=z2 or mins[j]>=t2: px=o[j]; break
            if l[j]<=sl: px=sl if j==b else min(sl,o[j]); break
            if j>b and live[j] and h[j]>tp: px=max(tp,o[j]); break
            j+=1
        r[i]=((px-en)-abs(en)*(cost+fin/365*(mins[j]-mins[b])/1440))/(sm*A[i]); e[i]=j; fi[i]=b
    return r,e,fi
@njit
def flat(idx,r,e,fi):                                             # one trade at a time; each order is gone before the next is placed
    k=np.zeros(len(idx),np.bool_); nx=-1
    for a in range(len(idx)):
        i=idx[a]
        if fi[i]>nx: k[a]=True; nx=e[i]
    return idx[k]
def sigs24(B,M,n): return {'every day':np.ones(n,bool)}|{'dip '+k:np.asarray(v,bool) for k,v in B.items()}|{'up '+k:np.asarray(M[k],bool) for k in('ibs<.2','2down','rsi<10','10low','band1.5','drop.75','vote2','vote3')}
def setup(p):
    b,q,mins,live,now,nxt,end=frame(p); O,H,Lo=(q[k].to_numpy(float) for k in('open','high','low')); ny=q.index.tz_convert('America/New_York').tz_localize(None); m=np.asarray(ny.hour*60+ny.minute)
    d=np.flatnonzero(np.r_[np.diff(mins),9999]>600); last=d[np.minimum(np.searchsorted(d,np.arange(len(O))),len(d)-1)]                                  # last bar before a weekend or holiday
    return b,O,H,Lo,mins,~((m>=1000)&(m<1200)),last,(now if p in IDX else nxt),end
def jobf(a):
    p,c0=a; b,O,H,Lo,mins,lv,last,nx0,end=setup(p); cost,fin=MK.get(p,(2e-4,.02)) if c0 else (0.,0.); K=[];SS=[];NN=[];WW=[];LL=[]
    for side in (1,-1):
        fl=lambda s:b if s>0 else b.assign(o=-b.o,h=-b.l,l=-b.h,c=-b.c); B,F,A=base(fl(side)); M=base(fl(-side))[0]; A=np.nan_to_num(A); o,h,l=(O,H,Lo) if side>0 else (-O,-Lo,-H); c=fl(side).c.to_numpy(float); SG_=sigs24(B,M,len(b)); FF={'any':np.ones(len(b),bool),'t200':np.asarray(F['t200'],bool)}; FF['against200']=~FF['t200']
        ix={(ro,sn,fn):np.flatnonzero(np.roll(s&f,ro)) for ro in (0,61) for sn,s in SG_.items() for fn,f in FF.items()}
        for ent in DX6:
            for x,(sm,tm) in enumerate(EX6):
                r,e,fi=simd(o,h,l,mins,lv,last,nx0,end,c,A,ent,sm,tm,cost,fin,1440); mo=(mins[e]*60).astype('datetime64[s]').astype('datetime64[M]').astype(int)-492; g=np.isfinite(r)&(mo>=0)&(mo<NM)
                for kk,i in ix.items():
                    i=flat(i[g[i]],r,e,fi); K.append((kk[0],side,*kk[1:],ent,x)); SS.append(np.bincount(mo[i],r[i],NM).astype('f4')); NN.append(np.bincount(mo[i],minlength=NM).astype('u1')); WW.append(np.bincount(mo[i],r[i]>0,NM).astype('u1')); LL.append(np.bincount(mo[i],np.minimum(r[i],0),NM).astype('f4'))
    np.savez(S+f'd24_{p}_{c0}.npz',s=np.array(SS),n=np.array(NN),w=np.array(WW),l=np.array(LL)); pd.to_pickle(K,S+'d24_keys.pkl'); return p
if __name__=="__main__":
    t0=time.time()
    with ProcessPoolExecutor(4) as ex:
        for p in ex.map(jobf,[(p,int(sys.argv[2])) for p in sys.argv[1].split(',')]): print(p,round(time.time()-t0),flush=True)
