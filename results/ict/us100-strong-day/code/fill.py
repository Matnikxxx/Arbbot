import sys,time; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from three import *; from tsc import S_,C
import three,two
from four import EX4; from h4 import EXH; from wi import EXW; from sp import EXS
MIN=60*10**9; MB=(pd.date_range('2011-01-01','2027-01-01',freq='MS').as_unit('ns').asi8//MIN); no=11*12
FX_=['EURUSD','GBPUSD','USDJPY','AUDUSD','USDCAD','USDCHF']; G={p:[p] for p in ('NSXUSD','SPXUSD','XAUUSD',*FX_,'AUDNZD','EURCHF','GBPCHF','EURJPY','JPXJPY','UKXGBP','FRXEUR','AUXAUD')}|{'US100+US500':['NSXUSD','SPXUSD'],'majors':FX_,'gold+USDJPY':['XAUUSD','USDJPY'],'gold+majors':['XAUUSD',*FX_],'gold+indexes':['XAUUSD','NSXUSD','SPXUSD'],'yen':['USDJPY','EURJPY'],'dollar':['EURUSD','GBPUSD','AUDUSD'],'other crosses':['AUDNZD','EURCHF','GBPCHF','EURJPY'],'JP+AU':['JPXJPY','AUXAUD'],'Europe':['UKXGBP','FRXEUR'],'foreign':['JPXJPY','UKXGBP','FRXEUR','AUXAUD']}
def mon(t,r): return np.histogram(t,MB,weights=r)[0]
A_=pd.read_pickle(S+'cand2.pkl'); B_=pd.read_pickle(S+'base5.pkl'); base_=sum(mon(x.sell.to_numpy().astype('datetime64[m]').astype(int),x.R.to_numpy()) for x in (A_,B_))
def go(f):
    R=pd.read_pickle(S+f); sp=f=='sp0.pkl'; ex_=dict(two0=two.EX,three0=EX3,four0=EX4,h40=EXH,wi0=EXW,sp0=EXS)[f[:-4]]; D={(x[0],x[1],*x[2:(5 if sp else 6)]):((x[5],x[6]) if sp else (x[7],x[8])) for x in R}; ks=list(dict.fromkeys(k[2:] for k in D)); out=[]; bo=base_[:no]
    for g,ps in G.items():
        if not any(p in {k[0] for k in list(D)[::97]} for p in ps): continue
        for k in ks:
            for sd in ((1,-1),(1,),(-1,)):
                L=[D[(p,s,*k)] for p in ps for s in sd if (p,s,*k) in D]
                if not L: continue
                t=np.concatenate([a for a,_ in L]); r=np.concatenate([b for _,b in L]).astype(float); m=t<C
                if m.sum()<130: continue
                w=r[m]>0
                if w.mean()<.7 or r[m].mean()<=.03: continue
                ls=-r[m][~w].mean()/r[m][w].mean()
                if ls>3.2: continue
                q=mon(t,r); a=base_+q; y=q[no:].reshape(-1,12).sum(1); tt=lambda v:v.mean()/v.std()*12**.5; wn=r[~m]>0
                out.append((f[:-4],g,len(sd)*sd[0],*k[:-1],str(ex_[k[-1]]),m.sum(),100*w.mean(),r[m].mean(),ls,tt(q[:no]),np.corrcoef(q[:no],bo)[0,1],tt(a[:no]),(a[:no]<0).sum()/11,(~m).sum(),100*wn.mean(),r[~m].mean(),tt(a[no:no+59]),*[int(v) for v in (a[no:].reshape(-1,12)<-.005).sum(1)],*y) if not sp else (f[:-4],g,len(sd)*sd[0],k[0],'-',str(k[1]),str(ex_[k[-1]]),m.sum(),100*w.mean(),r[m].mean(),ls,tt(q[:no]),np.corrcoef(q[:no],bo)[0,1],tt(a[:no]),(a[:no]<0).sum()/11,(~m).sum(),100*wn.mean(),r[~m].mean(),tt(a[no:no+59]),*[int(v) for v in (a[no:].reshape(-1,12)<-.005).sum(1)],*y))
    return out
if __name__=="__main__":
    tt=lambda v:v.mean()/v.std()*12**.5; print('1+2 alone: old sharpe',tt(base_[:no]).round(2),'losing months a year',(base_[:no]<0).sum()/11,'new',tt(base_[no:no+59]).round(2),[(int(v)) for v in (base_[no:].reshape(-1,12)<-.005).sum(1)])
    with ProcessPoolExecutor(3) as ex: Z=pd.DataFrame([x for r in ex.map(go,['two0.pkl','three0.pkl','four0.pkl','h40.pkl','wi0.pkl','sp0.pkl']) for x in r],columns='src g side sig f entry ex n win avg loss sh corr both lm n2 win2 avg2 both2 L22 L23 L24 L25 L26 y22 y23 y24 y25 y26'.split())
    Z['lo']=Z[['y22','y23','y24','y25','y26']].min(axis=1); Z.to_pickle(S+'fill.pkl'); pd.set_option('display.width',290); print(len(Z)); Q=Z.sort_values('both',ascending=False)
    for n_ in (50,300): q=Q.head(n_); print('best',n_,'on old: later avg',q.avg2.mean().round(3),'gained',(q.avg2>0).mean().round(2),'later sharpe with 1+2',q.both2.mean().round(2))
    print(Q.drop_duplicates(['src','g','sig','f','entry','side']).head(35).round(2).to_string(index=False)); q=Z[(Z.lo>=2.5)&(Z.sh>.5)]; print('5% every year',len(q)); print(q.sort_values('sh',ascending=False).head(25).round(2).to_string(index=False))
