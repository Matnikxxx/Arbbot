src=open('/tmp/claude-0/s/444826703270/scratchpad/b1.py').read().split('if __name__=="__main__":\n    for f,g')[0]
exec(src)
import time
T3=[]
for ctx in (('dhalf',),('drsi',),('dd1',),('dd2',)):
  for lo in (0,1):
    for c in P(tfs=[(1,2,3),(5,),(5,10,15,30),(15,30)],until=[600,660,720],sweep=['','any','sw_pd'],strong=[0,1],bias=[(),('ema15',)],ex=['swing_1.0_0.0','swing_1.5_0.0','swing_2.0_0.0','swing_3.0_0.0','swing_20.0_0.0','swing_20.0_1.0'],per=[1,2]):
        T3.append({**c,'bias':c['bias']+ctx+(('side',) if lo else ())})
MO=pd.period_range('2023-01','2026-11',freq='M')
def ev(c):
    q=ifvg.pick(G[mask(G,c)],c['ex'],c['per']); d={k:str(v) for k,v in c.items()}
    if len(q)<20: return {**d,'n':len(q)}
    m=q.groupby(q.date.dt.to_period('M')).r.sum().reindex(MO).fillna(0); y=q[q.date>='2026']; r=q.r
    return {**d,'n':len(q),'avg':r.mean(),'t':r.mean()/r.std()*len(r)**.5,'win':100*(r>0).mean(),'n26':len(y),'win26':100*(y.r>0).mean() if len(y) else 0,'sum26':y.r.sum(),'lose26':int((m['2026-01':]<0).sum()),**{f'lose{k}':int((m[f'{k}-01':f'{k}-12']<0).sum()) for k in (2023,2024,2025)}}
if __name__=="__main__":
    t0=time.time(); G=W(J(load('sealed.pkl'),daily('NSXUSD'))); G=G.sort_values(['t','tf'],ascending=[True,False])
    with ProcessPoolExecutor(4,mp_context=mp.get_context('fork')) as ex:
        for n,g in (('T1',T1),('T2',T2),('T3',T3)):
            r=pd.DataFrame(ex.map(ev,g,chunksize=40)) if 0 else None
    for n,g in (('T1',T1),('T2',T2),('T3',T3)):
        with ProcessPoolExecutor(4,mp_context=mp.get_context('fork')) as ex: r=pd.DataFrame(list(ex.map(ev,g,chunksize=40)))
        r.to_pickle(S+f'all_{n}.pkl'); print(n,len(r),round(time.time()-t0),flush=True)
