# intraday rules, at most 4 hours in a trade. Chosen on 2011-2019, read on 2020-2026. Unit: the 14-day average daily range known at the last finished day
import sys,time,itertools; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); sys.path.insert(0,'/home/user/Arbbot/results/ict/two-decades/code'); from nine import *; import long as L
MK4=('NSXUSD','SPXUSD','XAUUSD','EURUSD','GBPUSD','USDJPY','AUDUSD','USDCAD','AUDCAD','EURGBP','NZDCAD','AUDNZD'); NM=192                        # months 2011-01 .. 2026-12
EX4=list(itertools.product((.5,1.,2.),(.1,.2,.35,9.))); EN4=(0.,.1); WIN={'all':(0,1440),'asia':(1200,1620),'london':(180,570),'ny am':(570,720),'ny pm':(720,960)}
@njit
def sim(o,h,l,mins,last,ai,c,A,sg,ent,sm,tm,cost):                     # last: index of the forced exit before the session gap
    n=len(ai); r=np.full(n,np.nan,np.float32); e=np.zeros(n,np.int64); fi=np.zeros(n,np.int64)
    for q in range(n):
        a=ai[q]
        if not sg[q] or not A[q]>0 or a>=len(o)-2: continue
        z=last[a]
        if z-a<30: continue
        if ent>0:
            lim=c[q]-ent*A[q]; b=a; t1=mins[a]+60
            while b<z and mins[b]<t1 and not l[b]<lim: b+=1
            if b>=z or mins[b]>=t1: continue
            en=min(lim,o[b])
        else: b=a; en=o[a]
        sl=en-sm*A[q]; tp=en+tm*A[q]; t2=mins[b]+240; j=b
        while True:
            if j>=z or mins[j]>=t2: px=o[j]; break
            if l[j]<=sl: px=sl if j==b else min(sl,o[j]); break
            if h[j]>tp and not (j==b and ent>0): px=tp if j==b else max(tp,o[j]); break
            j+=1
        r[q]=((px-en)-abs(en)*cost)/(sm*A[q]); e[q]=j; fi[q]=b
    return r,e,fi
@njit
def book(idx,r,e,fi,mo,NM,rk):
    s=np.zeros(NM,np.float32); n=np.zeros(NM,np.uint8); w=np.zeros(NM,np.uint8); nx=-1
    for i in idx[np.argsort(rk[idx])]:                              # in order of filling, not of signalling
        if r[i]==r[i] and fi[i]>nx:
            nx=e[i]; m=mo[i]
            if 0<=m<NM: s[m]+=r[i]; n[m]=min(255,n[m]+1); w[m]+=r[i]>0
    return s,n,w
def rank(fi,lim): x=np.empty(len(fi),np.int64); x[np.lexsort((-lim,fi))]=np.arange(len(fi)); return x   # same minute: the higher limit fills first
def prep(p,tf):
    b,q,mins,live,now,nxt,end=frame(p); O,H,Lo,Cl=(q[k].to_numpy(float) for k in('open','high','low','close')); ny=q.index.tz_convert('America/New_York').tz_localize(None).as_unit('ns'); m=np.asarray(ny.hour*60+ny.minute)
    stop_=970 if p in IDX else 995; dead=(m>=stop_)&(m<1200); d=np.flatnonzero(dead|(np.r_[np.diff(mins),9999]>45)); last=d[np.minimum(np.searchsorted(d,np.arange(len(O))),len(d)-1)]
    k=(ny+pd.Timedelta('4h')).floor(f'{tf}min')-pd.Timedelta('4h'); cut=np.flatnonzero(np.r_[k[1:]!=k[:-1],True]); st=np.r_[0,cut[:-1]+1]
    z=pd.DataFrame({'o':O[st],'h':np.maximum.reduceat(H,st),'l':np.minimum.reduceat(Lo,st),'c':Cl[cut]}); ai=np.minimum(cut+1,len(O)-1); tod=(m[st]+tf)%1440; ok=~dead[ai]&~dead[st]
    di=np.searchsorted(end,ai,'right')-1; return b,O,H,Lo,mins,last,z,ai,tod,ok,di
