# four-hour and one-hour bars, 30 markets. Stop counted first in a bar; exits at bar closes only, so bars are enough. Chosen on 2011-2021
import sys,time,itertools; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); sys.path.insert(0,'/home/user/Arbbot/results/ict/two-decades/code'); import long as L; from r12 import MS,MK,S,C,S_,YR,ProcessPoolExecutor,pd,np,IDX
EX=list(itertools.product((.5,1.,1.5),(2.,3.,4.),(12,30),(0.,.25,.5)))
def bars(p,hrs):
    q=pd.read_pickle(S+p+'.pkl'); ny=q.index.tz_convert('America/New_York').tz_localize(None).as_unit('ns'); m=np.asarray(ny.hour*60+ny.minute); k=(m<1000)|(m>=1200); q,ny=q[k],ny[k]; key=(ny-pd.Timedelta('20h')).floor(f'{hrs}h')+pd.Timedelta('20h'); key=((ny+pd.Timedelta('4h')).floor(f'{hrs}h')-pd.Timedelta('4h'))
    g=q.groupby(key); b=pd.DataFrame({'o':g.open.first(),'h':g.high.max(),'l':g.low.min(),'c':g.close.last(),'n':g.close.size()}); b['end']=ny.to_series().groupby(key).last(); return b[b.n>=hrs*20]
def job(a):
    p,hrs,ro=a; d=bars(p,hrs); cost,fin=(5e-4,.02) if p=='XAGUSD' else MK.get(p,(2e-4,.02)); mn=d.end.to_numpy().astype('datetime64[m]').astype(np.int64); day=mn/1440.; out=[]
    for side in (1,-1):
        z=d if side>0 else pd.DataFrame({'o':-d.o,'h':-d.l,'l':-d.h,'c':-d.c}); mi=pd.DataFrame({'o':-z.o,'h':-z.l,'l':-z.h,'c':-z.c}); B={'dip '+k:v for k,v in L.signals(z).items()}|{'up '+k:v for k,v in L.signals(mi).items()}
        c,rg=z.c,z.h-z.l; F={'any':c==c,'t200':c>c.rolling(200).mean(),'against200':c<c.rolling(200).mean(),'calm':rg.rolling(5).mean()<rg.rolling(60).mean()}; o,h,l,cc=(z[k].to_numpy(float) for k in 'ohlc'); A=rg.rolling(14).mean().to_numpy()
        for (sn,s),(fn,f) in itertools.product(B.items(),F.items()):
            x=(s&f).to_numpy(bool); x=np.roll(x,ro) if ro else x
            for e_ in EX:
                r,i,e=L.engine(o,h,l,cc,A,day,x,*e_,cost,fin); t=mn[e] if len(e) else np.zeros(0,np.int64); m=t<C
                if m.sum()<55 or (~m).sum()<20 or (r[m]>0).mean()<.78: continue
                out.append((p,hrs,side,sn,fn,str(e_),*S_(r[m],t[m]),*S_(r[~m],t[~m]),*np.histogram(t,YR,weights=r)[0][11:],ro))
    return out
if __name__=="__main__":
    t0=time.time(); n='n win avg t loss up yrs lm'.split(); hrs=int(sys.argv[1])
    with ProcessPoolExecutor(4) as ex: A=pd.DataFrame([x for r in ex.map(job,[(p,hrs,ro) for ro in (0,61) for p in MS]) for x in r],columns=['g','hrs','side','sig','f','ex']+n+[a+'2' for a in n]+['y22','y23','y24','y25','y26','roll'])
    A.to_pickle(S+f'h90_{hrs}.pkl'); print(hrs,len(A),round(time.time()-t0),'s',flush=True)
