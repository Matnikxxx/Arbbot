# fixed 1:2 and 1:3 on 4-hour, 1-hour and 15-minute bars. A stop is counted before a target in one bar. Chosen on 2011-2021
import sys,time,itertools; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); sys.path.insert(0,'/home/user/Arbbot/results/ict/two-decades/code'); import long as L; from numba import njit; from r12 import MS,MK,S,C,S_,YR,P9,ProcessPoolExecutor,pd,np
EX=list(itertools.product((0.,.5,1.),(.5,1.,2.),(1.,),(48,)))
def bars(p,mn):
    q=pd.read_pickle(S+p+'.pkl'); ny=q.index.tz_convert('America/New_York').tz_localize(None).as_unit('ns'); m=np.asarray(ny.hour*60+ny.minute); k=(m<1000)|(m>=1200); q,ny=q[k],ny[k]; key=(ny+pd.Timedelta('4h')).floor(f'{mn}min')-pd.Timedelta('4h')
    g=q.groupby(key); b=pd.DataFrame({'o':g.open.first(),'h':g.high.max(),'l':g.low.min(),'c':g.close.last(),'n':g.close.size()}); b['end']=ny.to_series().groupby(key).last(); return b[b.n>=mn/3]
@njit
def eng(o,h,l,c,a,day,sg,limit,stop,rr,N,cost,fin):
    R=[0.0][:0]; E=[0][:0]; busy=-1
    for i in range(210,len(c)-N-1):
        if not sg[i] or i<busy or not a[i]>0: continue
        j=i+1
        if limit>0:
            lim=c[i]-limit*a[i]
            if not l[j]<lim: continue
            en=min(lim,o[j])
        else: en=o[j]
        sl=en-stop*a[i]; tp=en+rr*stop*a[i]; k=i; px=0.
        while True:
            k+=1; new=k==j
            if l[k]<=sl: px=sl if new else min(sl,o[k]); break
            if h[k]>tp and not (new and limit>0): px=tp if new else max(tp,o[k]); break
            if k>=i+N: px=c[k]; break
        R.append((px-en-abs(en)*(cost+fin*(day[k]-day[j])/365))/(stop*a[i])); E.append(k); busy=k
    return np.array(R),np.array(E)
def job(a):
    p,mn,ro=a; d=bars(p,mn); cost,fin=(5e-4,.02) if p=='XAGUSD' else MK.get(p,(2e-4,.02)); tm=d.end.to_numpy().astype('datetime64[m]').astype(np.int64); day=tm/1440.; out=[]; tot=0
    for side in (1,-1):
        f=lambda s:pd.DataFrame({'o':d.o,'h':d.h,'l':d.l,'c':d.c}) if s>0 else pd.DataFrame({'o':-d.o,'h':-d.l,'l':-d.h,'c':-d.c}); z,mi=f(side),f(-side); B={'dip '+k:v for k,v in L.signals(z).items()}|{'up '+k:v for k,v in L.signals(mi).items()}
        c,rg=z.c,z.h-z.l; F={'any':c==c,'t200':c>c.rolling(200).mean(),'against200':c<c.rolling(200).mean(),'calm':rg.rolling(5).mean()<rg.rolling(60).mean()}; o,h,l,cc=(z[k].to_numpy(float) for k in 'ohlc'); A=rg.rolling(14).mean().to_numpy()
        for (sn,s),(fn,g) in itertools.product(B.items(),F.items()):
            x=(s&g).to_numpy(bool); x=np.roll(x,ro) if ro else x
            for e_ in EX:
                r,e=eng(o,h,l,cc,A,day,x,*e_,cost,fin); t=tm[e] if len(e) else np.zeros(0,np.int64); m=t<C
                if m.sum()<55 or (~m).sum()<20: continue
                tot+=1
                if (r[m]>0).mean()>=.55: out.append((p,mn,side,sn,fn,str(e_),*S_(r[m],t[m]),*S_(r[~m],t[~m]),ro))
    return out,(mn,ro,tot)
if __name__=="__main__":
    t0=time.time(); n='n win avg t loss up yrs lm'.split(); mn=int(sys.argv[1]); PS=MS if mn>15 else P9[:8]
    with ProcessPoolExecutor(1 if mn==240 else 2 if mn==60 else 1) as ex: X=list(ex.map(job,[(p,mn,ro) for ro in (0,61) for p in PS]))
    A=pd.DataFrame([x for r,_ in X for x in r],columns=['g','mn','side','sig','f','ex']+n+[a+'2' for a in n]+['roll']); A.to_pickle(S+f'i11_{mn}.pkl'); pd.set_option('display.width',240)
    for ro in (0,61):
        a=A[A.roll==ro]; T=sum(k[2] for _,k in X if k[1]==ro); q=a.nlargest(50,'win'); w=lambda v:(a.win>=v).sum()
        print(f'{mn}min','REAL' if not ro else 'SHUF',T,'versions | best win before 2022',round(a.win.max(),1),'| >=80%:',w(80),'>=70%:',w(70),'>=65%:',w(65),'| top 50 before',round(q.win.mean(),1),'after',round(q.win2.mean(),1),'avg R after',round(q.avg2.mean(),3),'| both halves >=50% & gained',((a.win>=50)&(a.win2>=50)&(a.avg2>0)).sum())
        z=a[a.t>3]; print('    t>3:',len(z),'later gained',round((z.avg2>0).mean(),2),'avg',round(z.avg2.mean(),3),'win',round(z.win2.mean(),1))
    a=A[A.roll==0]; print(a[(a.avg2>0)&(a.t>2)].assign(ws=a[['win','win2']].min(axis=1)).sort_values('ws',ascending=False).head(8)[['g','side','sig','f','ex','n','win','avg','t','loss','n2','win2','avg2','t2','loss2','up2']].round(2).to_string(index=False)); print(round(time.time()-t0),'s',flush=True)
