import pandas as pd; S='/tmp/claude-0/s/444826703270/scratchpad/'; pd.set_option('display.width',270); T=[]
for f in ('h90_4','h90_1','f47_0','f47_61','nine','sc3','sc4','r50_0','r50_61','g85'):
    A=pd.read_pickle(S+f+'.pkl').rename(columns={'w2':'win2','a2':'avg2','trend':'f'}); A=A.loc[:,~A.columns.duplicated()]
    for ro in sorted(A.roll.unique()):
        a=A[(A.roll==ro)&(A.n>=40)]
        for w,l in ((90,3),(88,3.3)): q=a[(a.win>=w)&(a.loss<=l)]; print(f'{f:7s}','REAL' if not ro else 'SHUF',f'{w}%+ loss<={l}:',len(q),'then win',round(q.win2.mean(),1),'loss',round(q.loss2.mean(),2),'avg',round(q.avg2.mean(),3),'gained',round((q.avg2>0).mean(),2),'kept',((q.win2>=w-1)&(q.loss2<=l+.3)&(q.avg2>0)).sum())
    T.append(A[A.roll==0].assign(src=f))
A=pd.concat(T,ignore_index=True); A=A[(A.n>=40)&(A.win>=88)&(A.loss<=3.3)&(A.n2>=12)]; c='src g side sig f entry ent stop N th ex n win avg t loss up n2 win2 avg2 t2 loss2 up2'.split()
z=A[(A.win2>=88)&(A.loss2<=3.3)&(A.up2>=4)]; print(len(z)); print(z.sort_values('n',ascending=False)[c].head(45).round(2).to_string(index=False)); print(z.groupby(['src','g','side','sig']).size().sort_values(ascending=False).head(30).to_string())
