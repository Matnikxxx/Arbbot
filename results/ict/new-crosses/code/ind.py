import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from nine import *
U={'USDJPY':1,'AUDUSD':-1,'EURUSD':-1,'GBPUSD':-1,'USDCAD':1,'USDCHF':1}
def pk(s): return [(p,U[p]) for p in s.split()]
def bo(s): return [(p,d) for p in s.split() for d in (1,-1)]
G2={'dollar6':pk('USDJPY AUDUSD EURUSD GBPUSD USDCAD USDCHF'),'JPY+AUD':pk('USDJPY AUDUSD'),'JPY+AUD+CAD':pk('USDJPY AUDUSD USDCAD'),'JPY+AUD+EUR':pk('USDJPY AUDUSD EURUSD'),'JPY+AUD+GBP':pk('USDJPY AUDUSD GBPUSD'),'JPY+AUD+CHF':pk('USDJPY AUDUSD USDCHF'),'sell dollar6':[(p,-d) for p,d in pk('USDJPY AUDUSD EURUSD GBPUSD USDCAD USDCHF')],'yen crosses':[('USDJPY',1),('EURJPY',1)],'JPY':[('USDJPY',1)],'AUD':[('AUDUSD',-1)],'gold':bo('XAUUSD'),'gold buy':[('XAUUSD',1)],'gold+JPY':[('XAUUSD',1),('USDJPY',1)],'gold+JPY+AUD':[('XAUUSD',1),('USDJPY',1),('AUDUSD',-1)],'majors':bo('USDJPY AUDUSD EURUSD GBPUSD USDCAD USDCHF'),'JPY+AUD both':bo('USDJPY AUDUSD'),'JPY+GBPCHF':[('USDJPY',1)]+bo('GBPCHF'),'european':bo('EURCHF GBPCHF'),'other crosses':bo('AUDNZD EURCHF GBPCHF EURJPY'),'gold sell+JPY':[('XAUUSD',-1),('USDJPY',1)]}
def sc2(a):
    g,pre,ro=a; D=dict(x for p in {p for p,_ in G2[g]} for x in pd.read_pickle(S+pre+p+'.pkl')); out=[]
    for k in dict.fromkeys(k[2:] for k in D):
        L_=[D[(p,s,*k)] for p,s in G2[g] if (p,s,*k) in D]
        if not L_: continue
        t=np.concatenate([x[1] for x in L_]); r=np.concatenate([x[2] for x in L_]).astype(float); m=t<C
        if m.sum()<80 or (r[m]>0).mean()<.85 or (~m).sum()<20: continue
        y=np.histogram(t,YR,weights=r)[0]; out.append((g,*k[:-1],str(EX9[k[-1]]),*S_(r[m],t[m]),*S_(r[~m],t[~m]),(r[~m]>0).mean()*100,r[~m].mean(),*y[11:],ro))
    return out
if __name__=="__main__":
    n='n win avg t loss up yrs lm'.split()
    with ProcessPoolExecutor(4) as ex: A=pd.DataFrame([x for r in ex.map(sc2,[(g,p,ro) for p,ro in (('n9_',0),('n9r_',137)) for g in G2]) for x in r],columns=['g','sig','f','entry','ex']+n+[a+'2' for a in n]+['w2','a2','y22','y23','y24','y25','y26','roll'])
    A['lo']=A[['y22','y23','y24','y25','y26']].min(axis=1); A['tot']=A[['y22','y23','y24','y25','y26']].sum(axis=1); A.to_pickle(S+'ind.pkl'); pd.set_option('display.width',260)
    for w,ls in ((90,5),(88,4.5)):
        for ro in (0,137): q=A[(A.roll==ro)&(A.win>=w)&(A.loss<=ls)&(A.t>2)]; print(w,ls,'REAL' if ro==0 else 'SHIFTED',len(q),'later win',q.w2.mean().round(1),'avg',q.a2.mean().round(3),'gained',(q.a2>0).mean().round(2),'90+',(q.w2>=90).mean().round(2),'5up',(q.up2==5).mean().round(2))
        q=A[(A.roll==0)&(A.win>=w)&(A.loss<=ls)&(A.t>2)]; print(q.groupby('g').agg(k=('t','size'),win=('win','mean'),w2=('w2','mean'),old=('avg','mean'),new=('a2','mean'),up=('up2','mean'),n2=('n2','mean'),tot=('tot','mean')).round(2).to_string())
    q=A[(A.roll==0)&(A.win>=87.5)&(A.loss<=5.5)&(A.t>1.65)&(A.w2>=88)&(A.lo>0)].drop(columns=['roll','yrs','yrs2','win2','avg2']); print(len(q),q.groupby('g').size().to_dict()); print(q.sort_values('tot',ascending=False).round(2).head(30).to_string(index=False)); print(q.sort_values('t',ascending=False).round(2).head(15).to_string(index=False))
