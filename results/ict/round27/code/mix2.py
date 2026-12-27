import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from mix import *
print('\nTEST'); 
for n in ('noise1.5_long','noise1.0_long','noise1.0','first_0.25_0.25'):
    for a,b in (('2023-01-01','2026-11-13'),('2026-01-01','2026-11-13')):
        q=T[n]; q=q[(q.date>=a)&(q.date<=b)].r; print(n,a[:4],'t',round(q.mean()/q.std()*len(q)**.5,2),'alone',show([n],a,b)); print('    +dips',show([n,'bounce','down3'],a,b))