def jobd(a):
    p,tf,ro=a; b,O,H,Lo,mins,last,z0,ai,tod,ok,di=prep(p,tf); cost=MK.get(p,(2e-4,.02))[0]; g=di>=210; dd=np.maximum(di,0); mo=((ai*0+mins[ai])*60).astype('datetime64[s]').astype('datetime64[M]').astype(int)-492; K=[];SS=[];NN=[];WW=[]
    for side in (1,-1):
        z=z0 if side>0 else pd.DataFrame({'o':-z0.o,'h':-z0.l,'l':-z0.h,'c':-z0.c}); db=b if side>0 else b.assign(o=-b.o,h=-b.l,l=-b.h,c=-b.c); o,h,l=(O,H,Lo) if side>0 else (-O,-Lo,-H)
        mir=pd.DataFrame({'o':-z.o,'h':-z.l,'l':-z.h,'c':-z.c}); B,F,A=base(db); A=np.nan_to_num(A)[dd]*g; c=z.c.to_numpy(float); V2=base(db.assign(o=-db.o,h=-db.l,l=-db.h,c=-db.c))[0]
        S4={'dip '+k:v.to_numpy(bool) for k,v in L.signals(z).items()}|{'up '+k:v.to_numpy(bool) for k,v in L.signals(mir).items()}
        h1,h4=max(1,60//tf),240//tf
        for nm,lag,x in (('1h',h1,.2),('1h',h1,.35),('4h',h4,.4),('4h',h4,.7)): dl=(c-np.r_[np.full(lag,np.nan),c[:-lag]])/np.where(A>0,A,np.nan); S4[f'dip {nm} {x}']=dl<-x; S4[f'up {nm} {x}']=dl>x
        pl,ph=db.l.to_numpy(float)[dd],db.h.to_numpy(float)[dd]; S4['dip below day low']=c<pl; S4['up above day high']=c>ph
        FF={'any':g,'t200':F['t200'][dd]&g,'against200':~F['t200'][dd]&g,'day vote2':B['vote2'][dd]&g,'day strong':V2['vote3'][dd]&g}
        sg={}
        for (sn,s),(fn,f) in itertools.product(S4.items(),FF.items()):
            x=s&f; x=np.roll(x,ro*(1440//tf)*5//7) if ro else x; x=x&ok&g
            for wn,(u,v) in WIN.items(): i=np.flatnonzero(x&((tod>=u)&(tod<v)|(tod+1440>=u)&(tod+1440<v))); sg[(sn,fn,wn)]=i
        need=np.zeros(len(c),bool)
        for i in sg.values(): need[i]=True
        for ent in EN4:
            for x,(sm,tm) in enumerate(EX4):
                r,e,fi=sim(o,h,l,mins,last,ai,c,A,need,ent,sm,tm,cost); rk=rank(fi,c-ent*A) if x==0 else rk
                for kk,i in sg.items(): s,n,w=book(i,r,e,fi,mo,NM,rk); K.append((side,*kk,ent,x)); SS.append(s); NN.append(n); WW.append(w)
    f=S+f'd4_{p}_{tf}_{ro}.npz'; np.savez(f,s=np.array(SS),n=np.array(NN),w=np.array(WW)); pd.to_pickle(K,S+f'd4_keys_{tf}.pkl'); return p,tf,ro,len(K)
if __name__=="__main__":
    tf=int(sys.argv[1]); ps=sys.argv[2].split(',') if len(sys.argv)>2 else MK4; t0=time.time()
    with ProcessPoolExecutor(4) as ex:
        for x in ex.map(jobd,[(p,tf,ro) for p in ps for ro in (0,61)]): print(*x,round(time.time()-t0),flush=True)
