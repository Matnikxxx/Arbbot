import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from five_a import *
m_=lambda x:x.to_numpy().astype('datetime64[m]').astype(int); H={}
for f in ('cand2','base5','cand3','cand4'):
    x=pd.read_pickle(S+f+'.pkl'); x=x.assign(p=x.p if 'p' in x else 'NSXUSD')
    for p,g in x.groupby('p'): H.setdefault(p,[]).append(np.c_[m_(g.buy),m_(g.sell)])
H={p:(lambda a:a[a[:,0].argsort()])(np.concatenate(v)) for p,v in H.items()}
for a in ('NSXUSD','SPXUSD'): H[a+'x']=(lambda a:a[a[:,0].argsort()])(np.concatenate([H['NSXUSD'],H['SPXUSD']]))
def free(p,b,s):
    h=H.get(p+'x',H.get(p))                                              # an index trade counts as overlapping if either index is already held
    if h is None: return np.ones(len(b),bool)
    mx=np.maximum.accumulate(h[:,1]); i=np.searchsorted(h[:,0],b,side='right')-1;   # only positions already open at entry; anything later is look-ahead
    return ~((i>=0)&(mx[np.maximum(i,0)]>b))
def go(a):
    g,pre=a; D=dict(x for p in G5[g] for x in pd.read_pickle(S+pre+p+'.pkl')); out=[]
    D={k:(lambda u:(v[0][u],v[1][u],v[2][u]))(free(k[0],v[0],v[1])) for k,v in D.items()}
    for k in dict.fromkeys(k[2:] for k in D):
        for sd in ((1,-1),(1,),(-1,)):
            L_=[D[(p,s,*k)] for p in G5[g] for s in sd if (p,s,*k) in D]
            if not L_: continue
            t=np.concatenate([x[1] for x in L_]); r=np.concatenate([x[2] for x in L_]).astype(float); m=t<C
            if m.sum()<220 or (r[m]>0).mean()<.77: continue
            y=np.histogram(t,YR,weights=r)[0]; out.append((g,len(sd)*sd[0],*k[:-1],str(EX9[k[-1]]),*S_(r[m],t[m]),*S_(r[~m],t[~m]),*y[11:].round(1)))
    return out
if __name__=="__main__":
    n='n win avg t loss up yrs lm'.split(); pd.set_option('display.width',250)
    with ProcessPoolExecutor(3) as ex: Z={l:pd.DataFrame([x for r in ex.map(go,[(g,p) for g in G5]) for x in r],columns=['g','side','sig','f','entry','ex']+n+[a+'2' for a in n]+['y22','y23','y24','y25','y26']) for l,p in (('REAL','n9_'),('SHIFTED','n9r_'))}
    for l,A in Z.items(): q=A[(A.loss<=4)&(A.t>2)]; print(l,len(A),len(q),'later win',q.win2.mean().round(1),'avg',q.avg2.mean().round(3),'gained',(q.avg2>0).mean().round(2),'5up',(q.up2==5).mean().round(2))
    A=Z['REAL']; A.to_pickle(S+'five_b.pkl'); q=A[(A.loss<=4)&(A.t>1.8)]; print(q.groupby(['g','side']).agg(k=('t','size'),n=('n','mean'),win=('win','mean'),w2=('win2','mean'),old=('avg','mean'),new=('avg2','mean'),up=('up2','mean'),lm=('lm2','mean')).query('k>=3').sort_values('new',ascending=False).round(2).head(30).to_string()); print(q.sort_values('t',ascending=False).head(25).round(2).to_string(index=False)); print(q[(q.up2==5)].sort_values('t',ascending=False).head(25).round(2).to_string(index=False))
