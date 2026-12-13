# shoppers400_v6_s0-29

runs: 360; job files: 18; missing jobs: 0

Layout check: LAYOUT IDENTICAL TO LOCAL

| job | runs | sum wall s | max wall s |
|---|---|---|---|
| h100_A_fast_s0-29 | 30 | 2143 | 107.4 |
| h100_A_slow_s0-29 | 30 | 2847 | 117.8 |
| h100_B_fast_s0-29 | 30 | 340 | 24.8 |
| h100_B_slow_s0-29 | 30 | 890 | 41.7 |
| h100_C_fast_s0-29 | 30 | 1148 | 57.1 |
| h100_C_slow_s0-29 | 30 | 2169 | 113.5 |
| h300_A_fast_s0-14 | 15 | 1278 | 128.1 |
| h300_A_fast_s15-29 | 15 | 1926 | 189.9 |
| h300_A_slow_s0-14 | 15 | 2684 | 213.1 |
| h300_A_slow_s15-29 | 15 | 2520 | 205.8 |
| h300_B_fast_s0-14 | 15 | 566 | 67.6 |
| h300_B_fast_s15-29 | 15 | 480 | 50.1 |
| h300_B_slow_s0-14 | 15 | 1360 | 108.8 |
| h300_B_slow_s15-29 | 15 | 1318 | 114.3 |
| h300_C_fast_s0-14 | 15 | 1667 | 133.0 |
| h300_C_fast_s15-29 | 15 | 1304 | 113.3 |
| h300_C_slow_s0-14 | 15 | 1642 | 148.2 |
| h300_C_slow_s15-29 | 15 | 1319 | 114.6 |

