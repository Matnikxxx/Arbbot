> **VOID (2026-12-26): the results in this file came from a look-ahead bug.** The entry engine placed its limit order
> when the FVG formed, sometimes before the MSS bar that confirms the setup, so it filled trades using knowledge of a
> later breakout. On random noise it "made" about +0.9R a trade. Fixed in `arbbot/ict/silver_bullet.py`. Corrected
> results: `research/ICT/22_PROP_CHALLENGE_SEARCH/strategy.md`. Do not trade on the numbers below.

# Day-trading strategy journal: holdout, 2025-12-01 to 2026-11-12

Strategy `s60_all_rr1.5` (`arbbot/ict/daytrade.py`, frozen in `configs/ict/daytrade.json`), workflow run 49671028608, read once.
HistData CFD 1-minute bars (licence not verified); spreads ASSUMED (NSX 1.5, SPX 0.5 points); net R after spread and stop slippage.
Times New York. Lesson = which course checks a losing trade failed (informational; no filter was kept).

| # | Date | Mkt | Slot | Side | Fill | Entry | Stop | Target | Exit | Net R | Running R | Lesson |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2025-12-01 | SPX | 02:00 | short | 02:10 | 6801.45 | 6803.55 | 6796.03 | stop | -1.48 | -1.5 | loss (stop): against daily bias, wrong half of range, no OB+FVG overlap, RR below 3 |
| 2 | 2025-12-02 | NSX | 02:00 | short | 02:33 | 25330.15 | 25338.40 | 25286.06 | target | +5.16 | +3.7 | win |
| 3 | 2025-12-02 | SPX | 11:00 | short | 11:08 | 6845.54 | 6851.85 | 6821.85 | target | +3.68 | +7.4 | win |
| 4 | 2025-12-03 | SPX | 08:00 | short | 08:24 | 6846.75 | 6850.93 | 6835.45 | target | +2.59 | +9.9 | win |
| 5 | 2025-12-03 | NSX | 11:00 | short | 11:47 | 25562.87 | 25574.82 | 25445.32 | stop | -1.25 | +8.7 | loss (stop): against daily bias |
| 6 | 2025-12-04 | NSX | 02:00 | short | 02:10 | 25617.40 | 25625.67 | 25595.53 | target | +2.46 | +11.2 | win |
| 7 | 2025-12-04 | NSX | 10:00 | long | 10:50 | 25536.92 | 25476.90 | 25688.19 | stop | -1.05 | +10.1 | loss (stop): wrong half of range, RR below 3, against AMD |
| 8 | 2025-12-08 | NSX | 01:00 | short | 01:45 | 25767.53 | 25774.28 | 25754.37 | target | +1.73 | +11.8 | win |
| 9 | 2025-12-08 | SPX | 02:00 | long | 02:07 | 6879.04 | 6877.65 | 6883.55 | target | +2.89 | +14.7 | win |
| 10 | 2025-12-08 | NSX | 02:00 | long | 02:07 | 25750.59 | 25741.60 | 25774.28 | target | +2.47 | +17.2 | win |
| 11 | 2025-12-08 | SPX | 11:00 | long | 11:25 | 6847.30 | 6840.24 | 6868.74 | stop | -1.14 | +16.1 | loss (stop): no OB+FVG overlap, against AMD |
| 12 | 2025-12-08 | NSX | 12:00 | long | 12:32 | 25585.95 | 25565.87 | 25634.40 | target | +2.34 | +18.4 | win |
| 13 | 2025-12-11 | SPX | 03:00 | long | 03:42 | 6826.23 | 6822.64 | 6836.15 | target | +2.62 | +21.0 | win |
| 14 | 2025-12-11 | NSX | 03:00 | long | 03:45 | 25457.92 | 25448.32 | 25515.97 | target | +5.88 | +26.9 | win |
| 15 | 2025-12-12 | SPX | 13:00 | short | 13:38 | 6844.15 | 6853.44 | 6813.50 | target | +3.25 | +30.1 | win |
| 16 | 2025-12-12 | NSX | 13:00 | short | 13:45 | 25295.67 | 25353.00 | 25147.23 | target | +2.56 | +32.7 | win |
| 17 | 2025-12-15 | SPX | 02:00 | short | 02:06 | 6846.23 | 6847.80 | 6841.44 | target | +2.74 | +35.4 | win |
| 18 | 2025-12-15 | NSX | 07:00 | long | 07:27 | 25315.38 | 25310.33 | 25343.46 | target | +5.26 | +40.7 | win |
| 19 | 2025-12-15 | SPX | 09:00 | short | 09:26 | 6864.25 | 6866.75 | 6856.24 | stop | -1.40 | +39.3 | loss (stop): all checks passed; the setup simply failed |
| 20 | 2025-12-16 | SPX | 09:00 | long | 09:26 | 6804.15 | 6800.93 | 6830.35 | stop | -1.31 | +38.0 | loss (stop): against daily bias |
| 21 | 2025-12-16 | NSX | 10:00 | short | 10:04 | 25084.17 | 25141.26 | 24938.88 | target | +2.52 | +40.5 | win |
| 22 | 2025-12-16 | NSX | 12:00 | short | 12:11 | 25038.53 | 25085.42 | 24946.82 | stop | -1.06 | +39.5 | loss (stop): wrong half of range, no OB+FVG overlap, RR below 3, against AMD |
| 23 | 2025-12-18 | SPX | 11:00 | short | 11:36 | 6813.05 | 6815.60 | 6770.14 | stop | -1.39 | +38.1 | loss (stop): all checks passed; the setup simply failed |
| 24 | 2025-12-19 | SPX | 11:00 | short | 11:54 | 6830.74 | 6834.54 | 6813.54 | stop | -1.26 | +36.8 | loss (stop): against daily bias |
| 25 | 2025-12-22 | SPX | 03:00 | short | 03:09 | 6857.50 | 6858.95 | 6852.43 | target | +3.14 | +39.9 | win |
| 26 | 2025-12-22 | NSX | 03:00 | short | 03:09 | 25473.84 | 25479.03 | 25451.34 | target | +4.05 | +44.0 | win |
| 27 | 2025-12-23 | NSX | 15:00 | short | 15:27 | 25566.20 | 25571.42 | 25539.04 | stop | -1.58 | +42.4 | loss (stop): against daily bias, against AMD |
| 28 | 2025-12-24 | NSX | 01:00 | short | 01:31 | 25570.49 | 25574.22 | 25551.97 | stop | -1.80 | +40.6 | loss (stop): against daily bias, no OB+FVG overlap |
| 29 | 2025-12-24 | SPX | 06:00 | short | 06:16 | 6905.35 | 6905.70 | 6902.64 | stop | -3.85 | +36.8 | loss (stop): against daily bias, against AMD |
| 30 | 2025-12-26 | SPX | 03:00 | long | 03:16 | 6926.54 | 6924.74 | 6930.25 | target | +1.79 | +38.5 | win |
| 31 | 2025-12-29 | NSX | 07:00 | short | 07:35 | 25550.78 | 25561.03 | 25520.63 | target | +2.80 | +41.3 | win |
| 32 | 2025-12-30 | SPX | 11:00 | short | 11:35 | 6908.45 | 6913.45 | 6892.64 | time | +2.06 | +43.4 | win |
| 33 | 2025-12-31 | SPX | 02:00 | long | 02:18 | 6881.45 | 6880.13 | 6884.95 | target | +2.28 | +45.7 | win |
| 34 | 2025-12-31 | NSX | 14:00 | short | 14:09 | 25416.74 | 25425.89 | 25367.25 | target | +5.25 | +50.9 | win |
| 35 | 2026-01-07 | NSX | 02:00 | long | 02:03 | 25590.12 | 25582.40 | 25617.15 | stop | -1.39 | +49.5 | loss (stop): wrong half of range |
| 36 | 2026-01-09 | NSX | 08:00 | short | 08:06 | 25569.70 | 25580.09 | 25541.88 | stop | -1.29 | +48.3 | loss (stop): RR below 3 |
| 37 | 2026-01-12 | SPX | 03:00 | short | 03:11 | 6929.95 | 6931.85 | 6925.35 | target | +2.16 | +50.4 | win |
| 38 | 2026-01-12 | SPX | 06:00 | short | 06:38 | 6923.65 | 6925.44 | 6916.63 | stop | -1.56 | +48.9 | loss (stop): against daily bias, wrong half of range, against AMD |
| 39 | 2026-01-12 | NSX | 08:00 | short | 08:12 | 25575.71 | 25593.56 | 25545.28 | stop | -1.17 | +47.7 | loss (stop): against daily bias, wrong half of range, RR below 3, against AMD |
| 40 | 2026-01-12 | SPX | 15:00 | short | 15:06 | 6984.25 | 6986.24 | 6974.74 | time | +3.36 | +51.0 | win |
| 41 | 2026-01-13 | SPX | 04:00 | short | 04:12 | 6972.05 | 6973.60 | 6967.24 | stop | -1.64 | +49.4 | loss (stop): against daily bias |
| 42 | 2026-01-13 | NSX | 06:00 | long | 06:44 | 25709.15 | 25705.56 | 25748.90 | target | +10.63 | +60.0 | win |
| 43 | 2026-01-13 | SPX | 08:00 | long | 08:15 | 6968.74 | 6967.04 | 6973.05 | stop | -1.59 | +58.4 | loss (stop): against daily bias, wrong half of range, RR below 3, against AMD, after a loss today |
| 44 | 2026-01-14 | SPX | 03:00 | long | 03:45 | 6948.84 | 6947.25 | 6951.35 | target | +1.26 | +59.7 | win |
| 45 | 2026-01-14 | NSX | 04:00 | short | 04:30 | 25703.54 | 25714.89 | 25676.88 | target | +2.22 | +61.9 | win |
| 46 | 2026-01-14 | NSX | 10:00 | long | 10:30 | 25441.70 | 25369.82 | 25626.06 | stop | -1.04 | +60.9 | loss (stop): RR below 3, against AMD |
| 47 | 2026-01-16 | NSX | 02:00 | short | 02:43 | 25668.78 | 25675.09 | 25650.07 | stop | -1.48 | +59.4 | loss (stop): against daily bias, RR below 3 |
| 48 | 2026-01-16 | NSX | 03:00 | short | 03:16 | 25677.84 | 25690.78 | 25653.38 | target | +1.77 | +61.2 | win |
| 49 | 2026-01-16 | NSX | 08:00 | long | 08:34 | 25665.76 | 25648.44 | 25698.20 | target | +1.79 | +63.0 | win |
| 50 | 2026-01-20 | SPX | 09:00 | short | 09:42 | 6845.85 | 6851.45 | 6826.94 | stop | -1.18 | +61.8 | loss (stop): wrong half of range, against AMD |
| 51 | 2026-01-20 | NSX | 11:00 | short | 11:28 | 25238.53 | 25283.61 | 25111.01 | stop | -1.07 | +60.7 | loss (stop): RR below 3, against AMD |
| 52 | 2026-01-21 | NSX | 01:00 | short | 01:31 | 25080.81 | 25087.12 | 25043.00 | stop | -1.48 | +59.2 | loss (stop): wrong half of range |
| 53 | 2026-01-21 | NSX | 05:00 | long | 05:10 | 25006.32 | 24983.05 | 25081.88 | stop | -1.13 | +58.1 | loss (stop): against daily bias, after a loss today |
| 54 | 2026-01-21 | NSX | 11:00 | short | 11:16 | 25322.70 | 25348.47 | 25154.85 | target | +6.46 | +64.6 | win |
| 55 | 2026-01-22 | NSX | 02:00 | short | 02:31 | 25398.36 | 25408.17 | 25341.12 | stop | -1.31 | +63.3 | loss (stop): against daily bias |
| 56 | 2026-01-23 | SPX | 01:00 | short | 01:24 | 6930.53 | 6931.35 | 6924.85 | target | +6.38 | +69.6 | win |
| 57 | 2026-01-23 | NSX | 08:00 | short | 08:13 | 25492.46 | 25499.35 | 25448.29 | target | +6.19 | +75.8 | win |
| 58 | 2026-01-26 | NSX | 12:00 | short | 12:17 | 25783.00 | 25796.74 | 25718.89 | target | +4.55 | +80.4 | win |
| 59 | 2026-01-27 | NSX | 15:00 | short | 15:49 | 25968.76 | 25982.42 | 25942.94 | target | +1.78 | +82.2 | win |
| 60 | 2026-01-28 | NSX | 15:00 | short | 15:17 | 26067.85 | 26081.65 | 25984.99 | time | +3.46 | +85.6 | win |
| 61 | 2026-01-29 | SPX | 06:00 | long | 06:12 | 6985.73 | 6981.24 | 6994.53 | target | +1.85 | +87.5 | win |
| 62 | 2026-01-29 | NSX | 14:00 | short | 14:21 | 25762.22 | 25777.00 | 25638.67 | stop | -1.20 | +86.3 | loss (stop): against daily bias, wrong half of range, against AMD |
| 63 | 2026-01-30 | NSX | 14:00 | short | 14:18 | 25622.40 | 25664.26 | 25454.70 | time | +1.62 | +87.9 | win |
| 64 | 2026-02-02 | SPX | 14:00 | short | 14:33 | 6986.90 | 6990.85 | 6978.75 | target | +1.93 | +89.8 | win |
| 65 | 2026-02-03 | SPX | 03:00 | short | 03:19 | 7000.74 | 7002.25 | 6993.74 | target | +4.28 | +94.1 | win |
| 66 | 2026-02-05 | SPX | 01:00 | short | 01:33 | 6884.80 | 6886.55 | 6870.85 | stop | -1.57 | +92.5 | loss (stop): wrong half of range |
| 67 | 2026-02-10 | NSX | 03:00 | short | 03:05 | 25252.94 | 25271.53 | 25221.00 | stop | -1.16 | +91.4 | loss (stop): against daily bias, RR below 3 |
| 68 | 2026-02-10 | NSX | 08:00 | long | 08:35 | 25250.47 | 25207.20 | 25336.28 | stop | -1.07 | +90.3 | loss (stop): wrong half of range, no OB+FVG overlap, RR below 3, against AMD, after a loss today |
| 69 | 2026-02-10 | SPX | 10:00 | short | 10:18 | 6979.65 | 6984.95 | 6955.13 | stop | -1.19 | +89.1 | loss (stop): against daily bias |
| 70 | 2026-02-11 | SPX | 15:00 | long | 15:38 | 6942.25 | 6940.04 | 6960.25 | time | +0.00 | +89.1 | flat |
| 71 | 2026-02-12 | SPX | 04:00 | short | 04:21 | 6964.20 | 6966.15 | 6956.14 | stop | -1.51 | +87.6 | loss (stop): against daily bias |
| 72 | 2026-02-12 | SPX | 12:00 | long | 12:04 | 6860.64 | 6852.75 | 6907.54 | stop | -1.13 | +86.5 | loss (stop): against daily bias, against AMD, after a loss today |
| 73 | 2026-02-12 | NSX | 13:00 | long | 13:08 | 24769.88 | 24725.25 | 24862.65 | target | +2.04 | +88.5 | win |
| 74 | 2026-02-12 | SPX | 13:00 | long | 13:25 | 6852.03 | 6843.70 | 6875.05 | stop | -1.12 | +87.4 | loss (stop): against daily bias, RR below 3, against AMD, after a loss today |
| 75 | 2026-02-16 | SPX | 05:00 | long | 05:39 | 6863.03 | 6860.65 | 6870.15 | stop | -1.42 | +86.0 | loss (stop): against daily bias, wrong half of range, RR below 3 |
| 76 | 2026-02-17 | SPX | 06:00 | long | 06:15 | 6809.94 | 6807.00 | 6828.20 | stop | -1.34 | +84.6 | loss (stop): against daily bias |
| 77 | 2026-02-17 | NSX | 07:00 | short | 07:28 | 24569.20 | 24597.67 | 24503.12 | target | +2.27 | +86.9 | win |
| 78 | 2026-02-18 | SPX | 15:00 | long | 15:20 | 6859.93 | 6856.44 | 6891.25 | time | +4.86 | +91.8 | win |
| 79 | 2026-02-19 | SPX | 03:00 | long | 03:12 | 6889.54 | 6887.15 | 6895.24 | target | +2.18 | +94.0 | win |
| 80 | 2026-02-20 | NSX | 15:00 | long | 15:21 | 24971.82 | 24955.86 | 25056.52 | stop | -1.19 | +92.8 | loss (stop): against daily bias, wrong half of range, against AMD |
| 81 | 2026-02-23 | SPX | 03:00 | short | 03:11 | 6872.24 | 6875.04 | 6865.25 | stop | -1.36 | +91.4 | loss (stop): against daily bias, wrong half of range, RR below 3 |
| 82 | 2026-02-24 | NSX | 15:00 | short | 15:54 | 24991.68 | 25017.24 | 24933.15 | time | +0.51 | +91.9 | win |
| 83 | 2026-02-25 | SPX | 05:00 | short | 05:47 | 6903.54 | 6904.94 | 6896.45 | stop | -1.71 | +90.2 | loss (stop): all checks passed; the setup simply failed |
| 84 | 2026-02-25 | SPX | 07:00 | short | 07:07 | 6910.15 | 6911.95 | 6898.64 | stop | -1.56 | +88.7 | loss (stop): against AMD, after a loss today |
| 85 | 2026-02-25 | NSX | 07:00 | short | 07:07 | 25070.10 | 25080.70 | 25017.50 | stop | -1.28 | +87.4 | loss (stop): against daily bias, against AMD |
| 86 | 2026-02-25 | SPX | 08:00 | short | 08:18 | 6915.35 | 6916.00 | 6907.83 | stop | -2.55 | +84.8 | loss (stop): against AMD, after a loss today |
| 87 | 2026-02-26 | SPX | 15:00 | short | 15:38 | 6910.50 | 6914.05 | 6887.13 | time | +0.15 | +85.0 | win |
| 88 | 2026-02-27 | NSX | 07:00 | long | 07:09 | 24898.75 | 24879.15 | 24970.00 | stop | -1.15 | +83.8 | loss (stop): against daily bias, against AMD |
| 89 | 2026-03-02 | SPX | 09:00 | long | 09:30 | 6799.24 | 6793.53 | 6822.74 | target | +4.03 | +87.9 | win |
| 90 | 2026-03-02 | SPX | 11:00 | short | 11:40 | 6867.85 | 6870.05 | 6834.15 | stop | -1.45 | +86.4 | loss (stop): wrong half of range, against AMD |
| 91 | 2026-03-05 | SPX | 07:00 | long | 07:11 | 6859.55 | 6855.34 | 6872.33 | target | +2.92 | +89.3 | win |
| 92 | 2026-03-09 | SPX | 09:00 | long | 09:16 | 6640.55 | 6635.64 | 6687.75 | target | +9.51 | +98.8 | win |
| 93 | 2026-03-10 | SPX | 11:00 | long | 11:12 | 6817.13 | 6808.20 | 6831.00 | target | +1.50 | +100.3 | win |
| 94 | 2026-03-11 | NSX | 09:00 | short | 09:09 | 25075.31 | 25107.70 | 24922.77 | target | +4.66 | +105.0 | win |
| 95 | 2026-03-11 | SPX | 12:00 | short | 12:25 | 6773.75 | 6776.30 | 6745.93 | stop | -1.39 | +103.6 | loss (stop): against daily bias, wrong half of range, against AMD |
| 96 | 2026-03-11 | NSX | 12:00 | short | 12:27 | 24991.83 | 25000.08 | 24874.10 | target | +14.09 | +117.7 | win |
| 97 | 2026-03-12 | NSX | 05:00 | short | 05:12 | 24883.52 | 24906.39 | 24793.13 | stop | -1.13 | +116.6 | loss (stop): wrong half of range, no OB+FVG overlap |
| 98 | 2026-03-12 | SPX | 09:00 | long | 09:37 | 6692.55 | 6687.04 | 6736.05 | stop | -1.18 | +115.4 | loss (stop): against daily bias, against AMD |
| 99 | 2026-03-16 | NSX | 01:00 | short | 01:15 | 24542.40 | 24550.13 | 24492.31 | stop | -1.39 | +114.0 | loss (stop): wrong half of range |
| 100 | 2026-03-17 | SPX | 14:00 | long | 14:42 | 6718.24 | 6715.55 | 6732.54 | stop | -1.37 | +112.6 | loss (stop): against daily bias, wrong half of range |
| 101 | 2026-03-17 | NSX | 14:00 | long | 14:43 | 24763.88 | 24750.74 | 24826.47 | time | +2.28 | +114.9 | win |
| 102 | 2026-03-18 | NSX | 03:00 | long | 03:16 | 24938.12 | 24928.51 | 24958.53 | stop | -1.31 | +113.6 | loss (stop): wrong half of range, no OB+FVG overlap, RR below 3 |
| 103 | 2026-03-18 | SPX | 03:00 | long | 03:30 | 6749.65 | 6748.15 | 6756.35 | stop | -1.67 | +111.9 | loss (stop): wrong half of range |
| 104 | 2026-03-18 | SPX | 05:00 | short | 05:39 | 6754.84 | 6757.35 | 6748.65 | target | +2.26 | +114.2 | win |
| 105 | 2026-03-19 | SPX | 07:00 | long | 07:14 | 6597.34 | 6590.23 | 6620.24 | stop | -1.14 | +113.0 | loss (stop): against daily bias, no OB+FVG overlap |
| 106 | 2026-03-19 | NSX | 08:00 | long | 08:23 | 24214.19 | 24184.48 | 24335.83 | stop | -1.10 | +111.9 | loss (stop): against daily bias |
| 107 | 2026-03-19 | NSX | 10:00 | short | 10:10 | 24320.75 | 24358.24 | 24188.94 | target | +3.48 | +115.4 | win |
| 108 | 2026-03-19 | SPX | 10:00 | short | 10:10 | 6597.45 | 6605.53 | 6568.34 | target | +3.54 | +118.9 | win |
| 109 | 2026-03-23 | SPX | 10:00 | short | 10:22 | 6639.05 | 6652.35 | 6611.33 | target | +2.05 | +121.0 | win |
| 110 | 2026-03-23 | SPX | 13:00 | short | 13:09 | 6601.70 | 6609.15 | 6568.55 | stop | -1.13 | +119.9 | loss (stop): no OB+FVG overlap, against AMD |
| 111 | 2026-03-24 | NSX | 05:00 | short | 05:26 | 24201.35 | 24219.59 | 24090.50 | target | +6.00 | +125.9 | win |
| 112 | 2026-03-27 | NSX | 01:00 | long | 01:08 | 23726.60 | 23717.22 | 23781.32 | stop | -1.32 | +124.5 | loss (stop): against daily bias |
| 113 | 2026-03-30 | NSX | 08:00 | short | 08:52 | 23317.28 | 23342.10 | 23225.91 | stop | -1.12 | +123.4 | loss (stop): wrong half of range, against AMD |
| 114 | 2026-03-30 | NSX | 09:00 | short | 09:16 | 23328.87 | 23342.28 | 23257.26 | stop | -1.22 | +122.2 | loss (stop): wrong half of range, against AMD, after a loss today |
| 115 | 2026-03-31 | SPX | 08:00 | short | 08:19 | 6411.35 | 6425.90 | 6387.65 | stop | -1.07 | +121.1 | loss (stop): RR below 3, against AMD |
| 116 | 2026-04-01 | NSX | 13:00 | short | 13:39 | 24139.96 | 24161.82 | 24102.72 | target | +1.63 | +122.8 | win |
| 117 | 2026-04-02 | NSX | 13:00 | short | 13:28 | 23994.28 | 24005.02 | 23882.66 | stop | -1.28 | +121.5 | loss (stop): against daily bias, against AMD |
| 118 | 2026-04-02 | SPX | 13:00 | short | 13:28 | 6571.65 | 6573.65 | 6546.14 | stop | -1.50 | +120.0 | loss (stop): against daily bias, against AMD |
| 119 | 2026-04-06 | SPX | 03:00 | long | 03:23 | 6580.44 | 6576.15 | 6594.15 | target | +3.08 | +123.1 | win |
| 120 | 2026-04-06 | NSX | 05:00 | short | 05:27 | 24207.84 | 24225.42 | 24136.70 | target | +3.96 | +127.0 | win |
| 121 | 2026-04-06 | NSX | 09:00 | long | 09:20 | 24116.77 | 24100.03 | 24164.91 | stop | -1.18 | +125.8 | loss (stop): against daily bias, wrong half of range, no OB+FVG overlap, RR below 3, against AMD |
| 122 | 2026-04-06 | SPX | 09:00 | long | 09:20 | 6585.74 | 6582.45 | 6597.25 | stop | -1.30 | +124.5 | loss (stop): against daily bias, wrong half of range, no OB+FVG overlap, against AMD |
| 123 | 2026-04-08 | NSX | 07:00 | long | 07:18 | 25017.97 | 25012.10 | 25061.70 | stop | -1.51 | +123.0 | loss (stop): against daily bias, wrong half of range, against AMD |
| 124 | 2026-04-08 | NSX | 15:00 | long | 15:04 | 24789.80 | 24768.72 | 24955.12 | time | +5.46 | +128.5 | win |
| 125 | 2026-04-09 | NSX | 04:00 | long | 04:27 | 24794.68 | 24781.55 | 24876.73 | target | +6.13 | +134.6 | win |
| 126 | 2026-04-09 | SPX | 06:00 | short | 06:14 | 6761.35 | 6763.84 | 6752.54 | stop | -1.40 | +133.2 | loss (stop): against daily bias, wrong half of range, against AMD |
| 127 | 2026-04-10 | SPX | 10:00 | long | 10:43 | 6830.23 | 6823.44 | 6842.74 | target | +1.77 | +135.0 | win |
| 128 | 2026-04-14 | NSX | 05:00 | short | 05:21 | 25503.12 | 25513.17 | 25449.67 | stop | -1.30 | +133.7 | loss (stop): against daily bias, no OB+FVG overlap |
| 129 | 2026-04-14 | NSX | 06:00 | long | 06:33 | 25474.59 | 25466.28 | 25513.17 | stop | -1.36 | +132.3 | loss (stop): against daily bias, wrong half of range, against AMD |
| 130 | 2026-04-15 | NSX | 11:00 | short | 11:11 | 25999.66 | 26016.76 | 25885.88 | stop | -1.18 | +131.1 | loss (stop): against daily bias, no OB+FVG overlap, against AMD |
| 131 | 2026-04-16 | SPX | 09:00 | short | 09:30 | 7035.05 | 7035.90 | 7028.35 | stop | -2.18 | +129.0 | loss (stop): against daily bias |
| 132 | 2026-04-16 | NSX | 13:00 | long | 13:56 | 26296.04 | 26271.12 | 26400.59 | stop | -1.12 | +127.8 | loss (stop): wrong half of range, against AMD |
| 133 | 2026-04-17 | SPX | 05:00 | short | 05:06 | 7054.70 | 7055.45 | 7048.65 | stop | -2.34 | +125.5 | loss (stop): against daily bias |
| 134 | 2026-04-20 | SPX | 06:00 | short | 06:17 | 7096.40 | 7099.25 | 7088.64 | target | +2.54 | +128.0 | win |
| 135 | 2026-04-21 | NSX | 07:00 | short | 07:28 | 26719.03 | 26728.70 | 26680.32 | stop | -1.31 | +126.7 | loss (stop): against daily bias |
| 136 | 2026-04-22 | SPX | 01:00 | long | 01:04 | 7095.23 | 7093.15 | 7102.24 | target | +3.12 | +129.9 | win |
| 137 | 2026-04-24 | NSX | 02:00 | short | 02:09 | 26943.46 | 26957.08 | 26889.27 | stop | -1.22 | +128.6 | loss (stop): against daily bias, no OB+FVG overlap |
| 138 | 2026-04-24 | SPX | 13:00 | long | 13:28 | 7154.32 | 7150.89 | 7163.38 | target | +2.50 | +131.1 | win |
| 139 | 2026-04-27 | SPX | 09:00 | long | 09:18 | 7155.46 | 7152.73 | 7166.23 | stop | -1.37 | +129.8 | loss (stop): wrong half of range, against AMD |
| 140 | 2026-04-28 | NSX | 03:00 | long | 03:07 | 27205.42 | 27186.56 | 27243.34 | stop | -1.16 | +128.6 | loss (stop): RR below 3 |
| 141 | 2026-04-29 | NSX | 06:00 | long | 06:08 | 27091.98 | 27078.66 | 27136.74 | target | +3.25 | +131.9 | win |
| 142 | 2026-04-30 | SPX | 05:00 | long | 05:24 | 7131.94 | 7128.84 | 7141.24 | target | +2.83 | +134.7 | win |
| 143 | 2026-05-01 | NSX | 01:00 | long | 01:17 | 27499.66 | 27491.53 | 27515.72 | stop | -1.37 | +133.3 | loss (stop): wrong half of range, RR below 3 |
| 144 | 2026-05-01 | NSX | 03:00 | long | 03:54 | 27463.64 | 27453.76 | 27500.53 | stop | -1.30 | +132.0 | loss (stop): wrong half of range, after a loss today |
| 145 | 2026-05-01 | SPX | 06:00 | short | 06:27 | 7225.45 | 7226.95 | 7218.94 | stop | -1.67 | +130.4 | loss (stop): against daily bias, against AMD |
| 146 | 2026-05-04 | SPX | 03:00 | long | 03:04 | 7235.24 | 7231.74 | 7243.80 | target | +2.30 | +132.7 | win |
| 147 | 2026-05-05 | SPX | 01:00 | long | 01:04 | 7212.43 | 7211.24 | 7216.50 | target | +2.98 | +135.6 | win |
| 148 | 2026-05-05 | NSX | 01:00 | long | 01:32 | 27711.47 | 27703.26 | 27742.69 | target | +3.62 | +139.3 | win |
| 149 | 2026-05-05 | SPX | 04:00 | short | 04:32 | 7227.30 | 7229.95 | 7218.44 | stop | -1.38 | +137.9 | loss (stop): all checks passed; the setup simply failed |
| 150 | 2026-05-05 | NSX | 06:00 | short | 06:41 | 27828.87 | 27841.42 | 27792.65 | target | +2.77 | +140.6 | win |
| 151 | 2026-05-05 | SPX | 15:00 | short | 15:17 | 7269.60 | 7272.34 | 7262.03 | stop | -1.36 | +139.3 | loss (stop): RR below 3, after a loss today |
| 152 | 2026-05-06 | SPX | 10:00 | short | 10:04 | 7319.35 | 7323.05 | 7301.04 | stop | -1.27 | +138.0 | loss (stop): against daily bias, against AMD |
| 153 | 2026-05-07 | NSX | 01:00 | short | 01:07 | 28586.50 | 28597.60 | 28568.77 | stop | -1.27 | +136.7 | loss (stop): against daily bias, RR below 3 |
| 154 | 2026-05-07 | NSX | 07:00 | short | 07:09 | 28627.78 | 28633.27 | 28578.01 | stop | -1.55 | +135.2 | loss (stop): against daily bias, after a loss today |
| 155 | 2026-05-07 | NSX | 14:00 | short | 14:11 | 28561.89 | 28596.56 | 28433.51 | time | -0.12 | +135.1 | loss (time): against daily bias, no OB+FVG overlap, after a loss today |
| 156 | 2026-05-08 | NSX | 09:00 | long | 09:19 | 28771.35 | 28756.47 | 28862.92 | stop | -1.20 | +133.9 | loss (stop): wrong half of range, against AMD |
| 157 | 2026-05-08 | SPX | 14:00 | short | 14:12 | 7398.30 | 7403.25 | 7390.54 | target | +1.47 | +135.3 | win |
| 158 | 2026-05-11 | SPX | 02:00 | short | 02:30 | 7390.74 | 7391.75 | 7386.04 | target | +4.18 | +139.5 | win |
| 159 | 2026-05-11 | SPX | 12:00 | short | 12:34 | 7424.75 | 7426.25 | 7411.75 | target | +8.34 | +147.9 | win |
| 160 | 2026-05-13 | NSX | 11:00 | short | 11:14 | 29218.09 | 29244.34 | 29010.46 | stop | -1.11 | +146.7 | loss (stop): against AMD |
| 161 | 2026-05-14 | NSX | 12:00 | short | 12:16 | 29665.03 | 29674.16 | 29559.44 | stop | -1.33 | +145.4 | loss (stop): against daily bias, against AMD |
| 162 | 2026-05-14 | SPX | 12:00 | short | 12:16 | 7513.05 | 7516.94 | 7492.65 | target | +5.11 | +150.5 | win |
| 163 | 2026-05-18 | NSX | 02:00 | long | 02:10 | 28932.39 | 28921.17 | 29001.07 | stop | -1.27 | +149.3 | loss (stop): against daily bias, no OB+FVG overlap |
| 164 | 2026-05-18 | NSX | 03:00 | short | 03:26 | 29013.94 | 29046.88 | 28894.73 | stop | -1.09 | +148.2 | loss (stop): wrong half of range, no OB+FVG overlap, after a loss today |
| 165 | 2026-05-18 | SPX | 03:00 | short | 03:26 | 7374.35 | 7379.84 | 7354.85 | stop | -1.18 | +147.0 | loss (stop): wrong half of range |
| 166 | 2026-05-19 | SPX | 12:00 | short | 12:07 | 7351.45 | 7358.50 | 7335.23 | stop | -1.14 | +145.8 | loss (stop): wrong half of range, no OB+FVG overlap, RR below 3, against AMD |
| 167 | 2026-05-20 | NSX | 06:00 | short | 06:11 | 29047.81 | 29062.23 | 28972.72 | stop | -1.21 | +144.6 | loss (stop): no OB+FVG overlap |
| 168 | 2026-05-20 | SPX | 07:00 | long | 07:08 | 7382.34 | 7378.84 | 7391.70 | stop | -1.29 | +143.3 | loss (stop): against daily bias, wrong half of range, RR below 3, against AMD |
| 169 | 2026-05-20 | NSX | 09:00 | long | 09:35 | 29009.66 | 28978.05 | 29075.23 | stop | -1.09 | +142.2 | loss (stop): against daily bias, wrong half of range, RR below 3, against AMD, after a loss today |
| 170 | 2026-05-21 | SPX | 06:00 | long | 06:12 | 7432.34 | 7430.53 | 7443.35 | stop | -1.55 | +140.7 | loss (stop): wrong half of range, against AMD |
| 171 | 2026-05-21 | NSX | 09:00 | long | 09:31 | 29112.56 | 29089.95 | 29193.49 | stop | -1.13 | +139.6 | loss (stop): wrong half of range, against AMD |
| 172 | 2026-05-21 | SPX | 10:00 | short | 10:14 | 7415.70 | 7423.84 | 7391.23 | target | +2.95 | +142.5 | win |
| 173 | 2026-05-22 | NSX | 01:00 | short | 01:13 | 29517.34 | 29524.28 | 29487.17 | target | +4.13 | +146.6 | win |
| 174 | 2026-05-22 | NSX | 02:00 | long | 02:04 | 29477.35 | 29457.59 | 29528.83 | stop | -1.15 | +145.5 | loss (stop): wrong half of range, RR below 3 |
| 175 | 2026-05-22 | SPX | 02:00 | long | 02:04 | 7469.13 | 7464.95 | 7476.50 | stop | -1.24 | +144.2 | loss (stop): wrong half of range, no OB+FVG overlap, RR below 3 |
| 176 | 2026-05-22 | NSX | 13:00 | short | 13:22 | 29605.64 | 29629.62 | 29557.59 | stop | -1.13 | +143.1 | loss (stop): against daily bias, no OB+FVG overlap, RR below 3, after a loss today |
| 177 | 2026-05-25 | NSX | 05:00 | short | 05:18 | 29890.58 | 29899.63 | 29850.77 | stop | -1.33 | +141.8 | loss (stop): against daily bias |
| 178 | 2026-05-25 | SPX | 09:00 | long | 09:24 | 7542.04 | 7541.35 | 7551.05 | stop | -2.45 | +139.3 | loss (stop): wrong half of range, against AMD |
| 179 | 2026-05-25 | NSX | 09:00 | long | 09:32 | 29868.22 | 29861.91 | 29910.51 | target | +6.47 | +145.8 | win |
| 180 | 2026-05-28 | SPX | 04:00 | short | 04:04 | 7516.00 | 7518.95 | 7509.94 | stop | -1.34 | +144.5 | loss (stop): against daily bias, wrong half of range, RR below 3 |
| 181 | 2026-05-28 | SPX | 15:00 | long | 15:12 | 7561.25 | 7559.54 | 7567.10 | stop | -1.59 | +142.9 | loss (stop): against daily bias, wrong half of range, against AMD, after a loss today |
| 182 | 2026-05-29 | NSX | 06:00 | long | 06:17 | 30236.27 | 30227.36 | 30295.33 | target | +6.46 | +149.3 | win |
| 183 | 2026-05-29 | SPX | 14:00 | long | 14:45 | 7572.65 | 7568.64 | 7587.14 | target | +3.49 | +152.8 | win |
| 184 | 2026-05-29 | NSX | 14:00 | long | 14:58 | 30252.48 | 30229.02 | 30347.79 | target | +4.00 | +156.8 | win |
| 185 | 2026-06-01 | SPX | 07:00 | short | 07:50 | 7605.20 | 7609.13 | 7596.94 | target | +1.97 | +158.8 | win |
| 186 | 2026-06-02 | SPX | 07:00 | long | 07:56 | 7585.15 | 7583.44 | 7591.50 | stop | -1.58 | +157.2 | loss (stop): against daily bias, no OB+FVG overlap, against AMD |
| 187 | 2026-06-02 | SPX | 08:00 | short | 08:29 | 7589.64 | 7590.44 | 7583.44 | target | +7.04 | +164.3 | win |
| 188 | 2026-06-04 | SPX | 09:00 | short | 09:23 | 7540.00 | 7543.25 | 7525.25 | stop | -1.31 | +163.0 | loss (stop): wrong half of range, no OB+FVG overlap |
| 189 | 2026-06-04 | NSX | 09:00 | short | 09:27 | 30242.34 | 30273.13 | 30166.47 | target | +2.42 | +165.4 | win |
| 190 | 2026-06-05 | NSX | 06:00 | short | 06:44 | 30166.72 | 30178.77 | 30095.21 | target | +5.81 | +171.2 | win |
| 191 | 2026-06-08 | SPX | 10:00 | long | 10:03 | 7428.94 | 7418.93 | 7461.15 | target | +3.17 | +174.3 | win |
| 192 | 2026-06-08 | SPX | 11:00 | short | 11:23 | 7458.25 | 7465.74 | 7418.93 | target | +5.19 | +179.5 | win |
| 193 | 2026-06-09 | SPX | 05:00 | short | 05:35 | 7436.34 | 7440.90 | 7418.55 | stop | -1.22 | +178.3 | loss (stop): against daily bias |
| 194 | 2026-06-10 | NSX | 01:00 | long | 01:30 | 28859.93 | 28817.69 | 28964.81 | target | +2.45 | +180.8 | win |
| 195 | 2026-06-10 | NSX | 03:00 | long | 03:33 | 28909.72 | 28890.52 | 28974.50 | stop | -1.16 | +179.6 | loss (stop): against daily bias |
| 196 | 2026-06-12 | SPX | 01:00 | short | 01:15 | 7403.94 | 7406.75 | 7394.54 | target | +3.18 | +182.8 | win |
| 197 | 2026-06-12 | NSX | 01:00 | short | 01:16 | 29507.43 | 29525.95 | 29460.24 | target | +2.47 | +185.2 | win |
| 198 | 2026-06-12 | SPX | 10:00 | short | 10:25 | 7410.00 | 7423.14 | 7361.64 | stop | -1.08 | +184.2 | loss (stop): against daily bias, against AMD |
| 199 | 2026-06-15 | SPX | 02:00 | short | 02:03 | 7524.44 | 7526.50 | 7519.23 | target | +2.28 | +186.4 | win |
| 200 | 2026-06-15 | SPX | 03:00 | long | 03:09 | 7518.75 | 7514.75 | 7526.50 | stop | -1.25 | +185.2 | loss (stop): wrong half of range, RR below 3 |
| 201 | 2026-06-17 | NSX | 06:00 | long | 06:34 | 30121.88 | 30086.29 | 30191.85 | stop | -1.08 | +184.1 | loss (stop): against daily bias, RR below 3, against AMD |
| 202 | 2026-06-17 | SPX | 10:00 | long | 10:05 | 7512.04 | 7506.55 | 7527.95 | target | +2.80 | +186.9 | win |
| 203 | 2026-06-17 | NSX | 12:00 | short | 12:06 | 30124.43 | 30140.58 | 30015.22 | stop | -1.19 | +185.7 | loss (stop): against daily bias, wrong half of range, against AMD, after a loss today |
| 204 | 2026-06-18 | NSX | 02:00 | long | 02:16 | 30020.24 | 30002.20 | 30056.28 | stop | -1.17 | +184.6 | loss (stop): against daily bias, wrong half of range, RR below 3 |
| 205 | 2026-06-18 | SPX | 05:00 | long | 05:12 | 7479.40 | 7476.44 | 7498.60 | stop | -1.34 | +183.2 | loss (stop): against daily bias, wrong half of range |
| 206 | 2026-06-19 | SPX | 05:00 | short | 05:06 | 7491.65 | 7495.84 | 7484.35 | target | +1.63 | +184.9 | win |
| 207 | 2026-06-19 | NSX | 07:00 | long | 07:13 | 30242.48 | 30225.76 | 30321.32 | stop | -1.18 | +183.7 | loss (stop): wrong half of range |
| 208 | 2026-06-19 | SPX | 10:00 | long | 10:16 | 7491.24 | 7487.83 | 7496.95 | target | +1.53 | +185.2 | win |
| 209 | 2026-06-19 | NSX | 11:00 | short | 11:29 | 30385.31 | 30393.90 | 30329.64 | time | +5.46 | +190.7 | win |
| 210 | 2026-06-22 | NSX | 15:00 | long | 15:14 | 30258.05 | 30223.14 | 30351.65 | target | +2.64 | +193.3 | win |
| 211 | 2026-06-23 | NSX | 13:00 | long | 13:17 | 29532.66 | 29488.02 | 29613.18 | stop | -1.07 | +192.2 | loss (stop): against daily bias, no OB+FVG overlap, RR below 3, against AMD |
| 212 | 2026-06-24 | NSX | 08:00 | short | 08:30 | 29553.54 | 29564.47 | 29427.14 | target | +11.42 | +203.7 | win |
| 213 | 2026-06-24 | SPX | 12:00 | long | 12:12 | 7414.73 | 7406.65 | 7428.00 | stop | -1.12 | +202.5 | loss (stop): against daily bias, wrong half of range, RR below 3, against AMD |
| 214 | 2026-06-24 | SPX | 15:00 | long | 15:27 | 7347.65 | 7337.90 | 7376.35 | stop | -1.10 | +201.4 | loss (stop): against daily bias, no OB+FVG overlap, RR below 3, against AMD, after a loss today |
| 215 | 2026-06-25 | SPX | 04:00 | short | 04:06 | 7421.94 | 7424.70 | 7411.65 | target | +3.55 | +205.0 | win |
| 216 | 2026-06-26 | NSX | 05:00 | long | 05:36 | 29084.69 | 29047.18 | 29259.85 | stop | -1.08 | +203.9 | loss (stop): against daily bias |
| 217 | 2026-06-29 | SPX | 09:00 | short | 09:22 | 7399.67 | 7404.48 | 7391.27 | target | +1.64 | +205.5 | win |
| 218 | 2026-06-30 | SPX | 01:00 | short | 01:06 | 7451.34 | 7452.60 | 7440.35 | target | +8.35 | +213.9 | win |
| 219 | 2026-06-30 | NSX | 06:00 | short | 06:07 | 29808.04 | 29816.53 | 29750.31 | stop | -1.35 | +212.5 | loss (stop): against daily bias |
| 220 | 2026-07-01 | NSX | 06:00 | short | 06:08 | 30097.19 | 30114.24 | 30063.49 | stop | -1.18 | +211.4 | loss (stop): against daily bias, RR below 3, against AMD |
| 221 | 2026-07-01 | SPX | 06:00 | short | 06:17 | 7472.54 | 7474.72 | 7464.97 | stop | -1.46 | +209.9 | loss (stop): against daily bias, against AMD |
| 222 | 2026-07-02 | NSX | 06:00 | long | 06:08 | 29679.75 | 29663.35 | 29777.65 | stop | -1.18 | +208.7 | loss (stop): against daily bias |
| 223 | 2026-07-02 | SPX | 06:00 | long | 06:21 | 7478.15 | 7474.94 | 7485.50 | target | +2.13 | +210.9 | win |
| 224 | 2026-07-02 | SPX | 07:00 | short | 07:12 | 7484.70 | 7487.05 | 7474.94 | stop | -1.42 | +209.4 | loss (stop): against daily bias, wrong half of range, against AMD |
| 225 | 2026-07-02 | NSX | 09:00 | long | 09:36 | 29847.22 | 29750.54 | 30056.60 | stop | -1.03 | +208.4 | loss (stop): against daily bias, RR below 3, after a loss today |
| 226 | 2026-07-03 | NSX | 04:00 | short | 04:58 | 29620.89 | 29639.69 | 29592.52 | stop | -1.16 | +207.2 | loss (stop): RR below 3 |
| 227 | 2026-07-06 | SPX | 04:00 | short | 04:25 | 7512.95 | 7517.44 | 7503.25 | target | +2.05 | +209.3 | win |
| 228 | 2026-07-06 | SPX | 06:00 | short | 06:14 | 7515.45 | 7517.25 | 7508.25 | target | +3.71 | +213.0 | win |
| 229 | 2026-07-07 | NSX | 04:00 | long | 04:55 | 29425.35 | 29404.78 | 29506.40 | stop | -1.15 | +211.9 | loss (stop): against daily bias, no OB+FVG overlap |
| 230 | 2026-07-09 | NSX | 01:00 | short | 01:11 | 29320.83 | 29345.49 | 29246.65 | stop | -1.12 | +210.7 | loss (stop): all checks passed; the setup simply failed |
| 231 | 2026-07-09 | SPX | 01:00 | short | 01:47 | 7499.35 | 7505.40 | 7488.06 | stop | -1.17 | +209.6 | loss (stop): no OB+FVG overlap, RR below 3 |
| 232 | 2026-07-09 | NSX | 15:00 | long | 15:08 | 29705.23 | 29688.90 | 29763.81 | stop | -1.18 | +208.4 | loss (stop): against daily bias, wrong half of range, no OB+FVG overlap, against AMD, after a loss today |
| 233 | 2026-07-09 | SPX | 15:00 | long | 15:54 | 7534.83 | 7533.64 | 7545.27 | time | +5.93 | +214.3 | win |
| 234 | 2026-07-13 | NSX | 11:00 | short | 11:06 | 29511.10 | 29546.94 | 29288.03 | target | +6.18 | +220.5 | win |
| 235 | 2026-07-14 | SPX | 14:00 | short | 14:19 | 7551.82 | 7554.03 | 7541.11 | time | +2.76 | +223.3 | win |
| 236 | 2026-07-16 | NSX | 14:00 | long | 14:18 | 29070.72 | 29022.69 | 29148.41 | stop | -1.06 | +222.2 | loss (stop): RR below 3, against AMD |
| 237 | 2026-07-17 | SPX | 07:00 | short | 07:05 | 7475.91 | 7479.67 | 7464.67 | target | +2.85 | +225.0 | win |
| 238 | 2026-07-17 | SPX | 12:00 | short | 12:10 | 7486.06 | 7496.41 | 7464.32 | stop | -1.10 | +223.9 | loss (stop): against daily bias, wrong half of range, RR below 3, against AMD |
| 239 | 2026-07-20 | SPX | 12:00 | short | 12:27 | 7489.21 | 7495.34 | 7463.24 | target | +4.15 | +228.1 | win |
| 240 | 2026-07-22 | NSX | 08:00 | long | 08:48 | 28847.59 | 28825.41 | 28995.11 | stop | -1.14 | +227.0 | loss (stop): no OB+FVG overlap, against AMD |
| 241 | 2026-07-23 | NSX | 01:00 | short | 01:40 | 28985.19 | 29016.01 | 28900.82 | target | +2.69 | +229.7 | win |
| 242 | 2026-07-23 | NSX | 02:00 | long | 02:35 | 28920.61 | 28910.47 | 29016.01 | stop | -1.30 | +228.4 | loss (stop): against daily bias |
| 243 | 2026-07-23 | NSX | 10:00 | long | 10:41 | 28564.35 | 28482.76 | 28720.23 | stop | -1.04 | +227.3 | loss (stop): against daily bias, RR below 3, after a loss today |
| 244 | 2026-07-23 | SPX | 15:00 | short | 15:30 | 7398.96 | 7403.09 | 7390.12 | target | +2.02 | +229.3 | win |
| 245 | 2026-07-27 | NSX | 09:00 | short | 09:03 | 28528.55 | 28546.35 | 28476.13 | target | +2.86 | +232.2 | win |
| 246 | 2026-07-27 | NSX | 14:00 | short | 14:19 | 27925.41 | 27958.80 | 27834.31 | stop | -1.09 | +231.1 | loss (stop): wrong half of range, RR below 3 |
| 247 | 2026-07-28 | NSX | 10:00 | long | 10:38 | 27579.28 | 27461.15 | 27876.54 | target | +2.50 | +233.6 | win |
| 248 | 2026-07-28 | NSX | 12:00 | short | 12:09 | 27869.24 | 27918.47 | 27620.05 | stop | -1.06 | +232.6 | loss (stop): against daily bias, wrong half of range, no OB+FVG overlap, against AMD |
| 249 | 2026-07-29 | NSX | 09:00 | long | 09:37 | 27744.47 | 27690.44 | 27859.00 | stop | -1.06 | +231.5 | loss (stop): against daily bias, wrong half of range, RR below 3, against AMD |
| 250 | 2026-07-30 | SPX | 11:00 | long | 11:06 | 7382.29 | 7376.84 | 7417.54 | stop | -1.18 | +230.3 | loss (stop): against daily bias, wrong half of range |
| 251 | 2026-08-03 | SPX | 03:00 | long | 03:17 | 7528.99 | 7524.99 | 7537.75 | stop | -1.25 | +229.1 | loss (stop): wrong half of range, RR below 3 |
| 252 | 2026-08-03 | NSX | 03:00 | long | 03:17 | 28476.40 | 28451.69 | 28538.86 | stop | -1.12 | +227.9 | loss (stop): wrong half of range, RR below 3 |
| 253 | 2026-08-03 | NSX | 05:00 | short | 05:03 | 28460.05 | 28478.43 | 28350.54 | target | +5.88 | +233.8 | win |
| 254 | 2026-08-03 | NSX | 09:00 | short | 09:23 | 28355.43 | 28370.30 | 28261.42 | target | +6.22 | +240.0 | win |
| 255 | 2026-08-03 | SPX | 15:00 | short | 15:10 | 7606.55 | 7610.16 | 7597.61 | time | +1.39 | +241.4 | win |
| 256 | 2026-08-06 | SPX | 13:00 | short | 13:04 | 7711.68 | 7715.15 | 7698.20 | stop | -1.29 | +240.1 | loss (stop): against daily bias, wrong half of range, no OB+FVG overlap, against AMD |
| 257 | 2026-08-10 | NSX | 05:00 | short | 05:15 | 29863.32 | 29870.59 | 29826.73 | target | +4.83 | +245.0 | win |
| 258 | 2026-08-10 | SPX | 06:00 | long | 06:05 | 7766.49 | 7764.68 | 7769.49 | stop | -1.55 | +243.4 | loss (stop): wrong half of range, RR below 3, against AMD |
| 259 | 2026-08-10 | NSX | 10:00 | short | 10:35 | 29759.94 | 29787.84 | 29606.84 | time | +4.61 | +248.0 | win |
| 260 | 2026-08-10 | NSX | 12:00 | short | 12:10 | 29717.31 | 29746.20 | 29629.88 | target | +2.97 | +251.0 | win |
| 261 | 2026-08-10 | NSX | 14:00 | long | 14:36 | 29645.34 | 29632.45 | 29698.88 | stop | -1.23 | +249.8 | loss (stop): wrong half of range, no OB+FVG overlap, against AMD |
| 262 | 2026-08-11 | NSX | 01:00 | long | 01:18 | 29729.84 | 29720.87 | 29750.56 | stop | -1.33 | +248.4 | loss (stop): wrong half of range, RR below 3 |
| 263 | 2026-08-11 | NSX | 02:00 | long | 02:06 | 29695.18 | 29676.48 | 29743.29 | stop | -1.16 | +247.3 | loss (stop): RR below 3, after a loss today |
| 264 | 2026-08-11 | SPX | 02:00 | long | 02:17 | 7758.86 | 7756.61 | 7765.36 | stop | -1.44 | +245.8 | loss (stop): wrong half of range, RR below 3 |
| 265 | 2026-08-12 | SPX | 08:00 | short | 08:16 | 7749.25 | 7750.40 | 7743.13 | stop | -1.87 | +244.0 | loss (stop): all checks passed; the setup simply failed |
| 266 | 2026-08-13 | NSX | 05:00 | long | 05:21 | 29735.08 | 29718.02 | 29771.46 | target | +2.05 | +246.0 | win |
| 267 | 2026-08-14 | NSX | 09:00 | short | 09:30 | 30168.01 | 30183.94 | 30111.82 | target | +3.43 | +249.4 | win |
| 268 | 2026-08-17 | SPX | 11:00 | short | 11:27 | 7777.96 | 7779.14 | 7769.16 | target | +7.02 | +256.5 | win |
| 269 | 2026-08-18 | SPX | 08:00 | short | 08:20 | 7717.05 | 7718.38 | 7710.62 | stop | -1.75 | +254.7 | loss (stop): wrong half of range, against AMD |
| 270 | 2026-08-21 | NSX | 04:00 | short | 04:30 | 29350.29 | 29378.30 | 29297.54 | stop | -1.11 | +253.6 | loss (stop): wrong half of range, RR below 3 |
| 271 | 2026-08-24 | SPX | 07:00 | long | 07:27 | 7654.82 | 7648.43 | 7665.83 | target | +1.64 | +255.3 | win |
| 272 | 2026-08-24 | NSX | 13:00 | long | 13:20 | 29087.66 | 29080.93 | 29149.11 | stop | -1.45 | +253.8 | loss (stop): against daily bias, against AMD |
| 273 | 2026-08-25 | NSX | 03:00 | short | 03:09 | 29196.29 | 29214.76 | 29154.72 | target | +2.17 | +256.0 | win |
| 274 | 2026-08-25 | SPX | 08:00 | short | 08:25 | 7688.82 | 7692.82 | 7677.07 | target | +2.81 | +258.8 | win |
| 275 | 2026-08-25 | SPX | 11:00 | short | 11:53 | 7668.00 | 7675.95 | 7648.54 | stop | -1.13 | +257.7 | loss (stop): RR below 3, against AMD |
| 276 | 2026-08-25 | NSX | 14:00 | long | 14:08 | 29138.54 | 29131.82 | 29207.71 | stop | -1.45 | +256.2 | loss (stop): against daily bias, wrong half of range, no OB+FVG overlap, against AMD |
| 277 | 2026-08-26 | SPX | 09:00 | long | 09:29 | 7665.04 | 7662.91 | 7682.69 | target | +8.06 | +264.3 | win |
| 278 | 2026-08-26 | SPX | 15:00 | short | 15:38 | 7684.80 | 7690.98 | 7671.27 | time | +1.08 | +265.4 | win |
| 279 | 2026-08-27 | SPX | 06:00 | long | 06:51 | 7706.62 | 7704.37 | 7715.18 | target | +3.58 | +268.9 | win |
| 280 | 2026-08-27 | NSX | 10:00 | short | 10:33 | 29521.88 | 29556.93 | 29360.97 | stop | -1.09 | +267.8 | loss (stop): against daily bias, against AMD |
| 281 | 2026-08-28 | NSX | 03:00 | long | 03:53 | 29545.32 | 29536.17 | 29587.71 | stop | -1.33 | +266.5 | loss (stop): wrong half of range |
| 282 | 2026-08-28 | SPX | 05:00 | long | 05:31 | 7727.17 | 7725.44 | 7734.19 | stop | -1.58 | +264.9 | loss (stop): wrong half of range |
| 283 | 2026-08-28 | SPX | 11:00 | short | 11:04 | 7768.27 | 7771.00 | 7715.59 | target | +19.11 | +284.1 | win |
| 284 | 2026-08-28 | SPX | 14:00 | short | 14:15 | 7712.40 | 7715.39 | 7700.68 | target | +3.75 | +287.8 | win |
| 285 | 2026-08-31 | NSX | 12:00 | long | 12:17 | 29338.65 | 29309.87 | 29391.39 | target | +1.78 | +289.6 | win |
| 286 | 2026-08-31 | NSX | 14:00 | short | 14:13 | 29396.80 | 29405.56 | 29336.80 | stop | -1.34 | +288.2 | loss (stop): against daily bias, wrong half of range, no OB+FVG overlap, against AMD |
| 287 | 2026-09-01 | NSX | 03:00 | long | 03:10 | 29471.50 | 29463.11 | 29517.79 | stop | -1.36 | +286.9 | loss (stop): against daily bias, wrong half of range |
| 288 | 2026-09-02 | SPX | 02:00 | long | 02:29 | 7623.37 | 7622.05 | 7633.18 | stop | -1.76 | +285.1 | loss (stop): against daily bias, no OB+FVG overlap |
| 289 | 2026-09-02 | SPX | 06:00 | long | 06:23 | 7615.11 | 7611.62 | 7623.24 | stop | -1.29 | +283.8 | loss (stop): against daily bias, no OB+FVG overlap, RR below 3, after a loss today |
| 290 | 2026-09-04 | NSX | 02:00 | short | 02:18 | 29586.86 | 29601.60 | 29549.51 | target | +2.43 | +286.3 | win |
| 291 | 2026-09-04 | NSX | 15:00 | short | 15:27 | 29491.40 | 29506.69 | 29434.28 | stop | -1.20 | +285.1 | loss (stop): against daily bias, no OB+FVG overlap |
| 292 | 2026-09-04 | SPX | 15:00 | short | 15:27 | 7715.34 | 7719.04 | 7706.69 | stop | -1.27 | +283.8 | loss (stop): against daily bias, RR below 3 |
| 293 | 2026-09-07 | NSX | 12:00 | short | 12:35 | 29571.76 | 29575.39 | 29529.00 | stop | -1.83 | +282.0 | loss (stop): against daily bias |
| 294 | 2026-09-08 | SPX | 04:00 | long | 04:08 | 7686.03 | 7682.27 | 7705.03 | target | +4.92 | +286.9 | win |
| 295 | 2026-09-08 | SPX | 12:00 | long | 12:07 | 7690.73 | 7687.22 | 7698.73 | stop | -1.28 | +285.6 | loss (stop): against daily bias, no OB+FVG overlap, RR below 3 |
| 296 | 2026-09-09 | SPX | 03:00 | long | 03:14 | 7680.21 | 7678.48 | 7686.28 | stop | -1.58 | +284.0 | loss (stop): against daily bias |
| 297 | 2026-09-09 | NSX | 03:00 | long | 03:14 | 29551.78 | 29535.99 | 29607.95 | stop | -1.19 | +282.9 | loss (stop): against daily bias |
| 298 | 2026-09-10 | SPX | 13:00 | short | 13:05 | 7603.40 | 7611.09 | 7585.42 | target | +2.27 | +285.1 | win |
| 299 | 2026-09-10 | NSX | 13:00 | short | 13:05 | 29200.39 | 29238.71 | 29107.42 | target | +2.39 | +287.5 | win |
| 300 | 2026-09-10 | NSX | 14:00 | long | 14:48 | 29130.22 | 29121.72 | 29238.71 | stop | -1.35 | +286.2 | loss (stop): against daily bias, against AMD |
| 301 | 2026-09-11 | SPX | 04:00 | long | 04:15 | 7622.37 | 7619.12 | 7628.63 | target | +1.77 | +287.9 | win |
| 302 | 2026-09-11 | NSX | 04:00 | long | 04:15 | 29222.05 | 29207.43 | 29248.09 | target | +1.68 | +289.6 | win |
| 303 | 2026-09-14 | SPX | 03:00 | long | 03:06 | 7610.38 | 7604.37 | 7621.87 | stop | -1.17 | +288.4 | loss (stop): RR below 3 |
| 304 | 2026-09-16 | SPX | 09:00 | long | 09:30 | 7603.66 | 7601.91 | 7616.42 | stop | -1.57 | +286.9 | loss (stop): against daily bias, wrong half of range, against AMD |
| 305 | 2026-09-16 | SPX | 13:00 | long | 13:23 | 7607.50 | 7603.52 | 7618.38 | target | +2.61 | +289.5 | win |
| 306 | 2026-09-17 | NSX | 02:00 | long | 02:16 | 29072.10 | 29062.82 | 29147.56 | target | +7.97 | +297.4 | win |
| 307 | 2026-09-21 | NSX | 06:00 | short | 06:46 | 29969.00 | 29977.02 | 29940.32 | target | +3.39 | +300.8 | win |
| 308 | 2026-09-21 | SPX | 08:00 | long | 08:44 | 7696.99 | 7695.23 | 7702.24 | stop | -1.57 | +299.3 | loss (stop): wrong half of range, no OB+FVG overlap, RR below 3, against AMD |
| 309 | 2026-09-21 | SPX | 10:00 | short | 10:07 | 7701.90 | 7707.90 | 7690.37 | stop | -1.17 | +298.1 | loss (stop): against daily bias, no OB+FVG overlap, RR below 3, after a loss today |
| 310 | 2026-09-22 | SPX | 14:00 | short | 14:37 | 7768.68 | 7773.42 | 7760.41 | stop | -1.21 | +296.9 | loss (stop): against daily bias, RR below 3, against AMD |
| 311 | 2026-09-23 | NSX | 15:00 | short | 15:34 | 30479.40 | 30487.39 | 30431.34 | target | +5.83 | +302.7 | win |
| 312 | 2026-09-24 | NSX | 08:00 | long | 08:32 | 30158.20 | 30133.03 | 30218.25 | stop | -1.12 | +301.6 | loss (stop): against daily bias, RR below 3, against AMD |
| 313 | 2026-09-24 | NSX | 13:00 | short | 13:13 | 30485.01 | 30526.70 | 30215.69 | time | +0.43 | +302.0 | win |
| 314 | 2026-09-25 | SPX | 11:00 | short | 11:31 | 7725.35 | 7728.13 | 7692.91 | stop | -1.36 | +300.7 | loss (stop): against AMD |
| 315 | 2026-09-25 | NSX | 14:00 | short | 14:20 | 30639.89 | 30650.01 | 30593.03 | target | +4.48 | +305.1 | win |
| 316 | 2026-09-25 | SPX | 14:00 | short | 14:23 | 7742.46 | 7744.91 | 7733.15 | target | +3.60 | +308.7 | win |
| 317 | 2026-10-01 | NSX | 09:00 | long | 09:04 | 30560.52 | 30540.41 | 30621.51 | stop | -1.15 | +307.6 | loss (stop): wrong half of range, against AMD |
| 318 | 2026-10-02 | NSX | 09:00 | short | 09:14 | 30918.69 | 30965.29 | 30663.12 | stop | -1.06 | +306.5 | loss (stop): against daily bias, no OB+FVG overlap |
| 319 | 2026-10-02 | SPX | 09:00 | short | 09:43 | 7744.62 | 7747.63 | 7698.62 | stop | -1.33 | +305.2 | loss (stop): all checks passed; the setup simply failed |
| 320 | 2026-10-02 | SPX | 13:00 | short | 13:05 | 7727.42 | 7729.68 | 7716.04 | target | +4.81 | +310.0 | win |
| 321 | 2026-10-05 | SPX | 06:00 | long | 06:17 | 7710.02 | 7708.77 | 7720.65 | stop | -1.80 | +308.2 | loss (stop): all checks passed; the setup simply failed |
| 322 | 2026-10-06 | NSX | 01:00 | short | 01:32 | 31112.99 | 31121.47 | 31083.50 | stop | -1.35 | +306.8 | loss (stop): against daily bias |
| 323 | 2026-10-08 | SPX | 01:00 | short | 01:19 | 7798.32 | 7799.83 | 7793.06 | stop | -1.66 | +305.2 | loss (stop): all checks passed; the setup simply failed |
| 324 | 2026-10-08 | NSX | 08:00 | short | 08:20 | 30949.75 | 30968.42 | 30888.00 | stop | -1.16 | +304.0 | loss (stop): wrong half of range, against AMD |
| 325 | 2026-10-08 | NSX | 12:00 | long | 12:11 | 30953.65 | 30924.87 | 31029.34 | target | +2.58 | +306.6 | win |
| 326 | 2026-10-08 | SPX | 12:00 | short | 12:35 | 7781.69 | 7789.53 | 7769.30 | target | +1.52 | +308.1 | win |
| 327 | 2026-10-12 | SPX | 01:00 | long | 01:50 | 7834.32 | 7832.58 | 7838.08 | stop | -1.58 | +306.5 | loss (stop): wrong half of range, no OB+FVG overlap, RR below 3 |
| 328 | 2026-10-13 | SPX | 07:00 | long | 07:11 | 7802.29 | 7796.65 | 7814.42 | stop | -1.18 | +305.4 | loss (stop): no OB+FVG overlap, RR below 3, against AMD |
| 329 | 2026-10-13 | NSX | 13:00 | long | 13:50 | 30491.53 | 30474.58 | 30586.70 | stop | -1.18 | +304.2 | loss (stop): against daily bias, no OB+FVG overlap, against AMD |
| 330 | 2026-10-15 | SPX | 08:00 | long | 08:30 | 7696.07 | 7693.82 | 7707.33 | stop | -1.45 | +302.7 | loss (stop): against daily bias, no OB+FVG overlap, against AMD |
| 331 | 2026-10-15 | SPX | 09:00 | long | 09:38 | 7684.83 | 7678.06 | 7706.81 | stop | -1.15 | +301.6 | loss (stop): against daily bias, against AMD, after a loss today |
| 332 | 2026-10-15 | NSX | 09:00 | long | 09:38 | 29525.41 | 29472.17 | 29660.92 | stop | -1.06 | +300.5 | loss (stop): against daily bias, RR below 3 |
| 333 | 2026-10-19 | SPX | 09:00 | short | 09:36 | 7700.40 | 7705.90 | 7690.13 | target | +1.78 | +302.3 | win |
| 334 | 2026-10-20 | SPX | 06:00 | short | 06:23 | 7691.78 | 7694.02 | 7678.11 | target | +5.86 | +308.2 | win |
| 335 | 2026-10-20 | SPX | 15:00 | long | 15:27 | 7707.16 | 7703.95 | 7724.14 | stop | -1.31 | +306.9 | loss (stop): against daily bias, wrong half of range, against AMD |
| 336 | 2026-10-21 | SPX | 01:00 | long | 01:11 | 7735.76 | 7734.51 | 7739.28 | stop | -1.80 | +305.1 | loss (stop): against daily bias, wrong half of range, RR below 3 |
| 337 | 2026-10-21 | SPX | 03:00 | long | 03:02 | 7725.76 | 7723.51 | 7734.03 | target | +3.45 | +308.5 | win |
| 338 | 2026-10-21 | NSX | 03:00 | long | 03:02 | 29634.14 | 29622.26 | 29683.03 | target | +3.99 | +312.5 | win |
| 339 | 2026-10-21 | NSX | 14:00 | long | 14:06 | 29864.54 | 29856.51 | 29928.81 | stop | -1.37 | +311.1 | loss (stop): against daily bias, wrong half of range |
| 340 | 2026-10-22 | SPX | 12:00 | short | 12:07 | 7671.75 | 7679.24 | 7649.01 | stop | -1.13 | +310.0 | loss (stop): against daily bias, wrong half of range, against AMD |
| 341 | 2026-10-22 | SPX | 15:00 | long | 15:06 | 7641.16 | 7636.51 | 7662.68 | target | +4.51 | +314.5 | win |
| 342 | 2026-10-23 | SPX | 10:00 | short | 10:08 | 7630.26 | 7636.52 | 7613.98 | target | +2.52 | +317.0 | win |
| 343 | 2026-10-26 | SPX | 06:00 | long | 06:16 | 7627.53 | 7624.66 | 7649.30 | target | +7.39 | +324.4 | win |
| 344 | 2026-10-26 | NSX | 10:00 | short | 10:10 | 29366.39 | 29406.44 | 29011.13 | time | +1.82 | +326.2 | win |
| 345 | 2026-10-28 | NSX | 04:00 | long | 04:17 | 29778.74 | 29753.91 | 29829.32 | stop | -1.12 | +325.1 | loss (stop): wrong half of range, RR below 3 |
| 346 | 2026-10-28 | NSX | 05:00 | short | 05:06 | 29785.17 | 29796.16 | 29732.33 | stop | -1.27 | +323.8 | loss (stop): against daily bias, after a loss today |
| 347 | 2026-10-28 | NSX | 07:00 | long | 07:07 | 29766.17 | 29741.64 | 29809.59 | stop | -1.12 | +322.7 | loss (stop): wrong half of range, RR below 3, against AMD, after a loss today |
| 348 | 2026-10-30 | SPX | 01:00 | long | 01:16 | 7649.94 | 7649.07 | 7655.82 | stop | -2.15 | +320.6 | loss (stop): against daily bias |
| 349 | 2026-10-30 | NSX | 01:00 | long | 01:20 | 28834.43 | 28809.44 | 28895.38 | target | +2.38 | +323.0 | win |
| 350 | 2026-11-03 | SPX | 02:00 | long | 02:34 | 7521.75 | 7514.99 | 7534.26 | target | +1.78 | +324.7 | win |
| 351 | 2026-11-03 | SPX | 07:00 | long | 07:08 | 7528.46 | 7524.70 | 7540.01 | target | +2.95 | +327.7 | win |
| 352 | 2026-11-06 | SPX | 01:00 | long | 01:33 | 7349.13 | 7345.88 | 7371.00 | stop | -1.31 | +326.4 | loss (stop): against daily bias |
| 353 | 2026-11-06 | SPX | 06:00 | long | 06:05 | 7373.94 | 7370.33 | 7385.24 | target | +2.99 | +329.4 | win |
| 354 | 2026-11-09 | NSX | 11:00 | short | 11:07 | 27848.06 | 27907.61 | 27585.31 | stop | -1.05 | +328.3 | loss (stop): against daily bias, against AMD |
| 355 | 2026-11-10 | NSX | 10:00 | short | 10:13 | 27920.36 | 27992.31 | 27534.28 | target | +5.35 | +333.7 | win |
| 356 | 2026-11-11 | SPX | 05:00 | short | 05:22 | 7575.21 | 7580.83 | 7565.08 | stop | -1.18 | +332.5 | loss (stop): against daily bias, RR below 3 |
| 357 | 2026-11-11 | NSX | 08:00 | long | 08:10 | 28252.92 | 28226.12 | 28302.45 | target | +1.79 | +334.3 | win |
| 358 | 2026-11-12 | NSX | 01:00 | short | 01:30 | 28098.62 | 28128.05 | 28031.56 | stop | -1.10 | +333.2 | loss (stop): against daily bias, wrong half of range, RR below 3 |
| 359 | 2026-11-12 | SPX | 03:00 | short | 03:16 | 7585.88 | 7589.00 | 7579.12 | stop | -1.32 | +331.9 | loss (stop): against daily bias, wrong half of range, RR below 3 |
| 360 | 2026-11-12 | NSX | 07:00 | long | 07:04 | 28122.67 | 28094.01 | 28167.54 | target | +1.51 | +333.4 | win |

