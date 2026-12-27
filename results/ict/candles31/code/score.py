# rule fixed before reading: patterns with win>=52% and gain in both halves of 2011-2022, ranked by t; judged on 2023-2026
import sys,glob,pandas as pd,numpy as np
S='/tmp/claude-0/s/444826703270/scratchpad/'; pd.set_option('display.width',260,'display.max_colwidth',95)
A=[]
for f in sorted(glob.glob(S+'mine_*.pkl')):
    d=pd.read_pickle(f); d=d[(d.n_t>=30)]; A.append(d); p=d.p.iloc[0]; s=f'{p}: '
    for n in (0,1):
        z=d[d.null==n]; k=z[(z.win>=.52)&(z.h1>0)&(z.h2>0)].sort_values('t',ascending=False); u=k.head(50)
        s+=f"{'REAL' if n==0 else 'LUCK'} best t {z.t.max():.1f}, kept {len(k)}, top50 old avg {u.avg.mean():+.3f} new avg {u.avg_t.mean():+.3f} new win {100*u.win_t.mean():.0f}% profitable {100*(u.avg_t>0).mean():.0f}% | "
    print(s)
A=pd.concat(A); r=A[(A.null==0)&(A.win>=.52)&(A.h1>0)&(A.h2>0)]; lim=A[A.null==1].groupby('p').t.max(); g=r[r.t>r.p.map(lim)]
print('\nabove the best scrambled t:',len(g),'new avg',round(g.avg_t.mean(),3),'profitable',round(100*(g.avg_t>0).mean()) if len(g) else '')
print(g.sort_values('t',ascending=False).head(30).drop(columns='null').round(3).to_string(index=False))
