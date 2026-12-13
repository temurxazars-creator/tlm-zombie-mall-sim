# dilution_B400_v6_s0-29

runs: 120; job files: 10; missing jobs: 0

Layout check: LAYOUT IDENTICAL TO LOCAL

| job | runs | sum wall s | max wall s |
|---|---|---|---|
| h1000_B_fast_s0-9 | 10 | 1984 | 340.1 |
| h1000_B_fast_s10-19 | 10 | 2002 | 341.8 |
| h1000_B_fast_s20-29 | 10 | 2217 | 331.5 |
| h1000_B_slow_s0-9 | 10 | 4122 | 488.2 |
| h1000_B_slow_s10-19 | 10 | 4084 | 466.6 |
| h1000_B_slow_s20-29 | 10 | 3171 | 373.1 |
| h300_B_fast_s0-14 | 15 | 715 | 84.2 |
| h300_B_fast_s15-29 | 15 | 836 | 84.2 |
| h300_B_slow_s0-14 | 15 | 1047 | 87.6 |
| h300_B_slow_s15-29 | 15 | 1339 | 115.9 |

```
results/dilution_B400_v6_s0-29/all.json: 120 runs
cell = median [min-max] over seeds; N people = 460
horde world zombie  n        survivors     survived_awa     never_alerte     escaped_clea     hidden_clean     escaped_bitt            bites           turned      zombies_now      zombies_out     zombies_kill          injured         besieged     stores_close     stores_breac      max_density         horde_in            t_end
  300 B     fast   30    374 [320-423]    374 [320-423]          0 [0-2]    374 [320-423]          0 [0-0]      52 [20-105]      86 [37-140]       24 [12-44]     182 [95-278]     145 [64-227]          0 [0-0]          0 [0-6]          0 [0-0]          0 [0-0]          0 [0-0]   6.78 [6.2-8.6]    300 [300-300]   6263 [3235-10800]
  300 B     slow   30    416 [335-453]    414 [330-448]         7 [1-17]    414 [330-448]          0 [0-1]        12 [0-41]       44 [7-125]        22 [5-87]    294 [207-362]       34 [0-110]          0 [0-0]          0 [0-8]          0 [0-0]          0 [0-0]          0 [0-0]   5.67 [4.7-7.2]    300 [300-300]  10800 [10800-10800]
 1000 B     fast   30    344 [283-408]    343 [283-407]          0 [0-2]    344 [283-408]          0 [0-0]       48 [22-81]     116 [52-177]      67 [18-101]    692 [232-987]     387 [80-788]          0 [0-0]         2 [0-10]          0 [0-0]          0 [0-0]          0 [0-0]   8.80 [7.7-10.5]   1000 [1000-1000]   8914 [4992-10800]
 1000 B     slow   30    425 [360-447]    418 [358-443]         4 [1-11]    418 [357-443]          0 [0-1]         6 [1-33]      35 [13-100]        30 [6-95]    954 [765-1036]       90 [8-294]          0 [0-0]         0 [0-14]          0 [0-0]          0 [0-0]          0 [0-0]   5.93 [5.4-7.5]   1000 [1000-1000]  10800 [10800-10800]

named people: how many runs (of n) each ended in each state; b = ever bitten
(300, 'B', 'fast'):
   Runner: escaped 17, escaped+b 10, zombie+b 3
   Hider: escaped 16, zombie+b 9, escaped+b 4, zombie_out+b 1
   Follower: escaped 28, escaped+b 1, zombie+b 1
   Fighter: escaped 30
   Worker: escaped 29, zombie+b 1
   Watcher: escaped 18, escaped+b 8, zombie+b 4
   Regular: escaped 30
   Headphones: escaped 25, escaped+b 3, zombie+b 2
(300, 'B', 'slow'):
   Runner: escaped 22, zombie+b 5, escaped+b 3
   Hider: escaped 15, hidden 12, zombie+b 2, escaped+b 1
   Follower: escaped 30
   Fighter: escaped 30
   Worker: escaped 30
   Watcher: escaped 22, escaped+b 5, zombie+b 2, zombie_out+b 1
   Regular: escaped 30
   Headphones: unaware 16, escaped 14
(1000, 'B', 'fast'):
   Runner: zombie+b 15, escaped 8, escaped+b 6, zombie_out+b 1
   Hider: zombie+b 14, escaped 9, escaped+b 5, injured+b 2
   Follower: escaped 26, escaped+b 2, zombie+b 2
   Fighter: escaped 30
   Worker: escaped 30
   Watcher: escaped 11, escaped+b 10, zombie+b 9
   Regular: escaped 30
   Headphones: escaped 26, escaped+b 3, zombie+b 1
(1000, 'B', 'slow'):
   Runner: escaped 17, zombie+b 11, zombie_out+b 1, escaped+b 1
   Hider: escaped 11, hidden 10, zombie+b 7, run+b 1, escaped+b 1
   Follower: escaped 30
   Fighter: escaped 30
   Worker: escaped 30
   Watcher: escaped 25, zombie+b 3, zombie_out+b 2
   Regular: escaped 30
   Headphones: escaped 16, unaware 12, escaped+b 1, run+b 1

```
