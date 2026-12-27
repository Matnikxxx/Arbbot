exec(open('/tmp/claude-0/s/444826703270/scratchpad/grid.py').read().split('if __name__')[0])
import multiprocessing as mp
A=dict(tfs=(5,),until=720,sweep='any',tap=1,A=0,stack=1,bias=(),ex='swing_1.5_0.0',per=2)
B=dict(tfs=(5,10,15,30),until=600,sweep='',strong=0,pos=1,bias=('ema15',),ex='swing_20.0_1.0',per=2)
def daily(f):
    # daily context known before the session: cash-session bars 09:30-16:00 of earlier days
    d=pd.read_pickle(S+f+'.pkl'); n=d.index.tz_convert('America/New_York').tz_localize(None); m=n.hour*60+n.minute
    q=d[(m>=570)&(m<960)]; k=n[(m>=570)&(m<960)].normalize(); g=q.groupby(k); b=pd.DataFrame(dict(h=g.high.max(),l=g.low.min(),c=g.close.last(),n=g.size())); b=b[b.n>200]
    c=b.c; dl=c.diff(); up=dl.clip(lower=0).ewm(alpha=.5).mean(); dn=(-dl.clip(upper=0)).ewm(alpha=.5).mean()
    o=pd.DataFrame(dict(weak=(c-b.l)/(b.h-b.l),d1=dl<0,d2=(dl<0)&(dl.shift()<0),rsi=100*up/(up+dn),up200=c>c.rolling(200).mean()))
    return o.shift()     # row = trading day, values from the day before
def J(T,D):
    return T.join(D,on=pd.to_datetime(T.date))
def W(T):
    s=T.side>0
    T['dhalf']=np.where(s,T.weak<.5,T.weak>.5); T['drsi']=np.where(s,T.rsi<30,T.rsi>70); T['dd1']=np.where(s,T.d1==True,T.d1==False); T['dd2']=s&(T.d2==True); return T
if __name__=="__main__":
    for f,g in (('dev.pkl','NSXUSD'),('SPXUSD_dev.pkl','SPXUSD'),('XAUUSD_dev.pkl','XAUUSD')):
        G=load(f); print(g,'T1',{k:round(v,2) for k,v in one(A).items() if not isinstance(v,str)}); print(g,'T2',{k:round(v,2) for k,v in one(B).items() if not isinstance(v,str)})
    G=load('dev.pkl'); G=W(J(G,daily('NSXUSD')))
    g=[]
    for ctx in (('dhalf',),('drsi',),('dd1',),('dd2',)):
      for lo in (0,1):
        for c in P(tfs=[(1,2,3),(5,),(5,10,15,30),(15,30)],until=[600,660,720],sweep=['','any','sw_pd'],strong=[0,1],bias=[(),('ema15',)],ex=['swing_1.0_0.0','swing_1.5_0.0','swing_2.0_0.0','swing_3.0_0.0','swing_20.0_0.0','swing_20.0_1.0'],per=[1,2]):
            g.append({**c,'bias':c['bias']+ctx+(('side',) if lo else ())})
    with ProcessPoolExecutor(4,mp_context=mp.get_context('fork')) as ex: r=pd.DataFrame([x for x in ex.map(one,g,chunksize=20) if x])
    r.to_pickle(S+'grid_T3.pkl'); pd.set_option('display.width',250,'display.max_columns',30)
    print(len(g),(r.t>2).mean()); ok=r[(r.t1>.5)&(r.t2>.5)&(r.perwk>=.8)]; print(ok.sort_values('t',ascending=False).head(15).round(2).to_string(index=False)); print(ok[ok.win>54].sort_values('t',ascending=False).head(8).round(2).to_string(index=False)); print(ok.sort_values('losem').head(5).round(2).to_string(index=False))
