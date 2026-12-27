import sys,time; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from three import *; from tsc import S_,C; from itertools import combinations
PS_=('NSXUSD','SPXUSD','XAUUSD','EURUSD','GBPUSD','USDJPY','AUDUSD','USDCAD','USDCHF','AUDCAD','NZDCAD','EURGBP','AUDNZD','EURCHF','GBPCHF','EURJPY')
ENS=(.75,1.,1.25,1.5,2.); EXS=[(.5,.35,1),(.75,.5,1),(1,.5,1),(1,1,1),(1.5,.75,1),(1,.5,3),(1,.75,3),(1.5,.75,3),(1.5,1,3),(1.5,1,5),(2,1,5),(1,9,-103),(1.5,9,-103),(1.5,9,-105),(1.5,9,-110),(2,9,-105),(2.5,9,-5)]
YR=np.array([pd.Timestamp(f'{y}-01-01').value//(60*10**9) for y in range(2011,2028)])
def ones(a):
    p,roll=a; b,q,mins,live,now,nxt,end=frame(p); nxt=now if p in IDX else nxt; O,H,L=(q[k].to_numpy(float) for k in('open','high','low')); cost,fin=MK.get(p,(2e-4,.02)); T=[]
    for side in (1,-1):
        z=b if side>0 else b.assign(o=-b.o,h=-b.l,l=-b.h,c=-b.c); B,F,A=base(z); A=np.nan_to_num(A); c=z.c; R=z.h-z.l; r=c.diff(); m10=c.rolling(10).mean()
        FF={'any':F['any'],'t200':F['t200'],'against200':~F['t200'],'t50':F['t50'],'fresh':(c>m10).to_numpy(),'weak':(c<m10).to_numpy(),'up day':(r>0).to_numpy(),'down day':(r<0).to_numpy(),'calm':(R.rolling(5).mean()<.9*R.rolling(60).mean()).to_numpy(),'wild':(R.rolling(5).mean()>1.1*R.rolling(60).mean()).to_numpy(),'20high':(c>=c.rolling(20).max()).to_numpy(),'narrow':(R<.75*R.rolling(14).mean()).to_numpy(),'fresh+t200':(c>m10).to_numpy()&F['t200'],'t200 calm':F['t200']&(R.rolling(5).mean()<.9*R.rolling(60).mean()).to_numpy()}
        o,h,l=(O,H,L) if side>0 else (-O,-L,-H); cc=c.to_numpy(float); need=np.ones(len(cc),bool)
        for ev in ENS:
            for x,(sm,tm,TT) in enumerate(EXS):
                r_,e,fi=outs3(o,h,l,live,mins,nxt,end,cc,A,float(sm),float(tm),TT,ev,cost,fin,need); g=np.isfinite(r_)
                for fn,s in FF.items():
                    s=np.roll(s,roll) if roll else s; nx=-1; keep=[]
                    for i in np.flatnonzero(s&g).tolist():
                        if fi[i]>nx: keep.append(i); nx=e[i]
                    if keep: k=np.array(keep); T.append((p,side,fn,ev,x,mins[e[k]],r_[k].astype('f4'),mins[fi[k]]))
    return T
G={p:[p] for p in PS_}|{'US100+US500':['NSXUSD','SPXUSD'],'majors':['EURUSD','GBPUSD','USDJPY','AUDUSD','USDCAD','USDCHF'],'crosses':['AUDCAD','NZDCAD','EURGBP','AUDNZD','EURCHF','GBPCHF'],'linked3':['AUDCAD','NZDCAD','EURGBP'],'gold+indexes':['XAUUSD','NSXUSD','SPXUSD'],'dollar4':['EURUSD','GBPUSD','AUDUSD','USDCAD'],'forex':list(PS_[3:]),'all':list(PS_)}
if __name__=="__main__":
    t0=time.time(); rows=[]; n='n win avg t loss up yrs lm'.split()
    with ProcessPoolExecutor(4) as ex:
        for ro in (0,61,137):
            R=[x for r in ex.map(ones,[(p,ro) for p in PS_]) for x in r]; D={x[:5]:x[5:7] for x in R}; pd.to_pickle(R,S+'sp0.pkl') if ro==0 else None
            for g,ps in G.items():
                for fn in dict.fromkeys(x[2] for x in R):
                    for ev in ENS:
                        for x in range(len(EXS)):
                            for sd in ((1,-1),(1,),(-1,)):
                                L_=[D[(p,s,fn,ev,x)] for p in ps for s in sd if (p,s,fn,ev,x) in D]
                                if not L_: continue
                                t=np.concatenate([a for a,_ in L_]); r=np.concatenate([a for _,a in L_]).astype(float); m=t<C
                                if m.sum()<100: continue
                                y=np.histogram(t,YR,weights=r)[0]; rows.append((g,len(sd)*sd[0],fn,ev,str(EXS[x]),*S_(r[m],t[m]),*S_(r[~m],t[~m]),(y[:11]>=2.5).sum(),*y[11:],ro))
    A=pd.DataFrame(rows,columns=['g','side','f','lim','ex']+n+[a+'2' for a in n]+['old5','y22','y23','y24','y25','y26','roll']); A['lo']=A[['y22','y23','y24','y25','y26']].min(axis=1); A.to_pickle(S+'sp.pkl'); print(len(A),round(time.time()-t0)); pd.set_option('display.width',260); print('gained old/new',(A[A.roll==0].avg>0).mean().round(2),(A[A.roll==0].avg2>0).mean().round(2))
    for w,ls in ((70,2.4),(78,3.3),(60,1.4)):
        for ro in (0,61,137): q=A[(A.roll==ro)&(A.win>=w)&(A.loss<=ls)&(A.t>2)]; print(f'win>={w} loss<={ls}','REAL' if ro==0 else 'SHIFTED',len(q),'later win',q.win2.mean().round(1),'avg',q.avg2.mean().round(3),'gained',(q.avg2>0).mean().round(2),'5 up',(q.up2==5).mean().round(3),'5% each',(q.lo>=2.5).sum())
        q=A[(A.roll==0)&(A.win>=w)&(A.loss<=ls)&(A.t>2)]; print(q.groupby(['g','side']).agg(n=('t','size'),win=('win','mean'),win2=('win2','mean'),old=('avg','mean'),new=('avg2','mean'),up=('up2','mean'),n2=('n2','mean')).query('n>=3').round(2).to_string())
    print(A[(A.roll==0)&(A.win>=66)&(A.loss<=3.3)&(A.t>1.65)&(A.lo>=1.5)].drop(columns=['roll','yrs','yrs2']).sort_values('lo',ascending=False).round(2).head(30).to_string(index=False))
