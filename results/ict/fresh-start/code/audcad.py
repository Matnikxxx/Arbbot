import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from fresh import *
X=pd.read_pickle(S+'fresh_cross_AUDCAD.pkl'); pd.set_option('display.width',220)
print('neighbours: fade, no turn, 8 days'); A=[]
for k,d in X[(X.turn==0)&(X['T']==8)].groupby(['lb','z','sm','tm']): a,b=st(d.R[d.sold<'2022']),st(d.R[d.sold>='2022']); A.append({**dict(zip(('lb','z','sm','tm'),k)),**a,**{x+'2':y for x,y in b.items()}})
print(pd.DataFrame(A).to_string(index=False))
d=X[(X.lb==20)&(X.z==2)&(X.turn==0)&(X.sm==1.5)&(X.tm==.75)&(X['T']==8)]
print(d.groupby(d.sold.dt.year).R.agg(n='count',win=lambda r:100*(r>0).mean(),R='sum').round(2).T.to_string())
n=d[d.sold>='2022']; m=n.groupby(n.sold.dt.to_period('M')).R.sum(); print('losing months',(m<0).groupby(m.index.year).sum().to_dict()); y=n[n.sold>='2026']; print(y.groupby(y.sold.dt.month).R.agg(['count','sum']).round(2).T.to_string()); print('sides',{s:st(g.R) for s,g in n.groupby('side')})
# random entries, same exits: every day in turn, both ways
q=raw('AUDCAD',FX['AUDCAD']); ny=q.index.tz_convert('America/New_York').tz_localize(None); mm=np.asarray(ny.hour*60+ny.minute); k=(mm>=1200)|(mm<1000); q=q[k]; ny=ny[k]; D=(ny+pd.Timedelta(hours=6)).normalize(); s=np.flatnonzero(np.r_[True,D[1:]!=D[:-1]]); e=np.r_[s[1:],len(q)]; O,H,L,C=(q[c].to_numpy() for c in('open','high','low','close')); atr=pd.Series(np.maximum.reduceat(H,s)-np.minimum.reduceat(L,s)).rolling(14).mean().to_numpy(); stamp=ny.as_unit('ns').asi8; W={}; NEG=(-O,-L,-H)
for i in range(60,len(s)-9):
    for sd in (1,-1):
        oo,hh,ll=(O,H,L) if sd>0 else NEG; a=s[i+1]; en=oo[a]; px,j=walk(oo,hh,ll,a,s[i+9],en-1.5*atr[i],en+.75*atr[i]); W[D[s[i+1]],sd]=((px-en)/abs(en)-2e-4-.02*(stamp[j]-stamp[a])/(86400e9*365))*abs(en)/(1.5*atr[i])
w=pd.Series(W); da=w.index.get_level_values(0); print('any day, either way: old',st(w[da<'2022']),'new',st(w[da>='2022']))
chk=np.array([w[x,y] for x,y in zip(d.date,d.side)]); print('replay max difference',np.abs(chk-d.R).max())
rng=np.random.default_rng(1); 
for nm,z,g in (('old',w[da<'2022'].to_numpy(),d[d.sold<'2022']),('new',w[da>='2022'].to_numpy(),n)): sim=rng.choice(z,(20000,len(g))); print(nm,'chance random entries do as well: avg',(sim.mean(1)>=g.R.mean()).mean().round(4),'win',((sim>0).mean(1)>=(g.R>0).mean()).mean().round(4))
