import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from fresh import *
G=pd.concat([pd.read_pickle(S+f'fresh_gap_{p}.pkl') for p in IX],ignore_index=True); X=pd.concat([pd.read_pickle(S+f'fresh_cross_{p}.pkl') for p in FX],ignore_index=True); pd.set_option('display.width',240); rows=[]
print('gap, full fill, stop 1.5, old:',{p:st(d.R) for p,d in G[(G.date<'2022')&(G.part==1)&(G.sm==1.5)].groupby('p')})
T_=pd.Series(True,G.index)
for grp,ps in (('US',['NSXUSD','SPXUSD']),('US100',['NSXUSD']),('US500',['SPXUSD']),('world',[p for p in IX if p not in('NSXUSD','SPXUSD')]),('all',list(IX))):
    for gl,gh in ((.05,.2),(.1,.3),(.2,.5),(.1,.5),(.3,1.5),(.05,1.5)):
        for ins,ki in (('any',T_),('in',G.inside),('out',~G.inside)):
            for f,kf in (('any',T_),('trend',G.trend),('against',~G.trend),('yday',G.yday),('yagainst',~G.yday)):
                K=G[G.p.isin(ps)&G.g.between(gl,gh)&ki&kf]
                for side in (0,1,-1):
                    for (pt,sm),d in (K[K.side==side] if side else K).groupby(['part','sm']):
                        a,b=d[d.date<'2022'],d[d.date>='2022']
                        if len(a)>=240: rows.append(((grp,gl,gh,ins,f,side,pt,sm),st(a.R),st(b.R)))
def rep(rows,n):
    A=pd.DataFrame([{**{f'k{i}':v for i,v in enumerate(k)},**a,**{x+'2':y for x,y in b.items()}} for k,a,b in rows if a and b]); print('\n##',n,'versions',len(A),'positive old %',round(100*(A.avg>0).mean()),'new %',round(100*(A.avg2>0).mean()))
    g=A[(A.t>2)&(A.lossw<=2.1)&(A.win>=60)]; print('pass old (t>2, win>=60, loss<=2.1 wins):',len(g)); 
    if len(g): print('later win',g.win2.mean().round(1),'avg',g.avg2.mean().round(3),'profitable %',round(100*(g.avg2>0).mean()))
    print(A[A.win>=55].sort_values('t',ascending=False).head(12).to_string(index=False))
rep(rows,'gap fill'); rows=[]
for grp,ps in (('all crosses',list(FX)),('close pairs',['EURGBP','AUDNZD','EURCHF','AUDCAD','NZDCAD']),*((p,[p]) for p in FX)):
    for k,d in X[X.p.isin(ps)].groupby(['lb','z','turn','sm','tm','T']):
        a,b=d[d.sold<'2022'],d[d.sold>='2022']
        if len(a)>=100: rows.append(((grp,*k),st(a.R),st(b.R)))
rep(rows,'crosses')
