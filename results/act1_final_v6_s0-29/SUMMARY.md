# act1_final_v6_s0-29

runs: 180; job files: 6; missing jobs: 0

Layout check: LAYOUT IDENTICAL TO LOCAL

| job | runs | sum wall s | max wall s |
|---|---|---|---|
| h0_A_fast_s0-29 | 30 | 4549 | 175.8 |
| h0_A_slow_s0-29 | 30 | 4375 | 166.5 |
| h0_B_fast_s0-29 | 30 | 500 | 28.0 |
| h0_B_slow_s0-29 | 30 | 352 | 20.6 |
| h0_C_fast_s0-29 | 30 | 1097 | 47.8 |
| h0_C_slow_s0-29 | 30 | 2101 | 82.4 |

```
results/act1_final_v6_s0-29/all.json: 180 runs
cell = median [min-max] over seeds; N people = 860
horde world zombie  n        survivors     survived_awa     never_alerte     escaped_clea     hidden_clean     escaped_bitt            bites           turned      zombies_now      zombies_out     zombies_kill          injured         besieged     stores_close     stores_breac      max_density         horde_in            t_end
    0 A     fast   30    858 [852-860]    577 [366-848]      282 [6-493]       41 [21-86]    556 [358-804]          1 [0-6]          2 [0-8]          1 [0-5]          0 [0-1]          0 [0-1]          2 [0-6]          0 [0-0]         0 [0-56]       24 [15-39]          0 [0-1]   3.32 [2.9-4.9]          0 [0-0]  10800 [10800-10800]
    0 A     slow   30    860 [851-860]    616 [469-803]     242 [54-386]       27 [12-61]    600 [466-774]          0 [0-2]          0 [0-9]          0 [0-8]          1 [0-3]          0 [0-0]          0 [0-7]          0 [0-0]       18 [0-190]       25 [21-33]          0 [0-0]   3.22 [2.7-4.9]          0 [0-0]  10800 [10800-10800]
    0 B     fast   30    858 [854-860]    844 [831-854]        12 [4-27]    846 [833-856]          1 [0-1]          2 [0-6]          2 [0-6]          0 [0-1]          1 [0-2]          0 [0-2]          0 [0-0]          0 [0-0]          0 [0-0]          0 [0-0]          0 [0-0]   3.59 [3.1-4.4]          0 [0-0]  10800 [10800-10800]
    0 B     slow   30    860 [859-860]    843 [832-850]        17 [8-26]    845 [834-852]          1 [0-1]          0 [0-1]          0 [0-1]          0 [0-0]          1 [1-1]          0 [0-0]          0 [0-0]          0 [0-0]          0 [0-0]          0 [0-0]          0 [0-0]   3.45 [3.0-4.0]          0 [0-0]  10800 [10800-10800]
    0 C     fast   30    856 [851-859]    849 [839-854]         6 [2-12]    400 [374-436]    454 [420-482]          2 [0-5]          4 [1-9]          1 [0-5]          1 [0-2]          0 [0-1]          0 [0-6]          0 [0-0]         8 [0-58]       40 [37-40]          0 [0-1]   3.06 [2.7-3.7]          0 [0-0]  10800 [10800-10800]
    0 C     slow   30    857 [854-859]    849 [842-854]         8 [2-16]    396 [362-423]    458 [429-494]          2 [1-4]          3 [1-6]          1 [0-4]          1 [0-4]          0 [0-0]          0 [0-3]          0 [0-0]        26 [0-86]       39 [36-40]          0 [0-1]   3.05 [2.7-5.2]          0 [0-0]  10800 [10800-10800]

named people: how many runs (of n) each ended in each state; b = ever bitten
(0, 'A', 'fast'):
   Runner: escaped 24, unaware 6
   Hider: hidden 26, unaware 2, escaped 1, dead+b 1
   Follower: hidden 28, escaped 2
   Fighter: escaped 26, hidden 4
   Worker: escaped 19, unaware 7, hidden 4
   Watcher: escaped 27, unaware 3
   Regular: hidden 13, unaware 9, escaped 8
   Headphones: unaware 24, hidden 6
(0, 'A', 'slow'):
   Runner: escaped 27, unaware 3
   Hider: hidden 28, escaped 1, unaware 1
   Follower: hidden 30
   Fighter: escaped 20, hidden 10
   Worker: escaped 16, hidden 10, staff_go 3, zombie+b 1
   Watcher: escaped 26, unaware 3, hidden 1
   Regular: hidden 20, escaped 7, unaware 3
   Headphones: unaware 22, hidden 7, escaped 1
(0, 'B', 'fast'):
   Runner: escaped 30
   Hider: hidden 22, escaped 8
   Follower: escaped 29, escaped+b 1
   Fighter: escaped 30
   Worker: escaped 30
   Watcher: escaped 30
   Regular: escaped 30
   Headphones: unaware 24, escaped 3, escaped+b 3
(0, 'B', 'slow'):
   Runner: escaped 30
   Hider: hidden 28, escaped 2
   Follower: escaped 30
   Fighter: escaped 30
   Worker: escaped 30
   Watcher: escaped 30
   Regular: escaped 30
   Headphones: unaware 29, escaped 1
(0, 'C', 'fast'):
   Runner: escaped 29, zombie+b 1
   Hider: hidden 27, escaped 2, hidden+b 1
   Follower: escaped 18, hidden 10, escaped+b 2
   Fighter: escaped 29, hidden 1
   Worker: escaped 27, hidden 3
   Watcher: escaped 30
   Regular: escaped 23, hidden 7
   Headphones: hidden 29, escaped 1
(0, 'C', 'slow'):
   Runner: escaped 30
   Hider: hidden 28, zombie+b 1, escaped 1
   Follower: hidden 16, escaped 14
   Fighter: escaped 29, hidden 1
   Worker: escaped 26, hidden 4
   Watcher: escaped 30
   Regular: escaped 24, hidden 6
   Headphones: hidden 30

```
