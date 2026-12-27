import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from three import *; from tsc import S_,C
from sc3 import G as G0
G=dict(G0)|{'AUD+NZD/CAD':['AUDCAD','NZDCAD'],'AUD+NZD/CAD+gold':['AUDCAD','NZDCAD','XAUUSD'],'CAD three':['AUDCAD','NZDCAD','USDCAD'],'CAD+EURGBP':['AUDCAD','NZDCAD','EURGBP'],'CAD+USDJPY':['AUDCAD','NZDCAD','USDJPY'],'CAD+GBPUSD':['AUDCAD','NZDCAD','GBPUSD'],'CAD+GBPCHF':['AUDCAD','NZDCAD','GBPCHF'],'CAD+EURUSD':['AUDCAD','NZDCAD','EURUSD'],'CAD+AUDUSD':['AUDCAD','NZDCAD','AUDUSD']}
YR=np.array([pd.Timestamp(f'{y}-01-01').value//(60*10**9) for y in range(2011,2028)])
def score(a):
    roll,part=a; D={x[:6]:x[6:] for x in pd.read_pickle(S+f'three{roll}.pkl')}; keys=list(dict.fromkeys(x[2:] for x in D)); out=[]
    for g,ps in list(G.items())[part::2]:
        for k in keys:
            for sd in ((1,-1),(1,),(-1,)):
                L=[D[(p,s,*k)] for p in ps for s in sd if (p,s,*k) in D]
                if not L: continue
                t=np.concatenate([x[1] for x in L]); r=np.concatenate([x[2] for x in L]).astype(float); o=t<C
                if o.sum()<110 or (r[o]>0).mean()<.7: continue
                y=np.histogram(t,YR,weights=r)[0]; out.append((g,len(sd)*sd[0],*k,*S_(r[o],t[o]),*S_(r[~o],t[~o]),(y[:11]>=2.5).sum(),*y[11:]))
    n='n win avg t loss up yrs lm'.split(); return pd.DataFrame(out,columns=['g','side','sig','trend','entry','ex']+n+[x+'2' for x in n]+['old5','y22','y23','y24','y25','y26']).assign(roll=roll)
if __name__=="__main__":
    with ProcessPoolExecutor(3) as ex: A=pd.concat(ex.map(score,[(r,k) for r in (0,61,137) for k in (0,1)]))
    A['ex']=A.ex.map(lambda i:str(EX3[i])); A['lo']=A[['y22','y23','y24','y25','y26']].min(axis=1); A.to_pickle(S+'five.pkl'); pd.set_option('display.width',260)
    for w in (80,75,70):
        for r in (0,61,137): q=A[(A.roll==r)&(A.win>=w)&(A.loss<=3.6)&(A.t>2)&(A.avg>0)]; print(f'old win>={w}','REAL' if r==0 else 'SHIFTED',len(q),'5% every new year at 2% risk:',(q.lo>=2.5).sum(),'2R+:',(q.lo>=2).sum())
    q=A[(A.roll==0)&(A.win>=70)&(A.loss<=3.6)&(A.t>1.65)&(A.lo>=2)].drop(columns=['roll','yrs','yrs2']).sort_values(['lo'],ascending=False).round(2); print(q.head(45).to_string(index=False)); print(q.groupby('g').size().to_dict())
