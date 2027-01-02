# the daily-order engine on random walks at zero cost
import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); from mom3 import *; import day4b
def g4(sd):
    q=world2(sd); f=f'rwe{sd}'; q.to_pickle(S+f+'.pkl'); two.IDX=(f,); day4b.IDX=(f,); two.days=lambda p:ifvg.cash_days(q); day4b.MK={f:(0.,0.)}; _,T=day4b.jobe(f); Path(S+f+'.pkl').unlink(); return {(k[4],k[5]):(v[0].sum(),v[1].sum()) for k,v in T.items() if k[0]==0 and k[1]==1 and k[2]=='every day' and k[3]=='any'}
if __name__=="__main__":
    with ProcessPoolExecutor(4) as ex: R=list(ex.map(g4,range(970,986)))
    for d in day4b.DX: a=np.array([[sum(r[(d,x)][j] for x in range(24)) for j in (0,1)] for r in R]); print(d,int(a[:,1].sum()/24),'avg',round(a[:,0].sum()/a[:,1].sum(),4),'t',round(a[:,0].mean()/a[:,0].std()*4,2))