## Win-rate study (2026-12-19), [Experimental], +5 trials (cumulative ICT 111)

The user asked for a 65-80% win rate. Pre-registered in `configs/ict/winrate.json` before any result: five exit-management variants from the SMC guide (MATI Trader, 50% take-profit rule with the stop moved past breakeven; NFP-day skip). Entries are the frozen `s60_all_rr1.5` entries. HistData NSXUSD, SPXUSD, XAUUSD, assumed spreads, net R. A win is net R > 0, so breakeven exits count as losses (they lose the costs). Run: ict-research 50480322376.

Pre-registered rule: choose on 2018-2022 the highest win rate among variants with mean R > 0 and t >= 3 on every market. **No variant qualified**, because gold's 2018-2022 base result is itself weak (t 0.94). The frozen strategy stays unchanged. The 2023-2026 numbers were already seen for the base strategy, so they are not a clean test.

| Variant | Market | 2018-22 win% / mean R / t | 2023-26 win% / mean R / t |
|---|---|---|---|
| base (frozen) | NSX | 41.7 / +0.40 / 4.6 | 40.6 / +0.70 / 6.2 |
| base (frozen) | SPX | 41.9 / +0.45 / 4.8 | 43.7 / +0.59 / 5.2 |
| base (frozen) | Gold | 43.9 / +0.09 / 0.9 | 44.6 / +0.46 / 4.7 |
| half off halfway to target, stop to breakeven | NSX | 58.5 / +0.29 / 4.6 | 59.1 / +0.60 / 7.3 |
| same | SPX | 56.2 / +0.26 / 3.7 | 59.6 / +0.40 / 4.9 |
| same | Gold | 52.4 / -0.16 / -2.4 | 60.8 / +0.33 / 4.7 |
| half off at +1R, stop to breakeven | NSX / SPX / Gold | 59.3 / 57.9 / 41.3 win%, all mean R < 0 | 70.7 / 62.5 / 62.5 win%, +0.27 / +0.03 / +0.02 |
| all off at +1R | NSX / SPX / Gold | 69.5 / 68.8 / 62.0 win%, +0.02 / -0.03 / -0.37 | 72.7 / 71.6 / 71.8 win%, +0.25 / +0.08 / +0.08 |
| half at +1R, skip first Friday | NSX / SPX / Gold | about the same as half at +1R | about the same |

