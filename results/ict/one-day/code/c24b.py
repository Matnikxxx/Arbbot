import re; s=open('/tmp/claude-0/s/444826703270/scratchpad/c24.py').read().split("for nm,ps,side,sig,f in")[0]; exec(s)
BASE={p:setup(p) for p in I6+['XAGUSD']}
def delay(k):
    for p,u in BASE.items(): n0=np.minimum(np.searchsorted(u[4],u[4][np.minimum(u[7],len(u[4])-1)]+k),len(u[4])-1); U[p]=(*u[:7],n0,u[8])
for nm,ps,side,sig,f in (('INDEX',I6,1,'dip band2','against200'),('SILVER',['XAGUSD'],-1,'up drop.75','any')):
    for k in (0,2,5,15,30,60,120,240,480): delay(k); x=tr(ps,side,sig,f); sh(f'{nm} wait {k} min',x)
    delay(0); x=tr(ps,side,sig,f); ny=pd.to_datetime(x.b*60,unit='s'); print('entry clock',ny.dt.strftime('%H:%M').value_counts().head(6).to_dict(),'done in 5 min',round(((x.s-x.b)<=5).mean(),2),'in 15',round(((x.s-x.b)<=15).mean(),2))
