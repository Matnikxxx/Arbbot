# forex: a rule must hold in both the years before 2011 and 2011-2021; then 2022-2026 is read
import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from f47 import *
PO={'USDJPY':'USDJPYold','AUDUSD':'AUDUSDold','EURGBP':'EURGBPold','NZDCAD':'NZCsynA','AUDCAD':'AUDCADold','NZDUSD':'NZDUSDold','USDCAD':'USDCADold'}
C0=int(pd.Timestamp('2011-01-01').value//(60*10**9))
def jt(a):
    p,ro=a; N=dict(one47(p,ro)); O={k[1:]:v for k,v in one47(PO[p],ro)}; out=[]
    for k,(b,t,r) in N.items():
        if k[1:] not in O: continue
        _,t0_,r0=O[k[1:]]; m0=t0_<C0; m=(t<C); r=r.astype(float); x=S_(r0[m0].astype(float),t0_[m0]); y=S_(r[m],t[m])
        if m0.sum()>=15 and m.sum()>=30: out.append((p,*k[1:5],str(XQ[k[5]]),*x[:5],*y[:5],*S_(r[~m],t[~m])[:5],ro))
    return out
if __name__=="__main__":
    from arbbot.ict import histdata
    for p in ('NZDUSD','USDCAD'):
        if not Path(S+p+'old.pkl').exists(): histdata.load(p,list(range(2005,2011)),Path('/home/user/Arbbot/data/ict/histdata'),0,(0,1e6)).to_pickle(S+p+'old.pkl')
    with ProcessPoolExecutor(4) as ex: X=[x for r in ex.map(jt,[(p,ro) for ro in (0,61) for p in PO]) for x in r]
    A=pd.DataFrame(X,columns=['p','side','sig','f','entry','ex']+[a+b for b in '012' for a in ('n','win','avg','t','loss')]+['roll']); A.to_pickle(S+'t47.pkl'); pd.set_option('display.width',260)
    for w,l in ((80,2.5),(75,2.5),(70,2)):
        for ro in (0,61): a=A[A.roll==ro]; q=a[(a.win0>=w)&(a.win1>=w)&(a.loss0<=l)&(a.loss1<=l)&(a.avg0>0)&(a.avg1>0)]; print('REAL' if not ro else 'SHUF',len(a),f'{w}%+/{l} in both decades:',len(q),'then win',round(q.win2.mean(),1),'loss',round(q.loss2.mean(),2),'avg',round(q.avg2.mean(),3),'gained',round((q.avg2>0).mean(),2),q.p.value_counts().to_dict())
    a=A[A.roll==0]; q=a[(a.win0>=74)&(a.win1>=74)&(a.loss0<=2.5)&(a.loss1<=2.5)&(a.avg0>0)&(a.avg1>0)]; print(q.assign(tt=q.t0+q.t1).sort_values('tt',ascending=False).drop(columns='roll').head(30).round(2).to_string(index=False))
