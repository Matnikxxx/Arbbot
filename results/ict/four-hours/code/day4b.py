# one resting order a day at a distance from the close, at most 4 hours in the trade. Same split as day4.py
import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from day4 import *
EX5=list(itertools.product((.25,.5,1.,2.),(.05,.1,.2,.35,.5,9.))); DX=(.1,.25,.5,.75,1.,1.25,1.5)
@njit
def simd(o,h,l,mins,live,last,nxt,end,c,A,ent,sm,tm,cost,hold):
    n=len(c); r=np.full(n,np.nan,np.float32); e=np.zeros(n,np.int64); fi=np.zeros(n,np.int64)
    for i in range(210,n-2):
        if not A[i]>0: continue
        lim=c[i]-ent*A[i]; b=nxt[i]; z=end[i+1]
        while b<z and not (live[b] and l[b]<lim): b+=1
        if b>=z: continue
        en=min(lim,o[b]); sl=en-sm*A[i]; tp=en+tm*A[i]; j=b; t2=mins[b]+hold; z2=last[b]
        while True:
            if j>=z2 or mins[j]>=t2: px=o[j]; break
            if l[j]<=sl: px=sl if j==b else min(sl,o[j]); break
            if j>b and h[j]>tp: px=max(tp,o[j]); break
            j+=1
        if z2<=b: continue
        r[i]=((px-en)-abs(en)*cost)/(sm*A[i]); e[i]=j; fi[i]=b
    return r,e,fi
def jobe(p):
    b,q,mins,live,now,nxt,end=frame(p); nx0=now if p in IDX else nxt; O,H,Lo=(q[k].to_numpy(float) for k in('open','high','low')); ny=q.index.tz_convert('America/New_York').tz_localize(None); m=np.asarray(ny.hour*60+ny.minute); dead=(m>=(970 if p in IDX else 995))&(m<1200); d=np.flatnonzero(dead|(np.r_[np.diff(mins),9999]>45)); last=d[np.minimum(np.searchsorted(d,np.arange(len(O))),len(d)-1)]; lv=~dead; cost=MK.get(p,(2e-4,.02))[0]; T={}
    for side in (1,-1):
        fl=lambda s:b if s>0 else b.assign(o=-b.o,h=-b.l,l=-b.h,c=-b.c); B,F,A=base(fl(side)); M=base(fl(-side))[0]; A=np.nan_to_num(A); o,h,l=(O,H,Lo) if side>0 else (-O,-Lo,-H); c=fl(side).c.to_numpy(float)
        SG_={'every day':np.ones(len(b),bool)}|{'dip '+k:B[k] for k in('ibs<.1','ibs<.2','ibs<.3','2down','3down','rsi<10','rsi<20','10low','band1.5','drop.75','vote2','vote3')}|{'up '+k:M[k] for k in('ibs<.2','2down','rsi<10','10low','band1.5','drop.75','vote2','vote3')}
        for ent in DX:
            for x,(sm,tm) in enumerate(EX5):
                r,e,fi=simd(o,h,l,mins,lv,last,nx0,end,c,A,ent,sm,tm,cost,240); mo=(mins[np.minimum(e,len(mins)-1)]*60).astype('datetime64[s]').astype('datetime64[M]').astype(int)-492
                for ro in (0,61):
                    for sn,s in SG_.items():
                        for fn in ('any','t200','against200'):
                            f=F['t200'] if fn=='t200' else ~F['t200'] if fn=='against200' else F['any']; y=s&f; y=np.roll(y,ro) if ro else y; i=np.flatnonzero(y&np.isfinite(r)); i=i[(mo[i]>=0)&(mo[i]<NM)]; T[(ro,side,sn,fn,ent,x)]=(np.bincount(mo[i],r[i],NM).astype('f4'),np.bincount(mo[i],minlength=NM),np.bincount(mo[i],r[i]>0,NM))
    return p,T
if __name__=="__main__":
    with ProcessPoolExecutor(4) as ex: R=dict(ex.map(jobe,MK4))
    GG={p:[p] for p in MK4}|{'US100+US500':MK4[:2],'indexes+gold':MK4[:3],'majors':MK4[3:8],'crosses':MK4[8:],'linked3':['AUDCAD','NZDCAD','EURGBP'],'indexes+linked3':['NSXUSD','SPXUSD','AUDCAD','NZDCAD','EURGBP'],'all':MK4}; ks=list(R[MK4[0]]); out=[]
    for g,ps in GG.items():
        for sides in ((1,),(-1,),(1,-1)):
            kk=[k for k in ks if k[1]==1]; get=lambda j:sum(np.stack([R[p][(k[0],sd,*k[2:])][j] for k in kk]) for p in ps for sd in sides); s,n,w=get(0),get(1),get(2)
            f=lambda a,b:(n[:,a:b].sum(1),100*w[:,a:b].sum(1)/np.maximum(n[:,a:b].sum(1),1),s[:,a:b].sum(1)/np.maximum(n[:,a:b].sum(1),1),s[:,a:b].sum(1)/np.sqrt((s[:,a:b]**2).sum(1)+1e-9)); a,b=f(0,108),f(108,191)
            x=pd.DataFrame(dict(zip('n win avg t n2 win2 avg2 t2'.split(),(*a,*b)))); yy=[(i,min(i+12,191)) for i in range(108,192,12)]; x['up']=sum((s[:,i:j].sum(1)>0).astype(int) for i,j in yy); L_=np.stack([(s[:,i:j]<0).sum(1) for i,j in yy],1); x['lmax'],x['lmean']=L_.max(1),L_.mean(1); x['m4']=(n[:,108:190]>=4).mean(1); x['rpm']=s[:,108:190].mean(1)
            x[['roll','side','sig','f','dist','x']]=kk; x['side']=len(sides)*sides[0]; x.insert(0,'g',g); out.append(x)
    A=pd.concat(out,ignore_index=True); A['ex']=A.x.map(lambda i:str(EX5[i])); A.to_pickle(S+'d4b.pkl'); A=A[(A.n>=100)&(A.n2>=80)]; F4=A[A.n2>=232]; pd.set_option('display.width',250); c='g side sig f dist ex n win avg t n2 win2 avg2 t2 up lmax lmean m4 rpm'.split()
    for l,X in (('80+ trades',A),('4 a month on average',F4)):
        for r in (0,61): a=X[X.roll==r]; q=a[(a.win>=80)&(a.t>2)]; print(l,'REAL' if not r else 'SHUF',len(a),'| 85% before 2020:',(a.win>=85).sum(),'| 80%+ & t>2:',len(q),'later win',round(q.win2.mean(),1),'avg',round(q.avg2.mean(),3),'| t>3:',(a.t>3).sum(),'later avg',round(a[a.t>3].avg2.mean(),3),'| HINDSIGHT 85% & 7 up:',((a.win2>=85)&(a.up==7)).sum(),'& <=2 losing:',((a.win2>=85)&(a.up==7)&(a.lmax<=2)).sum(),'any win 7 up <=3:',((a.up==7)&(a.lmax<=3)).sum(),'best R a month with 7 up:',round(a[a.up==7].rpm.max(),2))
    a=F4[F4.roll==0]
    for l,q in (('best t before 2020, 4+ a month',a.sort_values('t',ascending=False)),('80%+ both',a[(a.win>=80)&(a.win2>=80)].sort_values('t2',ascending=False)),('fewest losing months',a[a.up==7].sort_values(['lmax','lmean'])),('most R a month, 7 up',a[a.up==7].sort_values('rpm',ascending=False))): print(l); print(q[c].head(10).round(3).to_string(index=False))
