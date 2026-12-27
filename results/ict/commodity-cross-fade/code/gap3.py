import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from three import *; from tsc import S_
V=pd.read_pickle(S+'nz_lim1.pkl'); V['buy']=V.buy.astype('datetime64[s]'); x=EX3.index((1.5,9,-110))
E=pd.concat([pd.DataFrame({'p':t[0],'side':t[1],'buy':(t[6]*60).astype('datetime64[s]'),'sold0':(t[7]*60).astype('datetime64[s]'),'R0':t[8]}) for t in pd.read_pickle(S+'three0.pkl') if t[0] in ('AUDCAD','NZDCAD') and t[2:6]==('vote2','against200','lim1',x)]); j=V.merge(E,on=['p','side','buy']); d=j[(j.R-j.R0).abs()>1e-4]
print('differ',len(d),'by over .02R',((j.R-j.R0).abs()>.02).sum(),'sum R engine',j.R0.sum().round(2),'replay',j.R.sum().round(2)); print(d.assign(g=(d.R-d.R0)).sort_values('g',key=abs,ascending=False).head(12)[['p','side','buy','sold0','sell','R0','R']].to_string()); print('result sign differs',((j.R>0)!=(j.R0>0)).sum())
for l,k in (('old',j.sell<'2022'),('new',j.sell>='2022')): print(l,'engine',[round(float(z),2) for z in S_(j.R0[k].to_numpy(float),j.sold0[k].to_numpy().astype('datetime64[m]').astype(int))])
n=j[j.sold0>='2022']; print(n.groupby(n.sold0.dt.year).R0.agg(['count','sum',lambda r:(r>0).mean()]).round(2).T.to_string())
