import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from two import *
G={'US100':['NSXUSD'],'US500':['SPXUSD'],'US100+US500':list(IDX),'gold':['XAUUSD'],'US100+gold':['NSXUSD','XAUUSD'],'indexes+gold':[*IDX,'XAUUSD'],'majors':['EURUSD','GBPUSD','USDJPY','AUDUSD','USDCAD'],'crosses':['AUDCAD','EURGBP','AUDNZD','NZDCAD'],'everything':list(PM),**{p:[p] for p in PM[3:]}}
C=int(pd.Timestamp('2022-01-01').value//(60*10**9)); 
def S_(r,t):
    w=r>0; 
    if len(r)<5 or w.all() or not w.any(): return (len(r),)+(np.nan,)*7
    d=(t*60).astype('datetime64[s]'); y=d.astype('datetime64[Y]').astype(int); m=d.astype('datetime64[M]').astype(int); m-=m.min(); ms=np.bincount(m,r); ys=np.bincount(y-y.min(),r); u=np.unique(y-y.min()); return len(r),100*w.mean(),r.mean(),ms.sum()/((ms**2).sum())**.5,-r[~w].mean()/r[w].mean(),(ys[u]>0).sum(),len(u),(ms<0).sum()/len(u)
def score(roll):
    R=pd.read_pickle(S+f'two{roll}.pkl'); D={x[:6]:x[6:] for x in R}; keys=dict.fromkeys(x[2:6] for x in R); out=[]
    for g,ps in G.items():
        for k in keys:
            for sd in ((1,-1),(1,),(-1,)):
                L=[D[(p,s,*k)] for p in ps for s in sd if (p,s,*k) in D]
                if not L: continue
                t=np.concatenate([x[1] for x in L]); r=np.concatenate([x[2] for x in L]).astype(float); o=t<C
                if o.sum()<110: continue
                out.append((g,'both' if len(sd)>1 else 'buy' if sd[0]>0 else 'sell',*k,*S_(r[o],t[o]),*S_(r[~o],t[~o])))
    n='n win avg t loss up yrs lm'.split(); return pd.DataFrame(out,columns=['g','side','sig','trend','entry','ex']+n+[x+'2' for x in n]).assign(roll=roll)
if __name__=="__main__":
    with ProcessPoolExecutor(3) as ex: A=pd.concat(ex.map(score,(0,61,137)))
    A['ex']=A.ex.map(lambda i:str(EX[i])); A.to_pickle(S+'tsc.pkl'); pd.set_option('display.width',250)
    for ro in (0,61,137):
        a=A[A.roll==ro]; print('\n','REAL' if not ro else 'SHIFTED',len(a),'gained old',(a.avg>0).mean().round(3),'new',(a.avg2>0).mean().round(3))
        for nm,q in (('win70 loss<2.1 t>2 up9',a[(a.win>=70)&(a.loss<=2.1)&(a.t>2)&(a.up>=a.yrs-2)]),('win70 loss<2.1 t>3',a[(a.win>=70)&(a.loss<=2.1)&(a.t>3)]),('same, 18+ a year',a[(a.win>=70)&(a.loss<=2.1)&(a.t>2)&(a.n>=198)])):
            print(nm,len(q),'later win',q.win2.mean().round(1),'avg',q.avg2.mean().round(3),'gained',(q.avg2>0).mean().round(2),'all 5 yrs up',(q.up2==5).mean().round(2))
        if ro==0: q=a[(a.win>=70)&(a.loss<=2.1)&(a.t>2)&(a.n>=198)]; print(q.groupby(['g','side']).agg(n=('t','size'),old=('avg','mean'),new=('avg2','mean'),win2=('win2','mean'),up=('up2','mean')).round(2).to_string()); print(q.sort_values('t',ascending=False).head(30).round(2).to_string(index=False))
