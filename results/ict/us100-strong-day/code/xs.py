import sys,time; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from three import *; from tsc import S_,C
XX=('NSXUSD','SPXUSD','XAUUSD','EURUSD','GBPUSD','USDJPY','AUDUSD','USDCAD','USDCHF','EURJPY','AUDCAD','EURGBP','NZDCAD'); YY=('NSXUSD','SPXUSD','XAUUSD','EURUSD','GBPUSD','USDJPY','AUDUSD','USDCAD','USDCHF','EURJPY','AUDCAD','NZDCAD','EURGBP')
ENX={'20:00':-1.,'lim.5':.5}; EXX=[(1.5,.75,3),(1.5,1,5),(2,1,8),(1.5,9,-105),(1.5,9,-110),(2.5,9,-5),(2,2,10)]; KS=('rsi<10','3down','10low','band2','drop1','vote2','vote3')
def sg(p):
    b=days(p); return {s:pd.DataFrame({k:v for k,v in base(b if s>0 else b.assign(o=-b.o,h=-b.l,l=-b.h,c=-b.c))[0].items() if k in KS},index=b.index) for s in (1,-1)}
def onex(a):
    p,SG,roll=a; b,q,mins,live,now,nxt,end=frame(p); d=b.index.as_unit('ns').asi8//(60*10**9)
    if p in IDX: nxt=np.searchsorted(mins,np.r_[d[1:],d[-1]+1440]-240)          # the other market's day ends 16:39, so never enter at 16:05
    O,H,L=(q[k].to_numpy(float) for k in('open','high','low')); cost,fin=MK.get(p,(2e-4,.02)); T=[]; out=[]
    for side in (1,-1):
        z=b if side>0 else b.assign(o=-b.o,h=-b.l,l=-b.h,c=-b.c); B,F,A=base(z); A=np.nan_to_num(A); o,h,l=(O,H,L) if side>0 else (-O,-L,-H); c=z.c.to_numpy(float); need=np.ones(len(c),bool); low=(z.c<z.c.rolling(10).mean()).to_numpy(); FF={'any':F['any'],'low':low,'high':~low,'t200':F['t200'],'against200':~F['t200']}
        M_={(x,s,k):SG[x][s][k].reindex(b.index).fillna(False).to_numpy(bool) for x in XX if x!=p for s in (1,-1) for k in KS}
        for en,ev in ENX.items():
            for x,(sm,tm,TT) in enumerate(EXX):
                r,e,fi=outs3(o,h,l,live,mins,nxt,end,c,A,float(sm),float(tm),TT,ev,cost,fin,need); g=np.isfinite(r)
                for (xm,xs,k0),sv in M_.items():
                    for fn,fv in FF.items():
                        s=np.roll(sv&fv,roll) if roll else sv&fv; nx=-1; keep=[]
                        for i in np.flatnonzero(s&g).tolist():
                            if fi[i]>nx: keep.append(i); nx=e[i]
                        if len(keep)<110: continue
                        k=np.array(keep); t=mins[e[k]]; R=r[k]; m=t<C
                        if m.sum()<110 or (R[m]>0).mean()<.6: continue
                        y=np.histogram(t,YR,weights=R)[0]; out.append((p,side,xm,xs,k0,fn,en,str((sm,tm,TT)),*S_(R[m],t[m]),*S_(R[~m],t[~m]),(y[:11]>=2.5).sum(),*y[11:],roll))
    return out
YR=np.array([pd.Timestamp(f'{y}-01-01').value//(60*10**9) for y in range(2011,2028)])
if __name__=="__main__":
    t0=time.time(); n='n win avg t loss up yrs lm'.split()
    with ProcessPoolExecutor(4) as ex: SG=dict(zip(XX,ex.map(sg,XX))); A=pd.DataFrame([x for r in ex.map(onex,[(p,SG,ro) for ro in (0,61,137) for p in YY]) for x in r],columns=['y','side','x','xs','sig','f','entry','ex']+n+[a+'2' for a in n]+['old5','y22','y23','y24','y25','y26','roll'])
    A['lo']=A[['y22','y23','y24','y25','y26']].min(axis=1); A.to_pickle(S+'xs.pkl'); print(len(A),round(time.time()-t0)); pd.set_option('display.width',260)
    for w,ls in ((70,2.2),(75,3.3),(60,1.4)):
        for r in (0,61,137): q=A[(A.roll==r)&(A.win>=w)&(A.loss<=ls)&(A.t>2)]; print(f'win>={w} loss<={ls}','REAL' if r==0 else 'SHIFTED',len(q),'later win',q.win2.mean().round(1),'avg',q.avg2.mean().round(3),'gained',(q.avg2>0).mean().round(2),'5 up',(q.up2==5).mean().round(3),'5% each',(q.lo>=2.5).sum())
        q=A[(A.roll==0)&(A.win>=w)&(A.loss<=ls)&(A.t>2)]; print(q.groupby(['y','side']).agg(n=('t','size'),win=('win','mean'),win2=('win2','mean'),old=('avg','mean'),new=('avg2','mean'),up=('up2','mean')).query('n>=10').round(2).to_string())
    print(A[(A.roll==0)&(A.win>=66)&(A.loss<=3.3)&(A.t>1.65)&(A.lo>=2)].drop(columns=['roll','yrs','yrs2']).sort_values('lo',ascending=False).round(2).head(30).to_string(index=False))
