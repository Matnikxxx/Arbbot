import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from nine import *; from ind import G2
GA={g:[(p,s) for p in ps for s in (1,-1)] for g,ps in G.items() if len(ps)==1 or g in('US100+US500','linked3','AUD+NZD/CAD','majors','gold+indexes')}|{g+' '+n:[(p,s) for p in ps] for g,ps in G.items() for s,n in ((1,'buy'),(-1,'sell'))}|{'D '+k:v for k,v in G2.items()}
USED={('NSXUSD',1),('SPXUSD',1),('USDJPY',1),('AUDUSD',-1)}|{(p,s) for p in('AUDCAD','NZDCAD','EURGBP') for s in(1,-1)}
def go(a):
    g,pre=a; D=dict(x for p in {p for p,_ in GA[g]} for x in pd.read_pickle(S+pre+p+'.pkl')); out=[]
    for k in dict.fromkeys(k[2:] for k in D):
        L_=[D[(p,s,*k)] for p,s in GA[g] if (p,s,*k) in D]
        if not L_: continue
        t=np.concatenate([x[1] for x in L_]); r=np.concatenate([x[2] for x in L_]).astype(float); m=t<C
        if m.sum()<25: continue
        w=(r[m]>0).mean(); wn=(r[~m]>0).mean() if (~m).any() else np.nan
        if w<.95: continue
        y=np.histogram(t,YR,weights=r)[0]; yc=np.histogram(t,YR)[0]; out.append((g,not any(x in USED for x in GA[g]),*k[:-1],str(EX9[k[-1]]),m.sum(),100*w,r[m].mean(),(~m).sum(),100*wn,r[~m].mean() if (~m).any() else np.nan,r[~m].min() if (~m).any() else np.nan,r[m].min(),*y[11:].round(1),yc[11:].min()))
    return out
if __name__=="__main__":
    pd.set_option('display.width',250); cols='g free sig f entry ex n win avg n2 win2 avg2 worst2 worst y22 y23 y24 y25 y26 miny'.split()
    with ProcessPoolExecutor(4) as ex: Z={l:pd.DataFrame([x for r in ex.map(go,[(g,p) for g in GA]) for x in r],columns=cols) for l,p in (('REAL','n9_'),('SHIFTED','n9r_'))}
    for l,A in Z.items():
        for n in (25,40,60): q=A[(A.win==100)&(A.n>=n)&(A.n2>=8)]; print(l,f'never lost before 2022, {n}+ trades:',len(q),'| later win',q.win2.mean().round(1),'avg R',q.avg2.mean().round(3),'gained',(q.avg2>0).mean().round(2),'still 100%',(q.win2==100).mean().round(2),'avg gain old',q.avg.mean().round(3))
    A=Z['REAL']; A.to_pickle(S+'hund.pkl'); q=A[(A.win==100)&(A.n2>=8)]; print(q.groupby('g').agg(k=('n','size'),n=('n','mean'),win2=('win2','mean'),avg2=('avg2','mean')).sort_values('k',ascending=False).head(15).round(2).to_string())
    for t,z in (('100% in both, any market',A[(A.win==100)&(A.win2==100)]),('100% since 2022, 95%+ before, not used by 1-4',A[(A.win2==100)&A.free])): print(t,len(z)); print(z.sort_values('n',ascending=False).assign(tot=lambda d:d.n+d.n2).sort_values('tot',ascending=False).round(2).head(25).to_string(index=False))
