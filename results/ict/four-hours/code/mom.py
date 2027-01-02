# buy after a rise of `th` daily ranges in four hours; US100, US500, gold; out within four hours
import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from day4 import *
PP={p:prep(p,15) for p in MK4[:3]}
def tr(ps=MK4[:3],th=.7,lag=16,ent=.1,sm=.5,tm=9.,cm=1,side=1,win=(0,1440),roll=0,every=False):
    o_=[]
    for p in ps:
        b,O,H,Lo,mins,last,z,ai,tod,ok,di=PP[p]; g=di>=210; dd=np.maximum(di,0); A=np.nan_to_num((b.h-b.l).rolling(14).mean().to_numpy())[dd]*g; c=z.c.to_numpy()*side; o,h,l=(O,H,Lo) if side>0 else (-O,-Lo,-H)
        dl=(c-np.r_[np.full(lag,np.nan),c[:-lag]])/np.where(A>0,A,np.nan); s=np.ones(len(c),bool) if every else dl>th; s=np.roll(s,roll*68) if roll else s; u,v=win; s=s&ok&g&((tod>=u)&(tod<v)|(tod+1440>=u)&(tod+1440<v))
        r,e,fi=sim(o,h,l,mins,last,ai,c,A,s,ent,sm,tm,2e-4*cm); nx=-1
        w=np.flatnonzero(np.isfinite(r)); w=w[np.lexsort((-(c-ent*A)[w],fi[w]))]
        for i in w.tolist():
            if fi[i]>nx: nx=e[i]; o_.append((p,mins[fi[i]],mins[e[i]],r[i]))
    return pd.DataFrame(o_,columns=['p','b','s','R'])
C0=int(pd.Timestamp('2020-01-01').value//(60*10**9))
def sh(l,x):
    t,r=x.s.to_numpy(),x.R.to_numpy(float); m=t<C0; a,z=S_(r[m],t[m]),S_(r[~m],t[~m]); print(f'{l:18s}',*(f'n {v[0]:5d} win {v[1]:.1f} avg {v[2]:+.3f} t {v[3]:+.2f} loss {v[4]:.2f} |' for v in (a,z)),np.histogram(t,YR,weights=r)[0].round(0).astype(int).tolist())
if __name__=="__main__":
    B=tr(); sh('base',B); [sh(p,B[B.p==p]) for p in MK4[:3]]; print('longest minutes',(B.s-B.b).max())
    for l,k in (('rise .5',dict(th=.5)),('rise .6',dict(th=.6)),('rise .8',dict(th=.8)),('rise 1',dict(th=1.)),('3 hours',dict(lag=12)),('6 hours',dict(lag=24)),('now',dict(ent=0.)),('limit .05',dict(ent=.05)),('limit .2',dict(ent=.2)),('stop .35',dict(sm=.35)),('stop 1',dict(sm=1.)),('target .5',dict(tm=.5)),('target 1',dict(tm=1.)),('cost x2',dict(cm=2)),('sell after falls',dict(side=-1)),('shuffled 61',dict(roll=61)),('shuffled 137',dict(roll=137)),('any bar',dict(every=True)),('asia',dict(win=WIN['asia'])),('london',dict(win=WIN['london'])),('ny am',dict(win=WIN['ny am'])),('ny pm',dict(win=WIN['ny pm']))): sh(l,tr(**k))
    for k in (.01,.02):
        x=B[B.s>=C0].sort_values('s',ignore_index=True); d=pd.Series(pd.to_datetime(x.s*60,unit='s')); f=1+k*x.R; e=f.cumprod(); mm=f.groupby(d.dt.to_period('M')).prod()-1; print(k,{int(a):round(100*(b-1),1) for a,b in f.groupby(d.dt.year).prod().items()},'losing months',(mm<0).groupby(mm.index.year).sum().tolist(),'months',len(mm),'>=6%',(mm>=.06).sum(),'median',round(100*mm.median(),1),'drop',round(100*(e/e.cummax()-1).min(),1),'per month',round(len(x)/83,1))
