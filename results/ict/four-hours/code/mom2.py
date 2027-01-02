# the same fixed rule on markets that played no part in choosing it, and on random walks at zero cost
import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); import mom; from mom import *; import two,day4; from pathlib import Path; from arbbot.ict import ifvg
def a(p):
    mom.PP.clear(); mom.PP[p]=prep(p,15); return tr(ps=[p])
def rw(sd):
    exec(open(S+'frw.py').read().split("IX['NSXUSD']=")[0],globals()); q=world(sd,15000.,.012,1100); f=f'rwd{sd}'; q.to_pickle(S+f+'.pkl'); two.IDX=day4.IDX=(f,); two.days=lambda p:ifvg.cash_days(q); mom.PP.clear(); mom.PP[f]=prep(f,15); x=tr(ps=[f],cm=0); Path(S+f+'.pkl').unlink(); return x
if __name__=="__main__":
    with ProcessPoolExecutor(3) as ex: X=list(ex.map(a,('UKXGBP','FRXEUR','GRXEUR','JPXJPY','AUXAUD','HKXHKD','XAGUSD'))); W=pd.concat(ex.map(rw,range(900,924)))
    for x in X: sh(x.p.iloc[0],x)
    sh('all unseen',pd.concat(X)); sh('unseen, no silver',pd.concat(X[:-1])); r=W.R; print('random walk',len(r),'win',round(100*(r>0).mean(),1),'avg',round(r.mean(),4),'t',round(r.mean()/r.std()*len(r)**.5,2))
