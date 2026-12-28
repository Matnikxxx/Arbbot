import sys; from pathlib import Path; sys.path.insert(0,'/home/user/Arbbot'); from arbbot.ict import histdata as H
for p,y0 in (('NZDUSD',2005),('USDCAD',2005)):
    for y in range(2010,y0-1,-1):
        try: H.download(p,[y],Path('data/ict/histdata'),pause=2.0)
        except RuntimeError as e: print(p,y,str(e)[:80]); break
