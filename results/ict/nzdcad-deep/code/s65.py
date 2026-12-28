import pandas as pd; S='/tmp/claude-0/s/444826703270/scratchpad/'; pd.set_option('display.width',260)
D={r:pd.read_pickle(S+f'r65_{r}.pkl') for r in (0,61)}
for ro,A in D.items():
    a=A[(A.win>=65)&(A.loss<=1.3)&(A.n>=110)&(A.t>2.5)]; b=a[(a.win2>=65)&(a.loss2<=1.3)&(a.avg2>0)]
    print('REAL' if ro==0 else 'SHUFFLED',len(A),'picked',len(a),'| after: win',a.win2.mean().round(1),'loss',a.loss2.mean().round(2),'avg',a.avg2.mean().round(3),'gained',(a.avg2>0).mean().round(2),'| kept 65+',len(b))
A=D[0]; a=A[(A.win>=65)&(A.loss<=1.3)&(A.n>=110)&(A.t>2.5)]
print(a.groupby(['g','side','sig','f']).agg(k=('t','size'),n=('n','mean'),win=('win','mean'),w2=('win2','mean'),n2=('n2','mean'),avg=('avg','mean'),a2=('avg2','mean'),l=('loss','mean'),l2=('loss2','mean'),t=('t','mean'),t2=('t2','mean'),up=('up','mean'),up2=('up2','mean')).query('k>=4').sort_values('t',ascending=False).round(2).head(60).to_string())
