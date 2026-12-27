import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from rr import *
SG=['rsi2<5','rsi2<10','rsi2<15','3 down','5d low','ibs<0.2','10d low']
def one(p):
    b=days(p); q=pd.read_pickle(S+p+'.pkl'); ny=q.index.tz_convert('America/New_York').tz_localize(None); idx=p in('NSXUSD','SPXUSD'); stamp=ny.as_unit('ns').asi8; m=60*10**9; st_=(b.index+pd.Timedelta(minutes=570 if idx else -240)).as_unit('ns').asi8; at=np.searchsorted(stamp,st_); O,H,L=(q[k].to_numpy() for k in('open','high','low')); wd=np.asarray(ny.hour*60+ny.minute); live=~((wd>=1000)&(wd<1200)); cost,fin=MK[p]; out=[]
    for side in ((1,) if idx else (1,-1)):
        z=b if side>0 else b.assign(o=-b.o,h=-b.l,l=-b.h,c=-b.c); s,f,_,atr=sigs(z); A=atr.to_numpy(); o,h,l=(O,H,L) if side>0 else (-O,-L,-H); n=len(b); sg={k:v.to_numpy() for k,v in s.items() if k in SG}; need=np.logical_or.reduce(list(sg.values()))
        for sm in (.75,1,1.5,2):
            for tm in (.35,.5,.75,1):
                if not 1.3<=sm/tm<=3.1: continue
                for T_ in (2,5,10):
                    r=np.full(n,np.nan); e_=np.zeros(n,int)
                    for i in np.flatnonzero(need[:n-12]):
                        if i<210: continue
                        a=at[i+1]; zz=at[i+1+T_]; en=o[a]; sl,tp=en-sm*A[i],en+tm*A[i]; v=live[a:zz]; x1=(l[a:zz]<=sl)&v; x2=(h[a:zz]>tp)&v; j1=int(x1.argmax()) if x1.any() else 9**9; j2=int(x2.argmax()) if x2.any() else 9**9
                        if j1<=j2 and j1<9**9: px,j=min(sl,o[a+j1]),j1
                        elif j2<9**9: px,j=(tp if j2==0 else max(tp,o[a+j2])),j2
                        else: px,j=o[zz],zz-a
                        r[i]=(px-en)/abs(en)-cost-fin*(stamp[a+j]-stamp[a])/(1440*m)/365; e_[i]=np.searchsorted(st_,stamp[a+j],side='right')-1
                    for sn,sv in sg.items():
                        for fn in ('any','up200'):
                            k=seq(np.flatnonzero(sv&f[fn].to_numpy()),r,e_); k=k[k>=210]; out.append((p,side,sn,fn,sm,tm,T_,pd.DataFrame({'date':b.index[k+1],'sold':b.index[np.minimum(e_[k],n-1)],'r':r[k]})))
    return out
def st(t): 
    r=t.r.to_numpy(); w=r>0; return len(r),100*w.mean(),100*r.mean(),r.mean()/r.std()*len(r)**.5,-r[~w].mean()/r[w].mean() if (~w).any() else 0
if __name__=="__main__":
    with ProcessPoolExecutor(4) as ex: R=[x for r in ex.map(one,MK) for x in r]
    pd.to_pickle(R,S+'mid.pkl'); rows=[]
    for *k,t in R:
        d,n=t[t.sold<'2022'],t[t.sold>='2022']; h=d[d.sold<'2017']
        if len(d)<60 or len(n)<10: continue
        y=n.groupby(n.sold.dt.year).r.sum(); m=n.groupby(n.sold.dt.to_period('M')).r.sum(); rows.append((*k,*st(d),h.r.mean()>0,*st(n),(y>0).sum(),(m<0).groupby(m.index.year).sum().max()))
    A=pd.DataFrame(rows,columns='p side sig filt stop tp days n win avg t cost_wins h n2 win2 avg2 t2 cost2 yrs_up maxlose'.split()); A.to_pickle(S+'mid_t.pkl'); print('versions',len(A)); g=A[(A.win>=72)&(A.cost_wins<=3.2)&(A.n>=165)&(A.t>1.65)&A.h]; print('pass on old:',len(g),'later: win',g.win2.mean().round(1),'avg',g.avg2.mean().round(3),'profitable',round(100*(g.avg2>0).mean())); print(g.groupby(['p','side']).agg(n=('t','size'),old=('avg','mean'),new=('avg2','mean'),win2=('win2','mean'),prof=('avg2',lambda v:(v>0).mean())).round(2).to_string()); print(g.sort_values('t',ascending=False).head(25).round(2).to_string(index=False))
    f=A[(A.win2>=72)&(A.cost2<=3.2)&(A.n2>=100)&(A.yrs_up==5)&(A.maxlose<=3)]; print('meet everything 2022-26 with 20+ a year:',len(f),'of those gaining before 2022:',(f.avg>0).sum()); print(f.sort_values('t',ascending=False).head(12).round(2).to_string(index=False))