Lessons:
- Win rate is bought with R. Every variant that raised the win rate cut the mean R. The 70%+ variants (fixed 1R) lost money in 2018-2022 and earn a quarter of the base R since 2023.
- Halfway partial plus breakeven is the only variant that kept a clearly positive edge on the indices in both periods (win rate about 56-60%, mean R about two thirds of base). Post hoc only on indices; not adopted, because the pre-registered rule required all three markets.
- Skipping the first Friday (NFP) changed nothing material.

## Halfway-partial replay, 2026-11-01 to 2026-12-18 (user request 2026-12-19), [Experimental]

The frozen strategy is shelved (kept unchanged in `configs/ict/daytrade.json`). User asked to replay the halfway-partial exit (`tp_half_be`) on US100 and US500. Two data sources, because none covers the whole range:
- HistData CFD bars (NSXUSD, SPXUSD) for November, published only to mid-month: NSX 5 trades, 5 wins, +8.1R; SPX 6 trades, 5 wins, +6.4R (frozen exit on the same trades: +6.5R and +3.9R). Run 50482590890.
- Yahoo NQ=F / ES=F futures from 2026-11-23 (Yahoo keeps 1-minute bars about 30 days; 11-13 to 11-20 returned no data): US100 15 trades, 53% wins, +3.3R; US500 13 trades, 77% wins, +8.1R. Run 50482445991, config `configs/ict/forward_halfway.json`.
- Gap with no data: about 2026-11-14 to 2026-11-20.
Combined: 39 trades, 28 wins (72%), about +26R. Assumed spreads; sample far too small to confirm a win rate.

