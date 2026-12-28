import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from nine import *
def rn(p,sg='vote3',f='any',ent=1.,sm=2.,T=-5,tm=9.,cost=2e-4,fin=.02,sides=(1,-1),every=False,fr=None):
    b,q,mins,live,now,nxt,end=fr or frame(p); O,H,L=(q[x].to_numpy(float) for x in('open','high','low')); w=[]
    for s in sides:
        z=b if s>0 else b.assign(o=-b.o,h=-b.l,l=-b.h,c=-b.c); B,F,A=base(z); A=np.nan_to_num(A); F['against200']=~F['t200']; o,h,l=(O,H,L) if s>0 else (-O,-L,-H); g=np.ones(len(b),bool) if every else B[sg]&F[f]
        r,e,fi=outs3(o,h,l,live,mins,nxt,end,z.c.to_numpy(float),A,float(sm),float(tm),T,float(ent),cost,fin,g); nx=-1
        for i in np.flatnonzero(g&np.isfinite(r)).tolist():
            if every or fi[i]>nx: w.append((p,s,b.index[i],mins[fi[i]],mins[e[i]],r[i])); nx=e[i]
    return pd.DataFrame(w,columns='p side sig buy sell R'.split())
def P(l,x):
    t,r=x.sell.to_numpy(),x.R.to_numpy(); o=[]
    for m in (t<C,t>=C):
        v=r[m]; w=v>0; o.append(f'n {len(v):3d} win {100*w.mean():.1f} avg {v.mean():+.3f} t {S_(v,t[m])[3]:+.2f} loss {-v[~w].mean()/v[w].mean():.2f}' if len(v)>5 else f'n {len(v)}')
    y=np.histogram(t,YR,weights=r)[0]; print(f'{l:26s} old',o[0],f'up {(y[:11]>0).sum()}/11 | new',o[1],'R',y[11:].round(1))
if __name__=="__main__":
    fr=frame('NZDCAD')
    for sg in ('vote2','vote3','10low','20low','rsi<5','rsi<10','band1.5','band2'):
        for f in ('any','against200'):
            for ent,sm in ((1,2),(1,1.5),(.75,1.5),(.5,1),(.5,.75)): P(f'{sg} {f[:4]} {ent}/{sm}',rn('NZDCAD',sg,f,ent,sm,fr=fr))
    for p in ('AUDCAD','AUDNZD','EURGBP','USDCAD','NZDUSD','GBPCAD','EURCAD'): P(p+' vote3 1/2',rn(p))
