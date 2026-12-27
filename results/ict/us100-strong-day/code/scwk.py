import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from wk import *
G={p:[p] for p in PH}|{'US100+US500':['NSXUSD','SPXUSD'],'majors':['EURUSD','GBPUSD','USDJPY','AUDUSD','USDCAD','USDCHF'],'crosses':['AUDCAD','NZDCAD','EURGBP','AUDNZD','EURCHF','GBPCHF'],'linked3':['AUDCAD','NZDCAD','EURGBP'],'gold+USDJPY':['XAUUSD','USDJPY'],'gold+indexes':['XAUUSD','NSXUSD','SPXUSD'],'forex':list(PH[3:]),'gold+majors':['XAUUSD','EURUSD','GBPUSD','USDJPY','AUDUSD','USDCAD','USDCHF'],'all':list(PH)}
YR=np.array([pd.Timestamp(f'{y}-01-01').value//(60*10**9) for y in range(2011,2028)])
def score(a):
    roll,part=a; D={x[:6]:x[6:] for x in pd.read_pickle(S+f'wk{W}_{roll}.pkl')}; keys=list(dict.fromkeys(x[2:] for x in D)); out=[]
    for g,ps in list(G.items())[part::2]:
        for k in keys:
            for sd in ((1,-1),(1,),(-1,)):
                L=[D[(p,s,*k)] for p in ps for s in sd if (p,s,*k) in D]
                if not L: continue
                t=np.concatenate([x[1] for x in L]); r=np.concatenate([x[2] for x in L]).astype(float); o=t<C
                if o.sum()<90 or (r[o]>0).mean()<.6: continue
                y=np.histogram(t,YR,weights=r)[0]; out.append((g,len(sd)*sd[0],*k,*S_(r[o],t[o]),*S_(r[~o],t[~o]),(y[:11]>=2.5).sum(),*y[11:]))
    n='n win avg t loss up yrs lm'.split(); return pd.DataFrame(out,columns=['g','side','sig','trend','entry','ex']+n+[x+'2' for x in n]+['old5','y22','y23','y24','y25','y26']).assign(roll=roll)
if __name__=="__main__":
    with ProcessPoolExecutor(3) as ex: A=pd.concat(ex.map(score,[(r,k) for r in (0,17,43) for k in (0,1)]))
    A['ex']=A.ex.map(lambda i:str(EXH[i])); A['lo']=A[['y22','y23','y24','y25','y26']].min(axis=1); A.to_pickle(S+'scwk.pkl'); pd.set_option('display.width',260)
    for w,ls in ((70,2.2),(75,3.2),(60,1.4)):
        for r in (0,17,43): q=A[(A.roll==r)&(A.win>=w)&(A.loss<=ls)&(A.t>2)]; print(f'win>={w} loss<={ls}','REAL' if r==0 else 'SHIFTED',len(q),'later win',q.win2.mean().round(1),'avg',q.avg2.mean().round(3),'gained',(q.avg2>0).mean().round(2),'5 up',(q.up2==5).mean().round(3),'5% each year',(q.lo>=2.5).sum())
        q=A[(A.roll==0)&(A.win>=w)&(A.loss<=ls)&(A.t>2)]; print(q.groupby(['g','side']).agg(n=('t','size'),win=('win','mean'),win2=('win2','mean'),old=('avg','mean'),new=('avg2','mean'),up=('up2','mean'),n2=('n2','mean')).query('n>=5').round(2).to_string())
    q=A[(A.roll==0)&(A.win>=65)&(A.loss<=3.3)&(A.t>1.65)&(A.lo>=1.5)].drop(columns=['roll','yrs','yrs2']).sort_values('lo',ascending=False).round(2); print(q.head(40).to_string(index=False))
