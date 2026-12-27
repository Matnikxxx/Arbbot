# A made-up strategy that truly wins `w` of its trades (loss = `l` wins) at random times: how often does it keep to 2 losing months a year?
import numpy as np; g=np.random.default_rng(0)
for n in (26,52,130):
    for w,l in ((.75,1),(.75,1.5),(.75,2)):
        k=g.poisson(n/12,(40000,5,12)); a=g.binomial(k,w); lose=((a-l*(k-a))<0).sum(2); print(f'{n} trades/yr, {w:.0%} wins, loss {l} wins: losing months/yr {lose.mean():.1f}, a year with at most 2: {(lose<=2).mean():.0%}, all five years: {(lose<=2).all(1).mean():.0%}')
