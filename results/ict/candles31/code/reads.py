import pandas as pd,numpy as np,glob; S='/tmp/claude-0/s/444826703270/scratchpad/'; pd.set_option('display.width',250,'display.max_colwidth',90)
for f in sorted(glob.glob(S+'wfs_*.pkl')):
    A=pd.read_pickle(f); k=A[(A.win>=.52)&(A.h1>0)&(A.h2>0)&(A.recent>0)&(A.n_o>=10)]; print('\n',f[-8:],'candidates',len(A),'kept',len(k))
    for lo in (2,3,4,5): z=k[k.t>lo]; print(' clustered t >',lo,len(z),'old',round(z.avg.mean(),3),'next year',round(z.avg_o.mean(),3),'win',round(100*z.win_o.mean(),1),'profitable',round(100*(z.avg_o>0).mean()) if len(z) else '')
    print(k[k.t>3].groupby('group').agg(n=('t','size'),old=('avg','mean'),new=('avg_o','mean'),prof=('avg_o',lambda v:(v>0).mean())).round(3).to_string())
