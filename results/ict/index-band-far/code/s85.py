import pandas as pd; S='/tmp/claude-0/s/444826703270/scratchpad/'; pd.set_option('display.width',260); T=[]
for f in ('tsc','sc3','sc4','nine','newx','newy','newyr','r12','r65_0','r65_61','r50_0','r50_61'):
    A=pd.read_pickle(S+f+'.pkl')
    if not hasattr(A,'columns') or 'loss2' not in A: print(f,'skipped',type(A),list(getattr(A,'columns',[]))[:8]); continue
    A=A.rename(columns={'w2':'win2','a2':'avg2','trend':'f'}); A=A.loc[:,~A.columns.duplicated()]
    if 'roll' not in A: A['roll']=0
    for ro in sorted(A.roll.unique()):
        a=A[(A.roll==ro)&(A.n>=30)]; q=a[(a.win>=85)&(a.loss<=2)]; q3=a[(a.win>=80)&(a.loss<=2.5)]
        print(f,'REAL' if ro==0 else f'SHUF{ro}',len(a),'| 85%+ & loss<=2:',len(q),'later win',round(q.win2.mean(),1),'loss',round(q.loss2.mean(),2),'avg',round(q.avg2.mean(),3),'kept both',((q.win2>=85)&(q.loss2<=2)).sum(),'| 80%+ & <=2.5:',len(q3),'later win',round(q3.win2.mean(),1),'loss',round(q3.loss2.mean(),2),'avg',round(q3.avg2.mean(),3),'kept',((q3.win2>=80)&(q3.loss2<=2.5)).sum())
    T.append(A[A.roll==0].assign(src=f))
A=pd.concat(T,ignore_index=True); A=A[A.n>=30]; c='src g side sig f entry ex n win avg t loss n2 win2 avg2 t2 loss2'.split()
print(A[(A.win>=85)&(A.loss<=2)].sort_values('n',ascending=False)[c].head(25).round(2).to_string(index=False))
print('good in both halves, 80%+ and loss<=2.5'); print(A[(A.win>=80)&(A.win2>=80)&(A.loss<=2.5)&(A.loss2<=2.5)&(A.n2>=10)].sort_values('n',ascending=False)[c].head(40).round(2).to_string(index=False))
