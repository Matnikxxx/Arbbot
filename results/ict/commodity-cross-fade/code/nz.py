import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); import sc3; from sc3 import *
sc3.G={'NZDCAD':['NZDCAD'],'AUD+NZD/CAD':['AUDCAD','NZDCAD'],'CADs+AUDNZD':['AUDCAD','NZDCAD','AUDNZD']}
if __name__=="__main__":
    with ProcessPoolExecutor(3) as ex: A=pd.concat(ex.map(score,[(r,k) for r in (0,61,137) for k in (0,1)]))
    A['ex']=A.ex.map(lambda i:str(EX3[i])); A.to_pickle(S+'nz.pkl'); pd.set_option('display.width',250)
    for g in sc3.G:
        for ro in (0,61,137): q=A[(A.roll==ro)&(A.g==g)&(A.side=='both')&(A.win>=82)&(A.loss<=3.6)&(A.t>1.65)]; print(g,ro,len(q),'win2',q.win2.mean().round(1),'avg2',q.avg2.mean().round(3),'gained',(q.avg2>0).mean().round(2),'5up',(q.up2==5).mean().round(2))
    B=A[(A.roll==0)&(A.side=='both')&(A.win>=83)&(A.loss<=3.6)&(A.t>1.65)]
    for g in ('NZDCAD','AUD+NZD/CAD'): q=B[B.g==g]; print(q.sort_values('t',ascending=False).drop(columns='roll').head(22).round(2).to_string(index=False)); q=q[(q.up2==5)&(q.win2>=84)]; print('also fit 22-26:',len(q)); print(q.sort_values('n2',ascending=False).drop(columns='roll').head(25).round(2).to_string(index=False))
