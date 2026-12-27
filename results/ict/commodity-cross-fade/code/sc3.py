import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from three import *; from tsc import S_,C
G={p:[p] for p in PM3}|{'majors':['EURUSD','GBPUSD','USDJPY','AUDUSD','USDCAD','USDCHF'],'crosses':['AUDCAD','EURGBP','AUDNZD','NZDCAD','EURCHF','GBPCHF','EURJPY'],'commodity':['AUDUSD','USDCAD','AUDCAD','AUDNZD','NZDCAD'],'gold+USDJPY':['XAUUSD','USDJPY'],'all forex':list(PM3[1:]),'all+gold':list(PM3)}
def score(a):
    roll,part=a; D={x[:6]:x[6:] for x in pd.read_pickle(S+f'three{roll}.pkl')}; keys=list(dict.fromkeys(x[2:] for x in D)); out=[]
    for g,ps in list(G.items())[part::2]:
        for k in keys:
            for sd in ((1,-1),(1,),(-1,)):
                L=[D[(p,s,*k)] for p in ps for s in sd if (p,s,*k) in D]
                if not L: continue
                t=np.concatenate([x[1] for x in L]); r=np.concatenate([x[2] for x in L]).astype(float); o=t<C
                if o.sum()<80 or (r[o]>0).mean()<.7: continue
                out.append((g,'both' if len(sd)>1 else 'buy' if sd[0]>0 else 'sell',*k,*S_(r[o],t[o]),*S_(r[~o],t[~o])))
    n='n win avg t loss up yrs lm'.split(); return pd.DataFrame(out,columns=['g','side','sig','trend','entry','ex']+n+[x+'2' for x in n]).assign(roll=roll)
if __name__=="__main__":
    with ProcessPoolExecutor(3) as ex: A=pd.concat(ex.map(score,[(r,k) for r in (0,61,137) for k in (0,1)]))
    A['ex']=A.ex.map(lambda i:str(EX3[i])); A.to_pickle(S+'sc3.pkl'); pd.set_option('display.width',250)
    for w,ls in ((85,3.5),(80,3.5),(75,2.6)):
        for ro in (0,61,137):
            a=A[A.roll==ro]; q=a[(a.win>=w)&(a.loss<=ls)&(a.t>2)]; print(f'win>={w} loss<={ls} t>2','REAL' if not ro else 'SHIFTED',len(q),'later win',q.win2.mean().round(1),'avg',q.avg2.mean().round(3),'gained',(q.avg2>0).mean().round(2),'5 up',(q.up2==5).mean().round(3))
        q=A[(A.roll==0)&(A.win>=w)&(A.loss<=ls)&(A.t>2)]; print(q.groupby(['g','side']).agg(n=('t','size'),win=('win','mean'),win2=('win2','mean'),old=('avg','mean'),new=('avg2','mean'),up=('up2','mean'),n2=('n2','mean')).round(2).to_string()); print(q.sort_values('t',ascending=False).drop(columns='roll').head(15).round(2).to_string(index=False))
