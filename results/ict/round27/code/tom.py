import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from mix import *; import mix
b=ifvg.cash_days(df); d=b.index; o=b.o.to_numpy(); per=pd.Series(d.to_period('M')); L=[]
last=np.flatnonzero((per!=per.shift(-1)).to_numpy())[:-1]
for i in last:                       # open of the month's last day to the open of the new month's 4th day
    if i+4<len(d): L.append((d[i],d[i+4],o[i+4]/o[i]-1-2e-4-.06*(d[i+4]-d[i]).days/365))
T['tom']=pd.DataFrame(L,columns=['date','sold','r']); mix.w['tom']=.01/mm('tom','2012-01-01','2022-12-31').std()
for a,z in (('2012-01-01','2022-12-31'),('2023-01-01','2026-11-13'),('2026-01-01','2026-11-13')):
    q=T['tom']; q=q[(q.date>=a)&(q.date<=z)].r; print(a[:4],'t',round(q.mean()/q.std()*len(q)**.5,2),'tom',show(['tom'],a,z)); print('   +dips',show(['tom','bounce','down3'],a,z)); print('   +dips+noise1.0',show(['tom','bounce','down3','noise1.0'],a,z))
