import sys,time,itertools; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from g85 import *
def job70(a):
    p,ro=a; b,q,mins,live,nx0,end=pre(p); O,H,L=(q[k].to_numpy(float) for k in('open','high','low')); cost,fin=MK.get(p,(2e-4,.02)); B,F,A=base(b); A=np.nan_to_num(A); c=b.c.to_numpy(float); T={}; need=np.ones(len(c),bool); ib=((b.c-b.l)/(b.h-b.l)).to_numpy(); r_=b.c.diff().to_numpy()
    Z={'ibs<.1':ib<.1,'ibs<.15':ib<.15,'ibs<.2':ib<.2,'ibs<.25':ib<.25,'ibs<.3':ib<.3,'2down':B['2down'],'down&ibs<.3':(r_<0)&(ib<.3),'vote2':B['vote2'],'drop.75':B['drop.75'],'10low':B['10low']}
    Z={(n,w):(s&~B['vote3'] if w=='not1' else s) for n,s in Z.items() for w in ('all','not1')}
    for ent,sm,N,th in itertools.product((.1,.25,.5),(1.,1.5,2.,3.),(3,5,10),(0.,.25,.5,.75)):
        r,e,fi=outp(O,H,L,live,mins,nx0,end,c,A,sm,N,ent,th,99,cost,fin,need); g=np.isfinite(r)
        for (sn,w),s0 in Z.items():
            for fn in ('any','t200'):
                s=s0&F[fn]; s=np.roll(s,ro) if ro else s; nx=-1; keep=[]
                for i in np.flatnonzero(s&g).tolist():
                    if fi[i]>nx: keep.append(i); nx=e[i]
                k=np.array(keep,int); T[(sn,w,fn,ent,sm,N,th)]=(mins[e[k]],r[k])
    return p,ro,T
if __name__=="__main__":
    t0=time.time(); PS=('NSXUSD','SPXUSD','XAUUSD'); n='n win avg t loss up yrs lm'.split(); out=[]
    with ProcessPoolExecutor(4) as ex: R={(p,ro):T for p,ro,T in ex.map(job70,[(p,ro) for ro in (0,61,137) for p in PS])}
    for ro in (0,61,137):
        for g,ps in (('US100+US500',PS[:2]),('US100',PS[:1]),('gold+indexes',PS)):
            for k in R[PS[0],0]:
                t=np.concatenate([R[p,ro][k][0] for p in ps]); r=np.concatenate([R[p,ro][k][1] for p in ps]); m=t<C
                if m.sum()>=250 and (~m).sum()>=100: out.append((ro,g,*k,*S_(r[m],t[m]),*S_(r[~m],t[~m]),*np.histogram(t,YR,weights=r)[0][11:]))
    A=pd.DataFrame(out,columns='roll g sig w f ent stop N th'.split()+n+[x+'2' for x in n]+['y22','y23','y24','y25','y26']); A.to_pickle(S+'g70.pkl'); print(len(A),round(time.time()-t0),'s'); pd.set_option('display.width',260)
    for w in ('all','not1'):
        for ro in (0,61,137): a=A[(A.roll==ro)&(A.w==w)]; q=a[(a.win>=70)&(a.t>2)]; print(w,'REAL' if not ro else 'SHUF',len(a),'70%+ t>2:',len(q),'later win',round(q.win2.mean(),1),'avg',round(q.avg2.mean(),3),'gained',round((q.avg2>0).mean(),2))
    a=A[(A.roll==0)&(A.w=='not1')&(A.win>=70)]; print(a.groupby(['g','sig','f']).agg(k=('t','size'),n=('n','mean'),n2=('n2','mean'),win=('win','mean'),w2=('win2','mean'),avg=('avg','mean'),a2=('avg2','mean'),t=('t','mean'),t2=('t2','mean')).sort_values('t',ascending=False).round(2).head(25).to_string())
    print(a.sort_values('t',ascending=False)['g sig f ent stop N th n win avg t loss up n2 win2 avg2 t2 loss2 up2 y22 y23 y24 y25 y26'.split()].head(35).round(2).to_string(index=False))
