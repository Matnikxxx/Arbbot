# neighbours of the perfect-record rules: change one part at a time
import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from hund import *
CA=[('GBPUSD sell','vote2','t50','lim.75','(1.5, 0.25, 10)'),('EURJPY','4down','t50','now','(2, 0.35, 10)'),('USDCHF','drop1','calm','lim.75','(2, 0.35, 10)'),('AUDUSD buy','band2','any','lim.75','(2, 0.35, 10)'),('US100+US500 buy','rsi<5','calm','lim.75','(3, 0.5, 10)'),('US100+US500 buy','3down','t50','lim1.5','(2, 0.35, 10)'),('AUDCAD sell','rsi<5','calm','lim.5','(1.5, 0.35, 10)'),('D JPY+AUD+EUR','2down','t50','lim1.5','(1.5, 0.35, 10)')]
def nb(c):
    g,*b=c; D=dict(x for p in {p for p,_ in GA[g]} for x in pd.read_pickle(S+'n9_'+p+'.pkl')); K={}
    for k,v in D.items():
        if (k[0],k[1]) in GA[g]: K.setdefault((*k[2:5],str(EX9[k[5]])),[]).append(v)
    f=lambda L,s: (lambda t,r,n:(len(r[n]),(r[n]>0).mean()*100,r[n].mean()) if n.any() else (0,np.nan,np.nan))(*(lambda t,r:(t,r,(t>=C) if s else (t<C)))(np.concatenate([x[1] for x in L]),np.concatenate([x[2] for x in L]).astype(float)))
    L=K[tuple(b)]; r=np.concatenate([x[2] for x in L]).astype(float); o=[f"{c}\n   rule: old n {f(L,0)[0]} win {f(L,0)[1]:.0f} | new n {f(L,1)[0]} win {f(L,1)[1]:.0f} avg {f(L,1)[2]:+.3f}; a full stop costs {1.03/r[r>0].mean():.1f} wins; per year {len(r)/15.9:.1f}"]
    for i,l in enumerate(('signal','filter','entry','exit')):
        N=[(f(v,0),f(v,1)) for k,v in K.items() if k[i]!=b[i] and all(k[j]==b[j] for j in range(4) if j!=i)]; N=[x for x in N if x[0][0]>=10 and x[1][0]>=5]
        if N: a=np.array([[*x[0],*x[1]] for x in N]); o.append(f'   other {l:7s} {len(N):3d} versions: old win {a[:,1].mean():.0f} avg {a[:,2].mean():+.3f} | new win {a[:,4].mean():.0f} avg {a[:,5].mean():+.3f}, never lost at all {((a[:,1]==100)&(a[:,4]==100)).sum()}')
    return '\n'.join(o)
if __name__=="__main__":
    with ProcessPoolExecutor(4) as ex: print('\n'.join(ex.map(nb,CA)))
    print('true win rate that still gives a perfect run half the time: 45 trades',round(100*.5**(1/45),1),'; lowest true rate not ruled out (95%): 45 of 45',round(100*.05**(1/45),1))
