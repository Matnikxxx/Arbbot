import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from day24 import *; import glob
K=pd.DataFrame(pd.read_pickle(S+'d24_keys.pkl'),columns=['roll','side','sig','f','dist','x']); ALL=sorted(f.split('d24_')[1][:6] for f in glob.glob(S+'d24_*_1.npz'))
GG={p:[p] for p in ALL}|{'US100+US500':['NSXUSD','SPXUSD'],'indexes+gold':['NSXUSD','SPXUSD','XAUUSD'],'majors':['EURUSD','GBPUSD','USDJPY','AUDUSD','USDCAD','NZDUSD','USDCHF'],'linked3':['AUDCAD','NZDCAD','EURGBP'],'linked6':['AUDCAD','NZDCAD','EURGBP','AUDNZD','EURCHF','CADCHF'],'indexes+linked3':['NSXUSD','SPXUSD','AUDCAD','NZDCAD','EURGBP'],'all forex':[p for p in ALL if p[:3] in('EUR','GBP','AUD','NZD','USD','CAD')],'6 indexes':['NSXUSD','SPXUSD','UKXGBP','FRXEUR','JPXJPY','HKXHKD']}
def tab(g):
    s=n=w=ls=0
    for p in GG[g]:
        d=np.load(S+f'd24_{p}_1.npz'); s=s+d['s']; n=n+d['n'].astype(np.int32); w=w+d['w'].astype(np.int32); ls=ls+d['l']
    def f(a,b): N=n[:,a:b].sum(1); W=w[:,a:b].sum(1); T=s[:,a:b].sum(1); Q=ls[:,a:b].sum(1); M=np.maximum; return N,100*W/M(N,1),T/M(N,1),T/np.sqrt((s[:,a:b]**2).sum(1)+1e-9),(-Q/M(N-W,1))/M((T-Q)/M(W,1),1e-6)
    a,b=f(0,108),f(108,191); yy=[(i,min(i+12,191)) for i in range(0,192,12)]; U=np.stack([s[:,i:j].sum(1)>0 for i,j in yy],1); L_=np.stack([(s[:,i:j]<0).sum(1) for i,j in yy],1)
    x=pd.DataFrame(dict(zip('n win avg t loss n2 win2 avg2 t2 loss2'.split(),(*a,*b)))); x['up1']=U[:,:9].sum(1); x['up']=U[:,9:].sum(1); x['lmax']=L_[:,9:].max(1); x['m4']=(n[:,108:190]>=4).mean(1); x['rpm']=s[:,108:190].mean(1); x=K.join(x); x.insert(0,'g',g); return x[(x.n>=108)&(x.n2>=83)]
if __name__=="__main__":
    with ProcessPoolExecutor(3) as ex: A=pd.concat(ex.map(tab,GG),ignore_index=True)
    A['ex']=A.x.map(lambda i:str(EX6[i])); A.to_pickle(S+'sc24.pkl'); pd.set_option('display.width',260); c='g side sig f dist ex n win avg t loss up1 n2 win2 avg2 t2 loss2 up lmax m4 rpm'.split()
    for fr,mn in (('1 a month',0),('4 a month',332)):
        for r in (0,61):
            a=A[(A.roll==r)&(A.n2>=mn)]; q=a[a.win>=90]; print(fr,'REAL' if not r else 'SHUF',len(a),'| 90%+ before 2020',len(q),'gained',(q.avg>0).sum(),'-> later win',round(q.win2.mean(),1),'avg',round(q.avg2.mean(),4),'| & t>2:',(q.t>2).sum(),'later win',round(q[q.t>2].win2.mean(),1),'avg',round(q[q.t>2].avg2.mean(),4),'gained',round((q[q.t>2].avg2>0).mean(),2),'| HINDSIGHT 90% & 7 up',((a.win2>=90)&(a.up==7)).sum(),'& <=2 losing',((a.win2>=90)&(a.up==7)&(a.lmax<=2)).sum(),'| both periods 90% & 7 up & gained',((a.win2>=90)&(a.up==7)&(a.win>=90)&(a.avg>0)).sum(),'max R/month',round(a[(a.win2>=90)].rpm.max(),2))
    a=A[A.roll==0]
    for l,q in (('90%+ before 2020 by t',a[a.win>=90].sort_values('t',ascending=False)),('90%+ since 2020, 7 up, by R a month',a[(a.win2>=90)&(a.up==7)].sort_values('rpm',ascending=False)),('90% both, gained both',a[(a.win>=90)&(a.win2>=90)&(a.avg>0)].sort_values(['up','t2'],ascending=False)),('85% both, gained both, by smaller t',a[(a.win>=85)&(a.win2>=85)].assign(k=lambda z:z[['t','t2']].min(axis=1)).sort_values('k',ascending=False))): print(l,len(q)); print(q[c].head(15).round(3).to_string(index=False))