## ICT mentorship / SMT / AMD filters on the halfway-partial trades (2026-12-19), [Experimental], +6 trials (cumulative ICT 117)

Source: the user's PDFs (ICT 2022 mentorship notes, SMT, AMD, Silver Bullet, ERL/IRL, weekly profiles; ICT Silver Edge summaries, not verified against the original videos). Pre-registered in `configs/ict/ict_filters.json`. Run 50488664127, HistData NSXUSD/SPXUSD, assumed spreads.

Rule (2018-2022): adopt a filter only if, on both markets, kept trades win more often than all trades and removed trades have lower mean R. **Nothing was adopted.**

| Variant | NSX 18-22 win% / mean R | NSX 23-26 | SPX 18-22 | SPX 23-26 |
|---|---|---|---|---|
| halfway partial + breakeven (base) | 58.5 / +0.29 | 59.1 / +0.60 | 56.2 / +0.26 | 59.6 / +0.40 |
| keep initial stop after partial (Ep 41) | 50.8 / +0.36 | 51.6 / +0.63 | 50.5 / +0.36 | 51.5 / +0.50 |
| no lunch 12:00-13:30 | 58.3 / +0.26 | 58.8 / +0.60 | 55.9 / +0.21 | 60.1 / +0.38 |
| kill zones only | 58.7 / +0.33 | 58.1 / +0.65 | 56.4 / +0.14 | 62.1 / +0.51 |
| daily bias | 60.2 / +0.26 | 60.2 / +0.63 | 55.0 / +0.25 | 58.7 / +0.33 |
| midnight-open premium/discount | 55.8 / +0.22 | 59.3 / +0.64 | 56.0 / +0.27 | 58.3 / +0.41 |
| SMT NQ/ES | 55.7 / +0.13 | 60.1 / +0.61 | 58.0 / +0.17 | 65.8 / +0.59 |

