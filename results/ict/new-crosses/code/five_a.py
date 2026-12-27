# busy versions (20+ a year) already on file
import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from nine import *; from ind import G2
G5=dict(G)|{'JPY+AUD':['USDJPY','AUDUSD'],'gold':['XAUUSD'],'othercross':['AUDNZD','EURCHF','GBPCHF','EURJPY'],'gold+linked3':['XAUUSD','AUDCAD','NZDCAD','EURGBP'],'gold+JPY+AUD':['XAUUSD','USDJPY','AUDUSD']}
def go(a):
    g,pre=a; D=dict(x for p in G5[g] for x in pd.read_pickle(S+pre+p+'.pkl')); out=[]
    for k in dict.fromkeys(k[2:] for k in D):
        for sd in ((1,-1),(1,),(-1,)):
            L_=[D[(p,s,*k)] for p in G5[g] for s in sd if (p,s,*k) in D]
            if not L_: continue
            t=np.concatenate([x[1] for x in L_]); r=np.concatenate([x[2] for x in L_]).astype(float); m=t<C
            if m.sum()<220 or (r[m]>0).mean()<.8: continue
            y=np.histogram(t,YR,weights=r)[0]; out.append((g,len(sd)*sd[0],*k[:-1],str(EX9[k[-1]]),*S_(r[m],t[m]),*S_(r[~m],t[~m]),*y[11:].round(1)))
    return out
if __name__=="__main__":
    n='n win avg t loss up yrs lm'.split(); pd.set_option('display.width',250)
    with ProcessPoolExecutor(3) as ex: Z={l:pd.DataFrame([x for r in ex.map(go,[(g,p) for g in G5]) for x in r],columns=['g','side','sig','f','entry','ex']+n+[a+'2' for a in n]+['y22','y23','y24','y25','y26']) for l,p in (('REAL','n9_'),('SHIFTED','n9r_'))}
    for l,A in Z.items(): q=A[(A.loss<=4)&(A.t>2)]; print(l,len(q),'later win',q.win2.mean().round(1),'avg',q.avg2.mean().round(3),'gained',(q.avg2>0).mean().round(2),'5up',(q.up2==5).mean().round(2))
    A=Z['REAL']; A.to_pickle(S+'five_a.pkl'); q=A[(A.loss<=4)&(A.t>2)]; print(q.groupby(['g','side']).agg(k=('t','size'),win=('win','mean'),w2=('win2','mean'),old=('avg','mean'),new=('avg2','mean'),up=('up2','mean')).query('k>=3').sort_values('new',ascending=False).round(2).head(30).to_string())
