# fixed 1:1 (target = stop) and early exits, on daily signals and minute fills. Ranked by win rate before 2022. Run: o11.py <roll> <ex set>
import sys,time; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); import r65 as Z; from r65 import *
Z.EXR=[(s,s,d) for s in (.25,.5,.75,1.,1.5,2.,3.) for d in (5,20)]
def sco(T,ps):
    D=dict(T); out=[]; tot=0
    for k in dict.fromkeys(k[2:] for k in D):
        for sd in ((1,-1),(1,),(-1,)):
            L_=[D[(p,s,*k)] for p in ps for s in sd if (p,s,*k) in D]
            if not L_: continue
            t=np.concatenate([x[1] for x in L_]); r=np.concatenate([x[2] for x in L_]).astype(float); m=t<C
            if m.sum()<33 or (~m).sum()<10: continue
            tot+=1
            if (r[m]>0).mean()>=.6: out.append((len(sd)*sd[0],*k[:-1],str(Z.EXR[k[-1]]),*S_(r[m],t[m]),*S_(r[~m],t[~m])))
    return out,tot
def job(a):
    g,ro=a; o,n=sco([y for p in GR[g] for y in one((p,ro))],GR[g]); return [(g,*x,ro) for x in o],n
if __name__=="__main__":
    t0=time.time(); n='n win avg t loss up yrs lm'.split(); ro=int(sys.argv[1])
    with ProcessPoolExecutor(2) as ex: X=list(ex.map(job,[(g,ro) for g in sorted(GR,key=lambda g:-len(GR[g]))]))
    A=pd.DataFrame([x for r,_ in X for x in r],columns=['g','side','sig','f','entry','ex']+n+[a+'2' for a in n]+['roll']); A.to_pickle(S+f'o11_{ro}.pkl')
    print('REAL' if not ro else 'SHUF',sum(k for _,k in X),'versions; 33+ trades: best',round(A.win.max(),1),*[f'>={v}: {(A.win>=v).sum()}' for v in (90,85,80,75,70)],'|',round(time.time()-t0),'s')
    for v,k in ((75,33),(70,100),(65,250)): q=A[(A.win>=v)&(A.n>=k)]; print(f'  {v}%+ with {k}+ trades:',len(q),'later win',round(q.win2.mean(),1),'avg',round(q.avg2.mean(),3))
