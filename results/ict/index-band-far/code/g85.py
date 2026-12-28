import sys,time,itertools; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from nine import *
@njit
def outp(o,h,l,live,mins,nxt,end,c,A,sm,N,ent,th,bail,cost,fin,sg):          # leave on the first close th ranges above the entry; from day `bail` on, any better close will do
    n=len(c); r=np.full(n,np.nan); e=np.zeros(n,np.int64); fi=np.zeros(n,np.int64)
    for i in range(210,n-N-2):
        if not sg[i] or not A[i]>0: continue
        a=nxt[i]; lim=c[i]-ent*A[i]; b=a; z=end[i+1]
        while b<z and not (live[b] and l[b]<lim): b+=1
        if b>=z: continue
        en=min(lim,o[b]); a=b; sl=en-sm*A[i]; k=i+1; j=a; px=0.; first=True
        while True:
            if live[j] and l[j]<=sl: px=sl if first else min(sl,o[j]); break
            first=False
            if j>=end[k]:
                if k-i>=N or c[k]>en+2*cost*abs(en)+th*A[i] or (k-i>=bail and c[k]>c[k-1]): px=o[j]; break
                k+=1
            j+=1
        r[i]=((px-en)-abs(en)*(cost+fin*(mins[j]-mins[a])/525600.))/(sm*A[i]); e[i]=j; fi[i]=a
    return r,e,fi
SGS=('vote2','vote3','vote4','10low','20low','band1.5','band2','ibs<.1','rsi<5','rsi<10','drop1','5low+ibs')
def pre(p):
    b,q,mins,live,now,nxt,end=frame(p); return b,q,mins,live,(now if p in IDX else nxt),end
def job85(a):
    p,ro=a; b,q,mins,live,nx0,end=pre(p); O,H,L=(q[k].to_numpy(float) for k in('open','high','low')); cost,fin=MK.get(p,(2e-4,.02)); B,F,A=base(b); A=np.nan_to_num(A); c=b.c.to_numpy(float); T={}; need=np.ones(len(c),bool)
    for ent,sm,N,th,bail in itertools.product((.25,.5,.75,1.,1.25),(1.,1.5,2.,3.),(3,5,8,10),(0.,.15,.3,.5),(2,3,99)):
        r,e,fi=outp(O,H,L,live,mins,nx0,end,c,A,sm,N,ent,th,bail,cost,fin,need); g=np.isfinite(r)
        for sn in SGS:
            for fn in ('any','t200'):
                s=B[sn]&F[fn]; s=np.roll(s,ro) if ro else s; nx=-1; keep=[]
                for i in np.flatnonzero(s&g).tolist():
                    if fi[i]>nx: keep.append(i); nx=e[i]
                k=np.array(keep,int); T[(sn,fn,ent,sm,N,th,bail)]=(mins[e[k]],r[k])
    return p,ro,T
if __name__=="__main__":
    t0=time.time(); PS=('NSXUSD','SPXUSD','XAUUSD')
    with ProcessPoolExecutor(4) as ex: R={(p,ro):T for p,ro,T in ex.map(job85,[(p,ro) for ro in (0,61,137) for p in PS])}
    out=[]
    for ro in (0,61,137):
        for g,ps in (('US100+US500',PS[:2]),('US100',PS[:1]),('US500',PS[1:2]),('gold+indexes',PS)):
            for k in R[PS[0],0]:
                t=np.concatenate([R[p,ro][k][0] for p in ps]); r=np.concatenate([R[p,ro][k][1] for p in ps]); m=t<C
                if m.sum()>=40 and (~m).sum()>=12: out.append((ro,g,*k,*S_(r[m],t[m]),*S_(r[~m],t[~m]),*np.histogram(t,YR,weights=r)[0][11:]))
    n='n win avg t loss up yrs lm'.split(); A=pd.DataFrame(out,columns='roll g sig f ent stop N th bail'.split()+n+[x+'2' for x in n]+['y22','y23','y24','y25','y26']); A.to_pickle(S+'g85.pkl'); print(len(A),round(time.time()-t0),'s'); pd.set_option('display.width',260)
    for ro in (0,61,137):
        a=A[A.roll==ro]
        for w,l in ((85,2),(82,2)): q=a[(a.win>=w)&(a.loss<=l)]; print('REAL' if ro==0 else 'SHUF',len(a),f'{w}%+ loss<={l}:',len(q),'later',round(q.win2.mean(),1),round(q.loss2.mean(),2),round(q.avg2.mean(),3),'kept',((q.win2>=w)&(q.loss2<=l)).sum(),'within 2 points/0.2',((q.win2>=w-2)&(q.loss2<=l+.2)).sum())
    a=A[(A.roll==0)&(A.win>=85)&(A.loss<=2)]; print(a.groupby(['g','sig','f','ent','stop']).agg(k=('t','size'),n=('n','mean'),win=('win','mean'),loss=('loss','mean'),avg=('avg','mean'),t=('t','mean'),n2=('n2','mean'),w2=('win2','mean'),l2=('loss2','mean'),a2=('avg2','mean')).round(2).sort_values('n',ascending=False).head(40).to_string())
