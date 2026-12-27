import contextlib,io,sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad')
with contextlib.redirect_stdout(io.StringIO()): from hwt import *
ok=lambda t:(lambda y,m:dict(up=int((y>0).sum()),yrs=len(y),ml=int((m<0).groupby(m.index.year).sum().max())))(t.groupby(t.sold.dt.year).r.sum(),pm(t))
C=D[(D.win>=75)&(D.t>=2)].sort_values('t',ascending=False); best=C.drop_duplicates(['p','side']); P=[]
B={}
def rand(p,side,ex,stop,filt,n,a='2022',R=200):
    if (p,side) not in B:
        b=days(p); 
        if side<0: b=b.assign(o=-b.o,h=-b.l,l=-b.h,c=-b.c)
        B[p,side]=(b,)+sigs(b)[1:]
    b,f,rsi,atr=B[p,side]; k=np.flatnonzero(f[filt].to_numpy()&np.asarray(b.index>=a)); w=[]
    for _ in range(R): sg=pd.Series(False,b.index); sg.iloc[rng.choice(k,n,False)]=True; r=tr(b,sg,ex,rsi,atr,*MK[p],stop).r; w.append((100*(r>0).mean(),100*r.mean()))
    return np.array(w)
for r in best.itertuples():
    k=(r.p,r.side,r.sig,r.filt,r.exit,r.stop); t=new(T[k]); w=rand(r.p,r.side,r.exit,r.stop,r.filt,max(len(t),5)); vol=T[k][T[k].sold<'2022'].r.std(); P.append(t.assign(k=r.p+str(r.side),z=t.r))
    print(k,'\n   old',f'{r.n} win {r.win:.0f} t {r.t:.1f}','| new',st(t),ok(t),'| random win',w[:,0].mean().round(0),'avg',w[:,1].mean().round(3),'beats',round(100*np.mean(w[:,1]<100*t.r.mean())),'%')
P=pd.concat(P); y=P.groupby(P.sold.dt.year).r.agg(['size',lambda v:round(100*(v>0).mean()),lambda v:round(100*v.sum(),1)]); m=P.groupby(P.sold.dt.to_period('M')).r.sum(); y['losing']=(m<0).groupby(m.index.year).sum(); print('\nSTACK of all, % of position'); print(y.to_string())
full=[(k,t) for k,t in q if (t.r>0).mean()>=.75 and ok(t)['up']==5 and ok(t)['yrs']==5 and ok(t)['ml']<=2]; al=[(k,new(t)) for k,t in T.items() if len(new(t))>=8]; al=[(k,t,ok(t)) for k,t in al]; F=[k for k,t,o in al if (t.r>0).mean()>=.75 and o['up']==5 and o['ml']<=2]
print('\nof',len(q),'chosen on old data, meet everything 2022-26:',len(full),'| of all',len(al),'versions:',len(F))
for k,t in sorted(full,key=lambda z:-z[1].r.mean()/z[1].r.std()*len(z[1])**.5): print(k,st(t),'| old',st(T[k][T[k].sold<'2022']))