Lessons: none of the filters moved the win rate more than about 2 points in 2018-2022 on both markets; each cut the trade count by 10-75%. Keeping the initial stop earns more R but wins about 51% of the time. SMT looked best on SPX since 2023 (66%) but was weak in 2018-2022 and has a third of the trades. Not mechanised: weekly profiles (need discretionary HTF arrays), stop below the candle before the FVG, pyramiding. ERL/IRL is already the design. Average loss in 5-year HistData is about -1.6R (CFD spread costs), larger than the -1.05R in the 28-trade futures sample.

Gold, same exit, 2026-11-02 to 2026-12-18 (Twelve Data XAU/USD 1-minute, all 35 days present, assumed spread 0.35): 23 trades, 56.5% wins, +8.8R, average win +1.63R, average loss -1.24R. Weeks: +1.0, +0.6, 0 trades (11-16), +2.9, +0.7, +5.6, -1.9R. Run 50506830221, config `configs/ict/forward_halfway_gold.json`. Gold failed this exit in 2018-2022 (mean -0.16R) and passed since 2023 (60.8%, +0.33R).

## ICT Index and Gold Strategy saved (2026-12-19)

Card `research/ICT/13_ICT_INDEX_GOLD/strategy.md`, config `configs/ict/ict_index_gold.json` (halfway-partial exit on US100, US500, US30, gold).
- US30 2026-11-02 to 12-18 (run 50508619379): YM=F futures from 11-25 only (Yahoo): 12 trades, 41.7% wins, -1.5R. DIA ETF for the whole range (US session only): 17 trades, 52.9% wins, +15.8R.
- DIA 2021-12 to 2026-11 (run 50508617207): halfway exit 397 trades, 55.4% wins, +0.94R mean, t 7.4; frozen exit 40.1% wins, +1.04R.
- Last week 2026-12-14 to 12-18, all four markets (run 50508626711): 14 trades, 8 wins, +2.3R (US100 -1.7, US500 +5.6, US30 +0.4, gold -1.9).

