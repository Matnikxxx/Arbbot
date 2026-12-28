import pandas as pd; S='/tmp/claude-0/s/444826703270/scratchpad/'; pd.set_option('display.width',260)
O=[]
for f in ('tsc','sc3','sc4','r12'):
    A=pd.read_pickle(S+f+'.pkl'); 
    if 'loss2' in A: O.append(A.rename(columns={'w2':'win2','a2':'avg2','trend':'f'}).assign(src=f))
for r in (0,61): O.append(pd.read_pickle(S+f'r65_{r}.pkl').assign(src='r65')); O.append(pd.read_pickle(S+f'r50_{r}.pkl').assign(src='r50'))
for A in O:
    for ro in sorted(A.roll.unique()):
        a=A[(A.roll==ro)&(A.n>=44)]; q=a[(a.win>=65)&(a.loss<=.65)]; k=q[(q.win2>=65)&(q.loss2<=.65)]
        print(A.src.iloc[0],'REAL' if ro==0 else f'SHUFFLED{ro}',len(a),'| 65%+ and loss<=0.65 win before 2022:',len(q),'after: win',round(q.win2.mean(),1),'loss',round(q.loss2.mean(),2),'avg',round(q.avg2.mean(),3),'| still both after:',len(k))
        if ro==0 and len(q): print(q.sort_values('t',ascending=False)[['g','side','sig','f','entry','ex','n','win','avg','t','loss','n2','win2','avg2','loss2']].head(8).round(2).to_string(index=False))
print('\nfrontier: best rules by win rate at each loss size, real, picked before 2022 (n>=66, t>2.5), and later')
A=pd.concat([x[x.roll==0] for x in O if x.src.iloc[0] in('r12','r50','r65','tsc')],ignore_index=True)
for lo,hi in ((0,.45),(.45,.55),(.55,.65),(.65,.8),(.8,1),(1,1.3)):
    q=A[(A.loss>lo)&(A.loss<=hi)&(A.n>=66)&(A.t>2.5)].nlargest(50,'win'); print(f'loss {lo}-{hi} wins: top 50 before {q.win.mean():.1f} (max {q.win.max():.1f}) after {q.win2.mean():.1f}, loss after {q.loss2.mean():.2f}, avg after {q.avg2.mean():+.3f}')
q=A[(A.win>=57)&(A.win2>=57)&(A.loss<=.85)&(A.loss2<=.85)&(A.n>=66)&(A.t>2.5)]; print('57%+ in both halves with loss<=0.85:',len(q)); print(q.assign(ws=q[['win','win2']].min(axis=1)).sort_values('ws',ascending=False)[['src','g','side','sig','f','entry','ex','n','win','avg','t','loss','up','n2','win2','avg2','t2','loss2','up2']].head(45).round(2).to_string(index=False))
