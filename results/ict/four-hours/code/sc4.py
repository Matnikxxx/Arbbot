import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from day4 import *
GG={p:[p] for p in MK4}|{'US100+US500':MK4[:2],'indexes+gold':MK4[:3],'majors':MK4[3:8],'crosses':MK4[8:],'forex':MK4[3:],'all':MK4}
def tab(a):
    tf,ro=a; K=pd.read_pickle(S+f'd4_keys_{tf}.pkl'); D={p:np.load(S+f'd4_{p}_{tf}_{ro}.npz') for p in MK4}; D={p:{k:v[k] for k in 'snw'} for p,v in D.items()}; out=[]
    for g,ps in GG.items():
        s=sum(D[p]['s'] for p in ps); n=sum(D[p]['n'].astype(np.int32) for p in ps); w=sum(D[p]['w'].astype(np.int32) for p in ps); f=lambda a,b:(n[:,a:b].sum(1),100*w[:,a:b].sum(1)/np.maximum(n[:,a:b].sum(1),1),s[:,a:b].sum(1)/np.maximum(n[:,a:b].sum(1),1),s[:,a:b].sum(1)/np.sqrt((s[:,a:b]**2).sum(1)+1e-9))
        a,b=f(0,108),f(108,191); y=np.stack([s[:,i:i+12].sum(1) for i in range(108,192,12)],1); lm=np.stack([(s[:,i:min(i+12,191)]<0).sum(1) for i in range(108,192,12)],1); mt=(n[:,108:190]>=4).mean(1)
        x=pd.DataFrame(dict(zip('n win avg t n2 win2 avg2 t2'.split(),(*a,*b)))); x['up']=(y>0).sum(1); x['lmax']=lm.max(1); x['lmean']=lm.mean(1); x['m4']=mt; x['rpm']=s[:,108:190].mean(1); x['k']=range(len(x)); x=x[(x.n2>=4*83*.7)&(x.n>=300)]; x.insert(0,'g',g); out.append(x)
    X=pd.concat(out,ignore_index=True); kk=pd.DataFrame(K,columns=['side','sig','f','win_','ent','x']); X=X.join(kk,on='k'); X['ex']=X.x.map(lambda i:str(EX4[i])); return X.assign(tf=tf,roll=ro)
if __name__=="__main__":
    tfs=[int(v) for v in sys.argv[1].split(',')]
    with ProcessPoolExecutor(1) as ex: A=pd.concat(ex.map(tab,[(t,r) for t in tfs for r in (0,61)]),ignore_index=True)
    A.to_pickle(S+'sc4day.pkl'); pd.set_option('display.width',250)
    for t in tfs:
        for r in (0,61):
            a=A[(A.tf==t)&(A.roll==r)]; l=f"{t}m {'REAL' if not r else 'SHUF'} {len(a)}"
            print(l,'| 85%+ 2011-19:',(a.win>=85).sum(),'of them gained',((a.win>=85)&(a.avg>0)).sum(),'later avg',round(a[(a.win>=85)].avg2.mean(),3),'| t>3:',(a.t>3).sum(),'later avg',round(a[a.t>3].avg2.mean(),4),'gained',round((a[a.t>3].avg2>0).mean(),2),'win',round(a[a.t>3].win2.mean(),1),'| HINDSIGHT 2020+: 85% & 7 up & <=2 losing months',((a.win2>=85)&(a.up==7)&(a.lmax<=2)).sum(),'; any win, 7 up & <=2:',((a.up==7)&(a.lmax<=2)).sum(),'; <=3:',((a.up==7)&(a.lmax<=3)).sum(),'; 85% & 7 up:',((a.win2>=85)&(a.up==7)).sum(),'; fewest worst-year losing months with 7 up',a[a.up==7].lmax.min(),flush=True)
    a=A[A.roll==0]; c='tf g side sig f win_ ent ex n win avg t n2 win2 avg2 t2 up lmax lmean m4 rpm'.split()
    for l,q in (('best t before 2020',a.sort_values('t',ascending=False)),('hindsight: 85%+ and gained most years',a[a.win2>=85].sort_values(['up','t2'],ascending=False)),('hindsight: fewest losing months',a[a.up==7].sort_values(['lmax','lmean']))): print(l); print(q[c].head(14).round(3).to_string(index=False))