## Forex search (2026-12-19), [Experimental], +9 trials (cumulative ICT 126)

Round 1 (`configs/ict/winrate_fx.json`, run 50516987514): four exits on EURUSD/GBPUSD/USDJPY/AUDUSD; none positive with t >= 2 on every pair in 2018-2022. Round 2 (`configs/ict/ict_filters_fx.json`, run 50518961089): EURUSD/GBPUSD with the halfway exit; forex kill zones adopted, SMT / daily bias / min-risk not. Result card: `research/ICT/14_ICT_FOREX/strategy.md`. Nov-Dec 2026 replay: 17 trades, 59% wins, +0.66R. HistData FX timestamps verified as New York time with DST (08:30 spike and 17:00 rollover in both seasons).

US30 leg of the Index and Gold Strategy switched to DIA (US hours only) at the user's request after YM=F lost in the Nov-Dec check.

## Forex round 3 (2026-12-19), +8 trials (cumulative ICT 134)

User rejected card 14. Session-range grid (`configs/ict/fx_grid.json`, run 50546309786) chose LN2_rr1.5_half on EURUSD/GBPUSD: 2023-2026 pooled 393 trades, 60.6% wins, +0.42R mean (card 14: +0.27R). Nov-Dec 2026 replay: 8 trades, 2 wins, -4.75R; last week no trades. Card 15.

