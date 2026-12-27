import sys; sys.path.insert(0,'/home/user/Arbbot')
import numpy as np,pandas as pd
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
from arbbot.ict import histdata
S='/tmp/claude-0/s/444826703270/scratchpad/'
K=list(range(2011,2026))+[(2026,m) for m in range(1,13)]
def go(p):
    d=histdata.load(p,K,Path('data/ict/histdata'),0,(0,1e6)); n=d.index.tz_convert('America/New_York').tz_localize(None); m=n.hour*60+n.minute
    day=(n+pd.Timedelta(hours=6)).normalize(); k=(m%30<5); s=m//30
    q=pd.DataFrame(dict(day=day[k],s=np.asarray(s)[k],o=d.open.to_numpy()[k])); P=q.drop_duplicates(['day','s']).pivot(index='day',columns='s',values='o').reindex(columns=range(48))
    g=d.groupby(day); D=pd.DataFrame(dict(o=g.open.first(),h=g.high.max(),l=g.low.min(),c=g.close.last(),n=g.size()))
    ok=(D.n>600)&(D.index.weekday<5); P=P.reindex(D.index)[ok]; pd.to_pickle((P,D[ok]),S+f'hh_{p}.pkl'); return p,len(P),str(P.index[-1].date())
if __name__=="__main__":
    with ProcessPoolExecutor(3) as ex:
        for r in ex.map(go,sys.argv[1:]): print(r,flush=True)
