import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from rr import *
A=pd.read_pickle(S+'rr.pkl'); W={(w[0],w[1]):w for w in pd.read_pickle(S+'rr_w.pkl')}
A['sd']=A.avg*A.n**.5/A.t; 
for lab,ps in (('index',['NSXUSD','SPXUSD']),('all 7',list(MK)),('fx+gold',list(MK)[2:])):
    for n in (0,1,2):
        g=A[(A.null==n)&A.p.isin(ps)&(A.n_t>0)]; g=g.assign(S=g.n*g.avg,V=g.n*g.sd**2,w=g.n*g.win/100,St=g.n_t*g.avg_t,wt=g.n_t*g.win_t/100,pos=g.avg>0).groupby(['side','f1','f2','exit']).agg(m=('p','size'),pos=('pos','mean'),n=('n','sum'),S=('S','sum'),V=('V','sum'),w=('w','sum'),nt=('n_t','sum'),St=('St','sum'),wt=('wt','sum')); g=g[(g.m>=max(2,len(ps)-2))&(g.pos==1)]; g['t']=g.S/g.V**.5; g['win']=100*g.w/g.n; g['avg']=g.S/g.n; g['new']=g.St/g.nt; g['winn']=100*g.wt/g.nt; u=g.sort_values('t',ascending=False).head(25)
        print('REAL' if n==0 else 'LUCK',lab,'best t',round(g.t.max(),1),'top25 old win',round(u.win.mean(),1),'avg',round(u.avg.mean(),3),'| new win',round(u.winn.mean(),1),'avg',round(u.new.mean(),3),'profitable',round(100*(u.new>0).mean()))
        if n==0: print(u[['m','n','win','avg','t','nt','winn','new']].head(8).round(2).to_string())
def full(r):
    w=W.get((r.p,r.side)); ix=w[5]; R=w[4][r.exit][0]; k=r.k[ix[r.k]>=pd.Timestamp('2021-12-15')]; 
    if len(k)<8: return False
    s=pd.Series(R[k],ix[np.minimum(k+1,len(ix)-1)]); s=s['2022':]; y=s.groupby(s.index.year).sum(); m=s.groupby(s.index.to_period('M')).sum(); return len(y)==5 and (y>0).all() and (s>0).mean()>=.7 and (m<0).groupby(m.index.year).sum().max()<=2
g=A[(A.null==0)&(A.win>=70)&(A.t>=2.5)&(A.h1>0)&(A.h2>0)]; f=g[[full(r) for r in g.itertuples()]]; print('chosen old win>=70,t>=2.5:',len(g),'meet everything 2022-26:',len(f)); print(f.drop(columns=['null','k','sd','lossinwins']).sort_values('t',ascending=False).head(15).round(2).to_string(index=False))
z=A[A.null==0].sample(6000,random_state=0); print('any rule at all meets everything:',round(100*np.mean([full(r) for r in z.itertuples()]),2),'%')