## Forex rounds 4-6 (2026-12-19/20), cumulative ICT trials 169

- Round 4 learn-from-losses (run 50549295654): no rule adopted; losing pairs lose on tight stops.
- Round 5 5-minute HistData grid (run 50550536715): chose HR_rr1.5_base, strong on HistData, but the Twelve Data replay lost (15 trades, -4.3R) and a HistData November check gave 0 trades where Twelve Data gave 5: the feeds disagree. Card 16 kept as a record, not for use.
- Round 6 same grid on Twelve Data 5-minute (run 50560185111): chose LN2_rr1.5_base on GBPUSD/USDJPY; read-once 2024-06..2026-11: 84 trades, 66.7% wins, +1.13R, t 5.2. Replay Nov-Dec 2026: 4 trades, +2.2R. Card 17.

## Forex round 7 on FXCM (2026-12-20), +8 trials (cumulative ICT 177)

FXCM public bid/ask 1-minute candles found and wired (`arbbot/ict/fxcm.py`). Frequency rule (>= 100 trades a year). Chosen HR+LN2_disp1.0_half: read-once 2024-06..2026-11 544 trades, 69.1% wins, +0.57R, t 9.3. Nov 2 - Dec 11 replay: 24 trades, 14 wins, +1.5R. Card 18. Last week (Dec 14-18) pending: FXCM not yet published, Twelve Data credits exhausted.

