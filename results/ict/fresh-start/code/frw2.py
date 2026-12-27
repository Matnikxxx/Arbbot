import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); src=open('/tmp/claude-0/s/444826703270/scratchpad/frw.py').read().split("IX['NSXUSD']=")[0]; exec(src)
R=[]
for sd in range(50,56):
    q=world(sd,.85,.006); ny=q.index.tz_convert('America/New_York').tz_localize(None); m=np.asarray(ny.hour*60+ny.minute); k=(m>=1200)|(m<1000); q=q[k]; ny=ny[k]; d=(ny+pd.Timedelta(hours=6)).normalize(); s=np.flatnonzero(np.r_[True,d[1:]!=d[:-1]]); O,H,L=(q[c].to_numpy() for c in('open','high','low')); hi=np.maximum.reduceat(H,s); lo=np.minimum.reduceat(L,s); atr=pd.Series(hi-lo).rolling(14).mean().to_numpy()
    for i in range(20,len(s)-10):
        for side in (1,-1):
            oo,hh,ll=(O,H,L) if side>0 else (-O,-L,-H); a=s[i+1]; en=oo[a]
            for sm,tm in ((1,1),(1,.5),(2,1)):
                px,j=walk(oo,hh,ll,a,s[i+9],en-sm*atr[i],en+tm*atr[i]); R.append((sd,i//9,side,sm,tm,(px-en)/(sm*atr[i])))
D=pd.DataFrame(R,columns='sd w side sm tm R'.split())
for k,v in D.groupby(['sm','tm']): p=v.groupby(['sd','w','side']).R.sum().unstack().sum(axis=1); print(k,len(v),'both sides avg R',round(v.R.mean(),4),'t',round(p.sum()/(p**2).sum()**.5,2))
