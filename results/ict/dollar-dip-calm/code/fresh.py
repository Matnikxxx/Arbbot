import sys,time,itertools; sys.path.insert(0,'/home/user/Arbbot'); sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad')
import numpy as np,pandas as pd; from pathlib import Path; from concurrent.futures import ProcessPoolExecutor
from arbbot.ict import histdata; from arbbot.ict.run import _years; from world import M as IX
S='/tmp/claude-0/s/444826703270/scratchpad/'
FX={'EURGBP':(.6,1.1),'AUDNZD':(.9,1.5),'EURCHF':(.8,1.6),'AUDCAD':(.7,1.2),'NZDCAD':(.6,1.1),'GBPCHF':(.9,1.8),'USDCAD':(.8,1.7),'USDCHF':(.6,1.3),'EURJPY':(80,250)}
def raw(p,pr):
    f=Path(S+p+'.pkl')
    if f.exists(): return pd.read_pickle(f)
    q=histdata.load(p,_years({'start':'2011-01-01','end':'2026-12-31'}),Path('data/ict/histdata'),0,pr); q.to_pickle(f); return q
def walk(o,h,l,a,z,sl,tp,live=None):                                  # long; stop counted first inside one minute
    v=slice(a,z); x1=l[v]<=sl; x2=h[v]>tp
    if live is not None: x1&=live[v]; x2&=live[v]
    j1=int(x1.argmax()) if x1.any() else 9**9; j2=int(x2.argmax()) if x2.any() else 9**9
    if j1<=j2 and j1<9**9: return min(sl,o[a+j1]),a+j1
    if j2<9**9: return (tp if j2==0 else max(tp,o[a+j2])),a+j2
    return o[z],z
def gaps(p):
    tz,a0,b0,cost,pr=IX[p]; q=raw(p,pr); 
    if p=='GRXEUR': q=q[q.index<'2020-06-13']
    lt=q.index.tz_convert(tz).tz_localize(None); m=np.asarray(lt.hour*60+lt.minute); k=(m>=a0)&(m<b0)&np.asarray(lt.weekday<5); x=q[k]; m=m[k]; d=lt[k].normalize(); s=np.flatnonzero(np.r_[True,d[1:]!=d[:-1]]); e=np.r_[s[1:],len(x)]; O,H,L,C=(x[c].to_numpy() for c in('open','high','low','close')); D=d[s]
    hi=np.maximum.reduceat(H,s); lo=np.minimum.reduceat(L,s); cl=C[e-1]; op=O[s]; atr=pd.Series(hi-lo).rolling(14).mean().to_numpy(); ma=pd.Series(cl).rolling(50).mean().to_numpy(); out=[]
    ok=np.asarray((m[s]==a0)&(e-s>.6*(b0-a0)))
    for i in range(51,len(s)):
        if not (ok[i] and ok[i-1]) or (D[i]-D[i-1]).days>5: continue
        g=(op[i]-cl[i-1])/atr[i-1]; 
        if not .05<abs(g)<1.5: continue
        side=-1 if g>0 else 1; dist=abs(op[i]-cl[i-1]); oo,hh,ll=(O,H,L) if side>0 else (-O,-L,-H); en=oo[s[i]]
        inside=lo[i-1]<=op[i]<=hi[i-1]; tr=(cl[i-1]>ma[i-1])==(side>0); yd=(cl[i-1]>op[i-1])==(side>0)
        for part in (.5,.75,1.):
            for sm in (1,1.5,2):
                t=part*dist; px,j=walk(oo,hh,ll,s[i],e[i]-1,en-sm*t,en+t); out.append((p,D[i],side,abs(g),inside,tr,yd,D[i].weekday(),part,sm,(px-en)/abs(en)-cost,(px-en-cost*abs(en))/(sm*t)))
    return pd.DataFrame(out,columns='p date side g inside trend yday wd part sm r R'.split())
def cross(p):
    q=raw(p,FX[p]); ny=q.index.tz_convert('America/New_York').tz_localize(None); m=np.asarray(ny.hour*60+ny.minute); live=(m>=1200)|(m<1000); q=q[live]; ny=ny[live]; d=(ny+pd.Timedelta(hours=6)).normalize(); s=np.flatnonzero(np.r_[True,d[1:]!=d[:-1]]); e=np.r_[s[1:],len(q)]; O,H,L,C=(q[c].to_numpy() for c in('open','high','low','close')); D=d[s]; c=pd.Series(C[e-1]); hi=np.maximum.reduceat(H,s); lo=np.minimum.reduceat(L,s); atr=pd.Series(hi-lo).rolling(14).mean().to_numpy(); n=len(s); out=[]; memo={}; NEG=(-O,-L,-H); stamp=ny.as_unit('ns').asi8
    good=np.asarray((e-s)>600); cost=2e-4 if p not in('USDCAD','USDCHF') else 1.5e-4
    for lb in (10,20,50):
        z=((c-c.rolling(lb).mean())/c.rolling(lb).std()).to_numpy()
        for zz in (1.5,2,2.5):
            for turn in (0,1):
                sg=np.where((z>zz) if not turn else (np.r_[0,z[:-1]]>zz)&(np.diff(np.r_[0,c])<0),-1,0)+np.where((z<-zz) if not turn else (np.r_[0,z[:-1]]<-zz)&(np.diff(np.r_[0,c])>0),1,0)
                for sm,tm in ((1,1),(1,.5),(1.5,1),(1.5,.75),(2,1),(.75,.75)):
                    for T in (3,8):
                        nx=0
                        for i in np.flatnonzero(sg).tolist():
                            if i<60 or i<nx or i+1+T>=n or not good[i]: continue
                            side=int(sg[i]); oo,hh,ll=(O,H,L) if side>0 else NEG; a=s[i+1]; en=oo[a]; key=(i,side,sm,tm,T)
                            if key not in memo: px,j=walk(oo,hh,ll,a,s[i+1+T],en-sm*atr[i],en+tm*atr[i]); memo[key]=(px,j,int(np.searchsorted(s,j,side='right')-1))
                            px,j,nx=memo[key]
                            net=(px-en)/abs(en)-cost-.02*(stamp[j]-stamp[a])/(86400e9*365); out.append((p,D[i+1],ny[j].normalize(),side,lb,zz,turn,sm,tm,T,net,net*abs(en)/(sm*atr[i])))
    return pd.DataFrame(out,columns='p date sold side lb z turn sm tm T r R'.split())
def st(r): r=np.asarray(r); return dict(n=len(r),win=round(100*(r>0).mean(),1),avg=round(r.mean(),3),t=round(r.mean()/r.std()*len(r)**.5,2),lossw=round(-r[r<=0].mean()/r[r>0].mean(),2)) if len(r)>5 and (r<=0).any() and (r>0).any() else {}
def job(k):
    f=Path(S+f'fresh_{k[0]}_{k[1]}.pkl')
    if not f.exists(): (gaps if k[0]=='gap' else cross)(k[1]).to_pickle(f)
    return k
if __name__=="__main__":
    t0=time.time(); 
    with ProcessPoolExecutor(4) as ex:
        for k in ex.map(job,[('cross',p) for p in FX]+[('gap',p) for p in IX]): print(k,round(time.time()-t0),flush=True)