```
results/shoppers400_v6_s0-29/all.json: 360 runs
cell = median [min-max] over seeds; N people = 460
horde world zombie  n        survivors     survived_awa     never_alerte     escaped_clea     hidden_clean     escaped_bitt            bites           turned      zombies_now      zombies_out     zombies_kill          injured         besieged     stores_close     stores_breac      max_density         horde_in            t_end
  100 A     fast   30    425 [391-433]    425 [390-432]          0 [0-5]       56 [24-95]    366 [316-401]        18 [6-38]       35 [27-69]        16 [9-33]        26 [6-89]       56 [14-78]       28 [12-77]          0 [0-0]     210 [16-383]       38 [33-40]          2 [0-4]   5.94 [5.7-6.5]    100 [100-100]  10800 [10800-10800]
  100 A     slow   30    440 [418-453]    432 [387-448]         4 [0-47]       22 [11-46]    408 [377-431]         6 [2-16]        20 [7-42]        13 [3-28]       68 [33-97]       35 [10-66]         6 [1-37]          0 [0-0]     244 [67-335]       37 [33-39]          0 [0-2]   4.40 [4.1-5.1]    100 [100-100]  10800 [10800-10800]
  100 B     fast   30    435 [402-448]    434 [401-446]          0 [0-2]    435 [402-446]          0 [0-0]        21 [8-45]       25 [12-58]         6 [3-13]       63 [39-87]       44 [20-72]          0 [0-0]          0 [0-0]          0 [0-0]          0 [0-0]          0 [0-0]   6.02 [5.5-6.5]    100 [100-100]   5647 [2597-10800]
  100 B     slow   30    426 [337-458]    420 [325-456]         7 [1-13]    420 [325-456]          0 [0-1]        24 [0-92]       34 [2-123]        11 [2-52]      96 [50-140]        17 [0-75]          0 [0-0]         0 [0-18]          0 [0-0]          0 [0-0]          0 [0-0]   5.78 [4.9-8.0]    100 [100-100]  10800 [10156-10800]
  100 C     fast   30    414 [339-446]    412 [339-446]          0 [0-3]     174 [80-211]    242 [202-266]       32 [11-81]      46 [14-121]        14 [3-40]        33 [7-94]       54 [16-88]        14 [0-60]          0 [0-0]     182 [41-255]       38 [35-40]          1 [0-3]   5.97 [5.5-6.6]    100 [100-100]  10800 [10800-10800]
  100 C     slow   30    432 [368-451]    428 [366-451]          2 [0-7]    170 [108-202]    250 [230-275]        12 [1-52]        28 [9-92]        16 [6-55]      84 [16-142]        28 [0-90]         2 [0-57]         0 [0-45]     146 [18-213]       39 [37-40]          0 [0-3]   5.61 [4.5-7.2]    100 [100-100]  10800 [10800-10800]
  300 A     fast   30    412 [365-431]    411 [365-431]          0 [0-2]       34 [17-91]    378 [322-400]        17 [7-41]       48 [29-95]       32 [17-63]     140 [15-279]     135 [20-253]       42 [7-149]          0 [0-3]     354 [99-400]       38 [33-40]          1 [0-4]   6.69 [6.1-8.1]    300 [300-300]  10800 [10800-10800]
  300 A     slow   30    438 [409-450]    432 [401-449]         2 [0-25]        16 [2-51]    416 [367-435]         4 [2-12]       22 [10-51]        16 [6-39]    214 [135-299]       82 [3-169]       12 [0-115]          0 [0-0]    290 [158-414]       38 [35-40]          0 [0-2]   4.94 [4.5-5.8]    300 [300-300]  10800 [10800-10800]
  300 B     fast   30    374 [320-423]    374 [320-423]          0 [0-2]    374 [320-423]          0 [0-0]      52 [20-105]      86 [37-140]       24 [12-44]     182 [95-278]     145 [64-227]          0 [0-0]          0 [0-6]          0 [0-0]          0 [0-0]          0 [0-0]   6.78 [6.2-8.6]    300 [300-300]   6263 [3235-10800]
  300 B     slow   30    416 [335-453]    414 [330-448]         7 [1-17]    414 [330-448]          0 [0-1]        12 [0-41]       44 [7-125]        22 [5-87]    294 [207-362]       34 [0-110]          0 [0-0]          0 [0-8]          0 [0-0]          0 [0-0]          0 [0-0]   5.67 [4.7-7.2]    300 [300-300]  10800 [10800-10800]
  300 C     fast   30    342 [285-387]    341 [285-387]          0 [0-2]      94 [58-161]    244 [221-279]      76 [49-123]     118 [73-175]       44 [21-58]     138 [63-204]    170 [115-239]        37 [0-73]          0 [0-7]    240 [199-267]       38 [36-40]          1 [0-5]   6.71 [6.2-8.7]    300 [300-300]  10800 [10800-10800]
  300 C     slow   30    382 [315-447]    380 [314-445]          1 [0-5]     134 [63-194]    252 [228-276]        23 [2-56]      78 [13-145]       42 [9-116]    234 [155-334]       79 [0-228]        6 [0-110]         0 [0-37]     176 [58-252]       39 [37-40]          0 [0-4]   5.64 [5.1-8.2]    300 [300-300]  10800 [10800-10800]

named people: how many runs (of n) each ended in each state; b = ever bitten
(100, 'A', 'fast'):
   Runner: escaped 19, escaped+b 8, zombie+b 1, dead+b 1, zombie_out+b 1
   Hider: hidden 22, escaped 4, dead+b 2, zombie+b 1, escaped+b 1
   Follower: hidden 27, escaped 3
   Fighter: escaped 28, hidden 2
   Worker: escaped 28, hidden 2
   Watcher: escaped 18, escaped+b 8, dead+b 2, zombie+b 1, zombie_out+b 1
   Regular: hidden 17, escaped 12, dead+b 1
   Headphones: hidden 27, escaped 3
(100, 'A', 'slow'):
   Runner: escaped 18, zombie+b 7, zombie_out+b 2, escaped+b 2, dead+b 1
   Hider: hidden 25, escaped 4, dead+b 1
   Follower: hidden 27, zombie+b 1, escaped+b 1, dead+b 1
   Fighter: escaped 25, hidden 4, escaped+b 1
   Worker: escaped 20, hidden 10
   Watcher: escaped 22, zombie+b 6, escaped+b 2
   Regular: hidden 21, escaped 8, unaware 1
   Headphones: hidden 29, unaware 1
(100, 'B', 'fast'):
   Runner: escaped 23, escaped+b 6, zombie+b 1
   Hider: escaped 15, escaped+b 9, zombie+b 6
   Follower: escaped 30
   Fighter: escaped 30
   Worker: escaped 30
   Watcher: escaped 18, escaped+b 8, zombie+b 4
   Regular: escaped 30
   Headphones: escaped 28, escaped+b 1, unaware 1
(100, 'B', 'slow'):
   Runner: escaped 20, escaped+b 6, zombie+b 3, zombie_out+b 1
   Hider: hidden 12, escaped 11, zombie+b 5, run+b 1, run 1
   Follower: escaped 29, zombie+b 1
   Fighter: escaped 30
   Worker: escaped 30
   Watcher: escaped 21, escaped+b 5, zombie+b 4
   Regular: escaped 30
   Headphones: unaware 17, escaped 13
(100, 'C', 'fast'):
   Runner: escaped 19, escaped+b 11
   Hider: hidden 27, escaped 3
   Follower: hidden 14, escaped 12, escaped+b 3, zombie+b 1
   Fighter: escaped 29, escaped+b 1
   Worker: escaped 27, hidden 3
   Watcher: escaped 18, escaped+b 9, zombie_out+b 1, dead+b 1, zombie+b 1
   Regular: escaped 22, hidden 8
   Headphones: hidden 28, escaped 2
(100, 'C', 'slow'):
   Runner: escaped 13, escaped+b 9, zombie+b 7, dead+b 1
   Hider: hidden 27, escaped 2, dead+b 1
   Follower: escaped 15, hidden 12, zombie+b 2, run 1
   Fighter: escaped 27, escaped+b 2, hidden 1
   Worker: escaped 27, hidden 2, zombie+b 1
   Watcher: escaped 24, escaped+b 4, zombie+b 2
   Regular: escaped 21, hidden 9
   Headphones: hidden 30
(300, 'A', 'fast'):
   Runner: escaped 12, escaped+b 10, zombie+b 7, dead+b 1
   Hider: hidden 18, escaped 7, escaped+b 3, zombie+b 1, dead+b 1
   Follower: hidden 26, escaped 2, zombie+b 1, escaped+b 1
   Fighter: escaped 26, hidden 3, escaped+b 1
   Worker: escaped 19, hidden 11
   Watcher: zombie+b 16, escaped+b 6, escaped 6, dead+b 2
   Regular: hidden 18, escaped 12
   Headphones: hidden 22, escaped 8
(300, 'A', 'slow'):
   Runner: escaped 15, zombie+b 11, zombie_out+b 2, escaped+b 2
   Hider: hidden 23, escaped 3, dead+b 2, zombie+b 1, hide_go 1
   Follower: hidden 29, zombie+b 1
   Fighter: escaped 23, hidden 4, escaped+b 3
   Worker: escaped 22, hidden 8
   Watcher: escaped 21, zombie+b 5, hidden 2, zombie_out+b 1, run+b 1
   Regular: hidden 15, escaped 13, unaware 2
   Headphones: hidden 28, escaped 2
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
(300, 'C', 'fast'):
   Runner: escaped+b 16, escaped 5, zombie+b 5, dead+b 2, hidden 2
   Hider: hidden 24, escaped 4, escaped+b 2
   Follower: hidden 11, escaped+b 8, escaped 5, zombie+b 3, zombie_out+b 3
   Fighter: escaped 27, escaped+b 2, hidden 1
   Worker: escaped 27, hidden 2, escaped+b 1
   Watcher: escaped+b 19, escaped 6, zombie+b 3, zombie_out+b 1, dead+b 1
   Regular: escaped 22, hidden 8
   Headphones: hidden 29, dead+b 1
(300, 'C', 'slow'):
   Runner: zombie+b 11, escaped 11, escaped+b 5, zombie_out+b 1, hidden 1, run+b 1
   Hider: hidden 25, escaped 3, dead+b 1, zombie+b 1
   Follower: hidden 13, escaped 9, zombie+b 3, escaped+b 3, zombie_out+b 2
   Fighter: escaped 28, escaped+b 2
   Worker: escaped 23, hidden 4, zombie+b 2, zombie_out+b 1
   Watcher: escaped 18, zombie+b 7, zombie_out+b 3, dead+b 1, escaped+b 1
   Regular: escaped 20, hidden 10
   Headphones: hidden 30

```
