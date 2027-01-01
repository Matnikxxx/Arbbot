import sys; sys.path.insert(0,'..'); import json,pandas as pd; from ftp2 import *
B=run2(1.)
for n,p in (('us100','NSXUSD'),('us500','SPXUSD'),('us500y22','SPXUSD')):
    t=pd.DataFrame(json.load(open(n+'_tpout.json'))['closedtrades']); ny=lambda v:int(pd.Timestamp(v,unit='ms',tz='UTC').tz_convert('America/New_York').tz_localize(None).value//(60*10**9)); R=json.load(open(n+'.json')); lo=R[0][0]/6e4+45*1440; hi=R[-1][0]/6e4
    c=B[(B.p==p)&(B.b>lo)&(B.s<hi)]; f=lambda x:x//5*5; X={(f(a),f(b)) for a,b in zip(c.b,c.s)}; Z={(ny(a),ny(b)) for a,b in zip(t.entry_time,t.exit_time) if a/6e4>lo}
    dt=lambda s:sorted([tuple(str(pd.Timestamp(v*60,unit='s')) for v in k) for k in s]); print(n,'pine',len(Z),'python',len(X),'same entry and exit',len(X&Z),'same exit',len({x[1] for x in X}&{z[1] for z in Z}),t.exit_comment.value_counts().to_dict()); print('  only pine',dt(Z-X)); print('  only python',dt(X-Z))

for tm in (.75,1.,2.): x=run2(tm); x=x[x.s>=C]; print(tm,'worst R',round(x.R.min(),2),'held over 5 days',round(((x.s-x.b)>7*1440).mean(),2),'trades/yr',round(len(x)/4.87)); acct(str(tm),x)
