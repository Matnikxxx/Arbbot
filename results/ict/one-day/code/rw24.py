import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from mom3 import *; import day24
def g(sd):
    q=world2(sd); f=f'rwh{sd}'; q.to_pickle(S+f+'.pkl'); two.IDX=day24.IDX=(f,); two.days=lambda p:ifvg.cash_days(q); b,O,H,Lo,mins,lv,last,nx0,end=day24.setup(f); A=np.nan_to_num(base(b)[2]); o=[]; c=b.c.to_numpy(float); Path(S+f+'.pkl').unlink()
    for ent in day24.DX6:
        for sm,tm in day24.EX6: r,e,fi=day24.simd(O,H,Lo,mins,lv,last,nx0,end,c,A,ent,sm,tm,0.,0.,1440); i=day24.flat(np.flatnonzero(np.isfinite(r)),r,e,fi); o.append((ent,sm,tm,len(i),r[i].sum(),(mins[e]-mins[fi])[i].max()))
    return o
if __name__=="__main__":
    with ProcessPoolExecutor(4) as ex: R=pd.concat([pd.DataFrame(x,columns='ent sm tm n s hold'.split()).assign(sd=k) for k,x in enumerate(ex.map(g,range(400,424)))])
    for k in ('ent','tm','sm'): z=R.groupby([k,'sd'])[['n','s']].sum(); u=z.s/z.n; print(pd.DataFrame({'avg':u.groupby(k).mean().round(4),'t':(u.groupby(k).mean()/u.groupby(k).std()*24**.5).round(2)}).T.to_string())
    print('longest hold',R.hold.max())
