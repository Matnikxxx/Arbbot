exec(open('/tmp/claude-0/s/444826703270/scratchpad/l.py').read())
import itertools,sys
from concurrent.futures import ProcessPoolExecutor
CO=['t','tf','side','date','min','speed','body','over','stack','drop','pos','smt','risk_adr']
def load(f):
    T=pd.read_pickle(S+f); T=T[(T['min']>=570)&(T['min']<720)].copy()
    T['keys']=T.sw_pd|T.sw_asia|T.sw_lon|T.sw_on; T['any']=T['keys']|(T.sw_m5>0); return T
def mask(T,c):
    m=T.tf.isin(c['tfs'])&(T['min']<c['until'])
    if c['sweep']: m&=T[c['sweep']]
    if c.get('tap'): m&=T.tap15|T.tap60|T.tap240
    if c.get('A'): m&=(T.speed<=5)&(T.body>=.6)&(T.over<=.5)
    if c.get('stack'): m&=T['stack']>=2
    for b in c['bias']: m&=T[b]>0
    if c.get('strong'): m&=T.body>=.7
    if c.get('pos'): m&=T.pos>=.6
    return m
def stats(q):
    if len(q)<50: return None
    r=q.r; a=r[q.date<'2017']; b=r[q.date>='2017']; mo=r.groupby(q.date.dt.to_period('M')).sum()
    w=(r>.05).sum(); l=(r<-.3).sum(); f=lambda r:r.mean()/r.std()*len(r)**.5 if len(r)>5 else 0
    return dict(n=len(q),avg=r.mean(),t=f(r),t1=f(a),t2=f(b),win=100*w/max(w+l,1),nonloss=100*(1-l/len(r)),losem=100*(mo<0).mean(),perwk=len(q)/624)
def one(c): 
    q=ifvg.pick(G[mask(G,c)],c['ex'],c['per']); s=stats(q); return {**{k:str(v) for k,v in c.items()},**s} if s else None
def P(**k): return [dict(zip(k,v)) for v in itertools.product(*k.values())]
T1=P(tfs=[(1,2,3),(5,),(1,2,3,5)],until=[600,660,720],sweep=['keys','any'],tap=[0,1],A=[0,1],stack=[0,1],bias=[(),('ema60',),('sma200',)],ex=['swing_1.0_0.0','swing_1.0_0.5','swing_1.5_0.0','swing_2.0_0.0','swing_2.0_1.0','swing_liq_0.0','swing_liq_1.0','gap_2.0_0.0'],per=[1,2])
T2=P(tfs=[(3,5),(5,10),(5,10,15,30),(15,30)],until=[600,660,720],sweep=['','any','keys','sw_pd'],strong=[0,1],pos=[0,1],bias=[(),('ema15',),('ema15','mid'),('ema60','mid'),('ema60','ema240')],ex=['swing_1.0_0.0','swing_1.5_0.0','swing_2.0_0.0','swing_3.0_0.0','swing_3.0_1.0','swing_20.0_0.0','swing_20.0_1.0'],per=[1,2])
if __name__=="__main__":
    G=load('dev.pkl')
    import multiprocessing as mp
    for n,g in (('T1',T1),('T2',T2)):
        with ProcessPoolExecutor(4,mp_context=mp.get_context('fork')) as ex: r=pd.DataFrame([x for x in ex.map(one,g,chunksize=20) if x])
        r.to_pickle(S+f'grid_{n}.pkl'); print('\n',n,len(g),'share with t>0',round((r.t>0).mean(),3),'t>2',(r.t>2).mean().round(3))
        k=[c for c in r if c not in('t1','t2')]; ok=r[(r.perwk>=1)&(r.t1>.5)&(r.t2>.5)]
        pd.set_option('display.width',250,'display.max_columns',30); print(ok.sort_values('t',ascending=False).head(15).round(3).to_string(index=False)); print('fewest losing months:'); print(ok.sort_values('losem').head(6).round(3).to_string(index=False)); print('highest win'); print(r[r.perwk>=1].sort_values('win',ascending=False).head(4).round(3).to_string(index=False))
