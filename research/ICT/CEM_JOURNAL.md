> **VOID (2026-12-26): the results in this file came from a look-ahead bug.** The entry engine placed its limit order
> when the FVG formed, sometimes before the MSS bar that confirms the setup, so it filled trades using knowledge of a
> later breakout. On random noise it "made" about +0.9R a trade. Fixed in `arbbot/ict/silver_bullet.py`. Corrected
> results: `research/ICT/22_PROP_CHALLENGE_SEARCH/strategy.md`. Do not trade on the numbers below.

# CEM trade journal: holdout, 2025-12-01 to 2026-11-12

Complete Entry Model (`arbbot/ict/cem.py`, `configs/ict/cem.json`), frozen rules, read once. Workflow run 49663750013
(a re-run with the same frozen config printed this journal). HistData CFD bars; prices are derived from vendor data whose
licence is not verified; spreads are ASSUMED (NSXUSD 1.5, SPXUSD 0.5 points). Net R is after the assumed spread and one
spread of slippage on stops. Times are New York. The lesson column lists which course checks a losing trade failed.

| # | Date | Market | Window | Side | Fill | Entry | Stop | Target | Exit | Net R | Running R | Lesson |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2025-12-04 | NSX | am | long | 10:50 | 25536.92 | 25476.90 | 25688.19 | stop | -1.05 | -1.0 | loss (stop): wrong half of range, RR below 3, against AMD |
| 2 | 2025-12-11 | SPX | london | long | 03:42 | 6826.23 | 6822.64 | 6836.15 | target | +2.62 | +1.6 | win |
| 3 | 2025-12-11 | NSX | london | long | 03:45 | 25457.92 | 25448.32 | 25515.97 | target | +5.88 | +7.5 | win |
| 4 | 2025-12-16 | NSX | am | short | 10:04 | 25084.17 | 25141.26 | 24938.88 | target | +2.52 | +10.0 | win |
| 5 | 2025-12-22 | NSX | london | short | 03:09 | 25473.84 | 25479.03 | 25451.34 | target | +4.05 | +14.0 | win |
| 6 | 2025-12-22 | SPX | london | short | 03:09 | 6857.50 | 6858.95 | 6852.43 | target | +3.14 | +17.2 | win |
| 7 | 2025-12-26 | SPX | london | long | 03:16 | 6926.54 | 6924.74 | 6930.25 | target | +1.79 | +18.9 | win |
| 8 | 2025-12-31 | NSX | pm | short | 14:09 | 25416.74 | 25425.89 | 25367.25 | target | +5.25 | +24.2 | win |
| 9 | 2026-01-12 | SPX | london | short | 03:11 | 6929.95 | 6931.85 | 6925.35 | target | +2.16 | +26.4 | win |
| 10 | 2026-01-14 | NSX | am | long | 10:30 | 25441.70 | 25369.82 | 25626.06 | stop | -1.04 | +25.3 | loss (stop): RR below 3, against AMD |
| 11 | 2026-01-29 | NSX | pm | short | 14:21 | 25762.22 | 25777.00 | 25638.67 | stop | -1.20 | +24.1 | loss (stop): against daily bias, wrong half of range, against AMD |
| 12 | 2026-01-30 | NSX | pm | short | 14:18 | 25622.40 | 25664.26 | 25454.70 | time | +1.62 | +25.7 | win |
| 13 | 2026-02-02 | SPX | pm | short | 14:33 | 6986.90 | 6990.85 | 6978.75 | target | +1.93 | +27.7 | win |
| 14 | 2026-02-03 | SPX | london | short | 03:19 | 7000.74 | 7002.25 | 6993.74 | target | +4.28 | +31.9 | win |
| 15 | 2026-02-10 | SPX | am | short | 10:18 | 6979.65 | 6984.95 | 6955.13 | stop | -1.19 | +30.7 | loss (stop): against daily bias |
| 16 | 2026-02-19 | SPX | london | long | 03:12 | 6889.54 | 6887.15 | 6895.24 | target | +2.18 | +32.9 | win |
| 17 | 2026-02-23 | SPX | london | short | 03:11 | 6872.24 | 6875.04 | 6865.25 | stop | -1.36 | +31.6 | loss (stop): against daily bias, wrong half of range, RR below 3 |
| 18 | 2026-03-17 | SPX | pm | long | 14:42 | 6718.24 | 6715.55 | 6732.54 | stop | -1.37 | +30.2 | loss (stop): against daily bias, wrong half of range |
| 19 | 2026-03-17 | NSX | pm | long | 14:43 | 24763.88 | 24750.74 | 24826.47 | time | +2.28 | +32.5 | win |
| 20 | 2026-03-18 | NSX | london | long | 03:16 | 24938.12 | 24928.51 | 24958.53 | stop | -1.31 | +31.2 | loss (stop): wrong half of range, no OB+FVG overlap, RR below 3 |
| 21 | 2026-03-18 | SPX | london | long | 03:30 | 6749.65 | 6748.15 | 6756.35 | stop | -1.67 | +29.5 | loss (stop): wrong half of range |
| 22 | 2026-03-19 | NSX | am | short | 10:10 | 24320.75 | 24358.24 | 24188.94 | target | +3.48 | +33.0 | win |
| 23 | 2026-03-19 | SPX | am | short | 10:10 | 6597.45 | 6605.53 | 6568.34 | target | +3.54 | +36.5 | win |
| 24 | 2026-03-23 | SPX | am | short | 10:22 | 6639.05 | 6652.35 | 6611.33 | target | +2.05 | +38.6 | win |
| 25 | 2026-04-06 | SPX | london | long | 03:23 | 6580.44 | 6576.15 | 6594.15 | target | +3.08 | +41.6 | win |
| 26 | 2026-04-28 | NSX | london | long | 03:07 | 27205.42 | 27186.56 | 27243.34 | stop | -1.16 | +40.5 | loss (stop): RR below 3 |
| 27 | 2026-05-01 | NSX | london | long | 03:54 | 27463.64 | 27453.76 | 27500.53 | stop | -1.30 | +39.2 | loss (stop): wrong half of range |
| 28 | 2026-05-04 | SPX | london | long | 03:04 | 7235.24 | 7231.74 | 7243.80 | target | +2.30 | +41.5 | win |
| 29 | 2026-05-06 | SPX | am | short | 10:04 | 7319.35 | 7323.05 | 7301.04 | stop | -1.27 | +40.2 | loss (stop): against daily bias, against AMD |
| 30 | 2026-05-07 | NSX | pm | short | 14:11 | 28561.89 | 28596.56 | 28433.51 | time | -0.12 | +40.1 | loss (time): against daily bias, no OB+FVG overlap |
| 31 | 2026-05-18 | NSX | london | short | 03:26 | 29013.94 | 29046.88 | 28894.73 | stop | -1.09 | +39.0 | loss (stop): wrong half of range, no OB+FVG overlap |
| 32 | 2026-05-18 | SPX | london | short | 03:26 | 7374.35 | 7379.84 | 7354.85 | stop | -1.18 | +37.8 | loss (stop): wrong half of range |
| 33 | 2026-05-21 | SPX | am | short | 10:14 | 7415.70 | 7423.84 | 7391.23 | target | +2.95 | +40.8 | win |
| 34 | 2026-05-29 | SPX | pm | long | 14:45 | 7572.65 | 7568.64 | 7587.14 | target | +3.49 | +44.3 | win |
| 35 | 2026-05-29 | NSX | pm | long | 14:58 | 30252.48 | 30229.02 | 30347.79 | target | +4.00 | +48.3 | win |
| 36 | 2026-06-08 | SPX | am | long | 10:03 | 7428.94 | 7418.93 | 7461.15 | target | +3.17 | +51.4 | win |
| 37 | 2026-06-10 | NSX | london | long | 03:33 | 28909.72 | 28890.52 | 28974.50 | stop | -1.16 | +50.3 | loss (stop): against daily bias |
| 38 | 2026-06-12 | SPX | am | short | 10:25 | 7410.00 | 7423.14 | 7361.64 | stop | -1.08 | +49.2 | loss (stop): against daily bias, against AMD |
| 39 | 2026-06-17 | SPX | am | long | 10:05 | 7512.04 | 7506.55 | 7527.95 | target | +2.80 | +52.0 | win |
| 40 | 2026-07-14 | SPX | pm | short | 14:19 | 7551.82 | 7554.03 | 7541.11 | time | +2.76 | +54.8 | win |
| 41 | 2026-07-27 | NSX | pm | short | 14:19 | 27925.41 | 27958.80 | 27834.31 | stop | -1.09 | +53.7 | loss (stop): wrong half of range, RR below 3 |
| 42 | 2026-07-28 | NSX | am | long | 10:38 | 27579.28 | 27461.15 | 27876.54 | target | +2.50 | +56.2 | win |
| 43 | 2026-08-03 | NSX | london | long | 03:17 | 28476.40 | 28451.69 | 28538.86 | stop | -1.12 | +55.0 | loss (stop): wrong half of range, RR below 3 |
| 44 | 2026-08-03 | SPX | london | long | 03:17 | 7528.99 | 7524.99 | 7537.75 | stop | -1.25 | +53.8 | loss (stop): wrong half of range, RR below 3 |
| 45 | 2026-08-10 | NSX | am | short | 10:35 | 29759.94 | 29787.84 | 29606.84 | time | +4.61 | +58.4 | win |
| 46 | 2026-08-10 | NSX | pm | long | 14:36 | 29645.34 | 29632.45 | 29698.88 | stop | -1.23 | +57.2 | loss (stop): wrong half of range, no OB+FVG overlap, against AMD |
| 47 | 2026-08-25 | NSX | london | short | 03:09 | 29196.29 | 29214.76 | 29154.72 | target | +2.17 | +59.3 | win |
| 48 | 2026-08-25 | NSX | pm | long | 14:08 | 29138.54 | 29131.82 | 29207.71 | stop | -1.45 | +57.9 | loss (stop): against daily bias, wrong half of range, no OB+FVG overlap, against AMD |
| 49 | 2026-08-27 | NSX | am | short | 10:33 | 29521.88 | 29556.93 | 29360.97 | stop | -1.09 | +56.8 | loss (stop): against daily bias, against AMD |
| 50 | 2026-08-28 | NSX | london | long | 03:53 | 29545.32 | 29536.17 | 29587.71 | stop | -1.33 | +55.5 | loss (stop): wrong half of range |
| 51 | 2026-08-28 | SPX | pm | short | 14:15 | 7712.40 | 7715.39 | 7700.68 | target | +3.75 | +59.2 | win |
| 52 | 2026-08-31 | NSX | pm | short | 14:13 | 29396.80 | 29405.56 | 29336.80 | stop | -1.34 | +57.9 | loss (stop): against daily bias, wrong half of range, no OB+FVG overlap, against AMD |
| 53 | 2026-09-01 | NSX | london | long | 03:10 | 29471.50 | 29463.11 | 29517.79 | stop | -1.36 | +56.5 | loss (stop): against daily bias, wrong half of range |
| 54 | 2026-09-09 | NSX | london | long | 03:14 | 29551.78 | 29535.99 | 29607.95 | stop | -1.19 | +55.3 | loss (stop): against daily bias |
| 55 | 2026-09-09 | SPX | london | long | 03:14 | 7680.21 | 7678.48 | 7686.28 | stop | -1.58 | +53.8 | loss (stop): against daily bias |
| 56 | 2026-09-10 | NSX | pm | long | 14:48 | 29130.22 | 29121.72 | 29238.71 | stop | -1.35 | +52.4 | loss (stop): against daily bias, against AMD |
| 57 | 2026-09-25 | NSX | pm | short | 14:20 | 30639.89 | 30650.01 | 30593.03 | target | +4.48 | +56.9 | win |
| 58 | 2026-09-25 | SPX | pm | short | 14:23 | 7742.46 | 7744.91 | 7733.15 | target | +3.60 | +60.5 | win |
| 59 | 2026-10-21 | NSX | london | long | 03:02 | 29634.14 | 29622.26 | 29683.03 | target | +3.99 | +64.5 | win |
| 60 | 2026-10-21 | SPX | london | long | 03:02 | 7725.76 | 7723.51 | 7734.03 | target | +3.45 | +67.9 | win |
| 61 | 2026-10-21 | NSX | pm | long | 14:06 | 29864.54 | 29856.51 | 29928.81 | stop | -1.37 | +66.6 | loss (stop): against daily bias, wrong half of range |
| 62 | 2026-10-23 | SPX | am | short | 10:08 | 7630.26 | 7636.52 | 7613.98 | target | +2.52 | +69.1 | win |
| 63 | 2026-10-26 | NSX | am | short | 10:10 | 29366.39 | 29406.44 | 29011.13 | time | +1.82 | +70.9 | win |
| 64 | 2026-11-10 | NSX | am | short | 10:13 | 27920.36 | 27992.31 | 27534.28 | target | +5.35 | +76.2 | win |
| 65 | 2026-11-12 | SPX | london | short | 03:16 | 7585.88 | 7589.00 | 7579.12 | stop | -1.32 | +74.9 | loss (stop): against daily bias, wrong half of range, RR below 3 |
