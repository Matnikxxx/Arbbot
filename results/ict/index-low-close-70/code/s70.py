import pandas as pd,os; S='/tmp/claude-0/s/444826703270/scratchpad/'; pd.set_option('display.width',270); T=[]
for f in ('tsc','sc3','sc4','f47_0','f47_61','r65_0','r65_61','r50_0','r50_61','g85','h90_4','h90_1','nine'):
    A=pd.read_pickle(S+f+'.pkl').rename(columns={'w2':'win2','a2':'avg2','trend':'f'}); A=A.loc[:,~A.columns.duplicated()].assign(src=f)
    for ro in sorted(A.roll.unique()):
        a=A[(A.roll==ro)&(A.n>=286)&(A.win>=70)]
        for t in (2.5,3.5): q=a[a.t>t]; print(f'{f:7s}','REAL' if not ro else 'SHUF',f'70%+, 26+ a year, t>{t}:',len(q),'then win',round(q.win2.mean(),1),'avg',round(q.avg2.mean(),3),'gained',round((q.avg2>0).mean(),2),'n2',q.n2.mean())
    T.append(A[A.roll==0])
A=pd.concat(T,ignore_index=True); A=A[(A.n>=286)&(A.win>=70)&(A.t>2.5)]; A['ryr']=(A.avg*A.n)/11; A['ryr2']=A.avg2*A.n2/4.87
print(A.groupby(['src','g','side','sig']).agg(k=('t','size'),n=('n','mean'),n2=('n2','mean'),win=('win','mean'),w2=('win2','mean'),avg=('avg','mean'),a2=('avg2','mean'),t=('t','mean'),t2=('t2','mean'),l2=('loss2','mean'),ryr=('ryr','mean'),ryr2=('ryr2','mean')).query('k>=3').sort_values('t',ascending=False).round(2).head(70).to_string())
c='src g side sig f entry ex n win avg t loss up n2 win2 avg2 t2 loss2 up2 ryr ryr2'.split(); print(A[(A.win2>=70)&(A.n2>=120)&(A.up2>=4)].sort_values('t',ascending=False)[c].head(40).round(2).to_string(index=False))