## Index scalping grid (2026-12-21)

24 pre-registered candidates (Q15, OR and Q30 windows × RR 1.0/1.5 × displacement 1.0/1.5 × base/half exits), one-minute HistData bars for US100 and US500. Cumulative ICT trials: 201. Chosen: Q15_rr1.5_disp1.0_half. Read-once 2024-06 to 2026-11: 321 trades, 66.7% win rate, +0.42R mean, t 5.0. Card 19.

## Index scalping grid 2 (2026-12-21)

18 pre-registered candidates (Q15F, Q15X and Q30 windows × RR 2.0/2.5/3.0 × displacement 0.75/1.0, full position to target). Selection rules: at least 4 trades a week, average win at least 1.5 × average loss, no win-rate floor. Cumulative ICT trials: 219. Only Q30_rr2.0_disp0.75_base had both markets eligible. Read-once 2024-06 to 2026-11: 1,184 trades, 45.7% win rate, +0.60R mean, t 8.78. Card 20.

One finding: a 0.012-point stop on 2024-02-19 cost −84R. The engine has no minimum-stop rule.

## Index scalping grid 3 (2026-12-21)

12 pre-registered candidates: card 20's Q30 setup × displacement 0.75/1.0 × exit (base, tp1r, half) × minimum stop (none, 3 spreads). Selection rules: win rate ≥ 55%, payoff ≥ 1.0, at least 4 trades a week. Cumulative ICT trials: 231. Chosen: Q30_rr2.0_disp0.75_half_risk3, with 2,058 trades over five years, 61.5% win rate, +0.55R mean, 56 of 60 months positive. Card 21. The recent period had already been seen in grid 2 for the same entries, so it is not clean.
