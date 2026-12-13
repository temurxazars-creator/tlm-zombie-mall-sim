# anchors_open_C_v6_s0-29

runs: 120; job files: 10; missing jobs: 0

Layout check: LAYOUT IDENTICAL TO LOCAL

| job | runs | sum wall s | max wall s |
|---|---|---|---|
| h1000_C_fast_s0-9 | 10 | 3473 | 476.7 |
| h1000_C_fast_s10-19 | 10 | 2622 | 364.5 |
| h1000_C_fast_s20-29 | 10 | 2973 | 490.1 |
| h1000_C_slow_s0-9 | 10 | 5528 | 639.9 |
| h1000_C_slow_s10-19 | 10 | 5482 | 631.9 |
| h1000_C_slow_s20-29 | 10 | 4316 | 513.7 |
| h300_C_fast_s0-14 | 15 | 878 | 88.1 |
| h300_C_fast_s15-29 | 15 | 1270 | 122.9 |
| h300_C_slow_s0-14 | 15 | 2728 | 226.6 |
| h300_C_slow_s15-29 | 15 | 1900 | 167.0 |

```
results/anchors_open_C_v6_s0-29/all.json: 120 runs
cell = median [min-max] over seeds; N people = 860
horde world zombie  n        survivors     survived_awa     never_alerte     escaped_clea     hidden_clean     escaped_bitt            bites           turned      zombies_now      zombies_out     zombies_kill          injured         besieged     stores_close     stores_breac      max_density         horde_in            t_end
  300 C     fast   30    753 [681-814]    751 [680-814]          1 [0-5]    474 [399-544]    278 [229-305]      76 [27-115]     107 [46-179]       32 [19-63]     136 [64-174]    186 [128-241]        14 [0-43]          0 [0-4]     179 [74-268]       35 [32-36]         8 [4-10]   6.54 [6.1-7.8]    300 [300-300]  10800 [10800-10800]
  300 C     slow   30    835 [754-850]    829 [744-847]         6 [1-12]    477 [354-522]    346 [297-414]         7 [2-49]      25 [10-106]        15 [7-60]     248 [90-316]      59 [10-270]         0 [0-54]         0 [0-19]     216 [87-295]       36 [34-36]          0 [0-1]   5.67 [5.2-8.2]    300 [300-300]  10800 [10800-10800]
 1000 C     fast   30    738 [664-768]    736 [663-767]          1 [0-4]    453 [366-495]    278 [239-310]      58 [31-125]     122 [92-196]      66 [36-121]    579 [303-900]    466 [162-753]        17 [0-53]         2 [0-38]    271 [153-310]       35 [33-36]         8 [7-10]   8.83 [8.0-10.1]   1000 [1000-1000]  10800 [10800-10800]
 1000 C     slow   30    832 [736-850]    826 [734-844]         4 [1-14]    502 [410-561]    316 [261-364]         6 [1-22]      28 [10-124]       22 [8-105]    956 [664-1054]       50 [0-360]         1 [0-68]         0 [0-19]    278 [206-309]       36 [34-36]          0 [0-2]   5.73 [5.0-7.7]   1000 [1000-1000]  10800 [10800-10800]

named people: how many runs (of n) each ended in each state; b = ever bitten
(300, 'C', 'fast'):
   Runner: escaped 14, escaped+b 10, zombie_out+b 2, zombie+b 2, dead+b 1, hidden 1
   Hider: hidden 27, escaped 2, escaped+b 1
   Follower: escaped 19, hidden 9, escaped+b 2
   Fighter: escaped 30
   Worker: escaped 26, hidden 3, escaped+b 1
   Watcher: escaped 15, escaped+b 14, zombie+b 1
   Regular: escaped 30
   Headphones: escaped 26, escaped+b 2, zombie+b 2
(300, 'C', 'slow'):
   Runner: escaped 23, escaped+b 3, zombie+b 3, hidden 1
   Hider: hidden 28, escaped 2
   Follower: escaped 15, hidden 14, escaped+b 1
   Fighter: escaped 30
   Worker: escaped 27, hidden 3
   Watcher: escaped 29, zombie+b 1
   Regular: escaped 30
   Headphones: escaped 20, unaware 7, hidden 3
(1000, 'C', 'fast'):
   Runner: escaped 16, zombie+b 7, escaped+b 5, zombie_out+b 1, hidden 1
   Hider: hidden 28, escaped 2
   Follower: escaped 18, hidden 11, zombie+b 1
   Fighter: escaped 30
   Worker: escaped 30
   Watcher: escaped 14, zombie+b 11, escaped+b 4, zombie_out+b 1
   Regular: escaped 30
   Headphones: escaped 28, escaped+b 2
(1000, 'C', 'slow'):
   Runner: escaped 22, zombie+b 7, escaped+b 1
   Hider: hidden 26, zombie+b 2, escaped 1, dead+b 1
   Follower: escaped 17, hidden 12, dead+b 1
   Fighter: escaped 30
   Worker: escaped 27, hidden 3
   Watcher: escaped 27, zombie+b 3
   Regular: escaped 29, unaware 1
   Headphones: escaped 27, unaware 3

```
