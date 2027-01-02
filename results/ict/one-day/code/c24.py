import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from day24 import *
I6=['NSXUSD','SPXUSD','UKXGBP','FRXEUR','JPXJPY','HKXHKD']; U={}; C0=int(pd.Timestamp('2020-01-01').value//(60*10**9))
def tr(ps,side,sig,flt,sm=1.,tm=.1,ent=-9.,cost=2e-4,roll=0,hold=1440):
    o_=[]
    for p in ps:
        if p not in U: U[p]=setup(p)
        b,O,H,Lo,mins,lv,last,nx0,end=U[p]; fl=lambda s:b if s>0 else b.assign(o=-b.o,h=-b.l,l=-b.h,c=-b.c); B,F,A=base(fl(side)); M=base(fl(-side))[0]; A=np.nan_to_num(A); s=sigs24(B,M,len(b))[sig]; t=np.asarray(F['t200'],bool); s=s&{'any':True,'t200':t,'against200':~t}[flt]; o,h,l=(O,H,Lo) if side>0 else (-O,-Lo,-H)
        r,e,fi=simd(o,h,l,mins,lv,last,nx0,end,fl(side).c.to_numpy(float),A,ent,sm,tm,cost,.06,hold); i=np.flatnonzero(np.roll(s,roll)&np.isfinite(r)); i=flat(i,r,e,fi); o_.append(pd.DataFrame({'p':p,'b':mins[fi[i]],'s':mins[e[i]],'R':r[i].astype(float),'rng':A[i]/abs(b.c.to_numpy()[i])}))
    return pd.concat(o_).sort_values('s',ignore_index=True)
def sh(l,x):
    o=[]
    for z in (x[x.s<C0],x[x.s>=C0]):
        w,q=z[z.R>0].R,z[z.R<=0].R; mm=z.groupby(pd.to_datetime(z.s*60,unit='s').dt.to_period('M')).R.sum(); o.append(f'n {len(z):4d} win {100*len(w)/len(z):.1f} avg {z.R.mean():+.3f} t {mm.sum()/(mm**2).sum()**.5:+.2f} loss {-q.mean()/w.mean() if len(q) else 0:.1f} |')
    y=pd.to_datetime(x.s*60,unit='s').dt.year; print(f'{l:22s}',*o,x.groupby(y).R.sum().round(1).tolist())
for nm,ps,side,sig,f in (('INDEX',I6,1,'dip band2','against200'),('SILVER',['XAGUSD'],-1,'up drop.75','any')):
    B=tr(ps,side,sig,f); print(nm,'average daily range %',round(100*B.rng.mean(),2)); sh('base',B)
    if len(ps)>1:
        [sh(p,B[B.p==p]) for p in ps]; sh('without US',B[~B.p.isin(ps[:2])])
    for l,k in (('cost 0',dict(cost=0.)),('cost .05%',dict(cost=5e-4)),('cost .1%',dict(cost=1e-3)),('stop .5',dict(sm=.5)),('stop 2',dict(sm=2.)),('target .05',dict(tm=.05)),('target .15',dict(tm=.15)),('target .2',dict(tm=.2)),('target .35',dict(tm=.35)),('target .5',dict(tm=.5)),('limit .1',dict(ent=.1)),('limit .25',dict(ent=.25)),('limit .5',dict(ent=.5)),('12 hours',dict(hold=720))): sh(l,tr(ps,side,sig,f,**k))
    for g in ('any','t200','against200'): sh('trend '+g,tr(ps,side,sig,g))
    for s2 in (('dip band1.5','dip 20low','dip rsi<5','dip vote3','dip vote4','every day') if side>0 else ('up band1.5','up rsi<10','up vote2','up vote3','every day')): sh(s2,tr(ps,side,s2,f))
    z=[tr(ps,side,sig,f,roll=r) for r in range(21,421,10)]; a=np.array([(x[x.s<C0].R.mean(),x[x.s>=C0].R.mean(),x.R.mean(),(x.R>0).mean()) for x in z]); print('40 shuffles: average R',a[:,2].mean().round(3),'win',a[:,3].mean().round(3),'as good overall',(a[:,2]>=B.R.mean()).mean(),'in both',((a[:,0]>=B[B.s<C0].R.mean())&(a[:,1]>=B[B.s>=C0].R.mean())).mean())
    for c in (2e-4,) if side>0 else (2e-4,1e-3):
        x=tr(ps,side,sig,f,cost=c); x=x[x.s>=C0].reset_index(drop=True); d=pd.to_datetime(x.s*60,unit='s'); g=1+.02*x.R; eq=g.cumprod(); mm=g.groupby(d.dt.to_period('M')).prod()-1; print('2% risk, cost',c,{int(y):round(100*(v-1),1) for y,v in g.groupby(d.dt.year).prod().items()},'losing months',(mm<0).groupby(mm.index.year).sum().tolist(),'months with trades',len(mm),'drop',round(100*(eq/eq.cummax()-1).min(),1),'hold h mean',round(((x.s-x.b)/60).mean(),1),'median',round(((x.s-x.b)/60).median(),1),'worst R',round(x.R.min(),2),'most open at once',max(((x.b<=t)&(x.s>t)).sum() for t in x.b))
