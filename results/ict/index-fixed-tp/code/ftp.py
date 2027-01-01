import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from nine import *
W={p:frame(p) for p in IDX}
def run(sm,tm,T,cost=2e-4,roll=0,every=False):
    o=[]
    for p in IDX:
        b,q,mins,live,now,nxt,end=W[p]; B,F,A=base(b); s=np.ones(len(b),bool) if every else B['vote3']; s=np.roll(s,roll) if roll else s
        r,e,fi=outs3(*(q[k].to_numpy(float) for k in('open','high','low')),live,mins,now,end,b.c.to_numpy(float),np.nan_to_num(A),float(sm),float(tm),T,.5,cost,.06,np.ones(len(b),bool)); nx=-1
        for i in np.flatnonzero(s&np.isfinite(r)).tolist():
            if fi[i]>nx: o.append((p,mins[fi[i]],mins[e[i]],r[i])); nx=e[i]
    return pd.DataFrame(o,columns=['p','b','s','R'])
def show(l,x):
    t,r=x.s.to_numpy(),x.R.to_numpy(); m=t<C; a,z=S_(r[m],t[m]),S_(r[~m],t[~m]); y=np.histogram(t,YR,weights=r)[0][11:]
    print(f'{l:22s}',*(f'n {v[0]:3d} win {v[1]:.1f} avg {v[2]:+.3f} t {v[3]:+.2f} loss {v[4]:.2f} up {v[5]} |' for v in (a,z)),'days held',round((x.s-x.b).mean()/1440,1),'max',round((x.s-x.b).max()/1440),y.round(1))
if __name__=="__main__":
    show('strategy 1',run(2.5,9,-5))
    for T in (5,10,60):
        for tm in (.25,.5,.75,1.,1.25,1.5,2.,2.5): show(f'TP {tm} days {T}',run(2.5,tm,T))
