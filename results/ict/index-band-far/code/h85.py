import pandas as pd; S='/tmp/claude-0/s/444826703270/scratchpad/'; pd.set_option('display.width',260); A=pd.read_pickle(S+'g85.pkl'); a=A[(A.roll==0)]
c='g sig f ent stop N th bail n win avg t loss up n2 win2 avg2 t2 loss2 up2 y22 y23 y24 y25 y26'.split()
q=a[(a.win>=83.5)&(a.loss<=2.1)&(a.n>=66)&(a.t>2.5)]; print(len(q)); print(q.sort_values('n',ascending=False)[c].head(45).round(2).to_string(index=False))
q=a[(a.win>=83)&(a.loss<=2.2)&(a.win2>=83)&(a.loss2<=2.2)&(a.n>=55)&(a.up2>=4)]; print('\nholds later too',len(q)); print(q.sort_values('n',ascending=False)[c].head(30).round(2).to_string(index=False))
