# the same code on random prices with no costs: must be zero
import sys; sys.path.insert(0,'/tmp/claude-0/s/444826703270/scratchpad'); exec(open('/tmp/claude-0/s/444826703270/scratchpad/frw.py').read().split("IX['NSXUSD']=")[0]); import two
from arbbot.ict import ifvg
def go(sd):
    q=world(sd,15000.,.012,1100); f=S+f'rwtmp{sd}'; q.to_pickle(f+'.pkl'); two.IDX=(f'rwtmp{sd}',); 
    two.days=lambda p:ifvg.cash_days(q); two.MK={f'rwtmp{sd}':(0.,0.)}; R=two.one(f'rwtmp{sd}'); Path(f+'.pkl').unlink(); return [(sd,x[1],x[2],x[4],x[5],len(x[8]),float(x[8].sum()),float((x[8]>0).mean())) for x in R if x[3]=='any']
if __name__=="__main__":
    with ProcessPoolExecutor(4) as ex: A=pd.DataFrame([y for r in ex.map(go,range(200,224)) for y in r],columns='sd side sig en ex n s w'.split())
    for l,g in (('candidate',A[(A.sig=='vote3')&(A.en=='lim.5')&(A.ex==15)&(A.side==1)]),*((f'all signs {e}',A[A.en==e]) for e in two.EN),*((f'signal exit {e}',A[(A.ex==15)&(A.en==e)]) for e in two.EN)): u=g.groupby('sd')[['s','n']].sum(); print(l,'trades',u.n.sum(),'avg R',round(u.s.sum()/u.n.sum(),4),'t by world',round(u.s.mean()/u.s.std()*len(u)**.5,2),'win',round((g.w*g.n).sum()/g.n.sum(),3))
