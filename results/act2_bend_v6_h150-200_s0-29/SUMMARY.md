# act2_bend_v6_h150-200_s0-29

runs: 180; job files: 12; missing jobs: 0

Layout check: LAYOUT IDENTICAL TO LOCAL

| job | runs | sum wall s | max wall s |
|---|---|---|---|
| h150_A_fast_s0-14 | 15 | 2110 | 179.0 |
| h150_A_fast_s15-29 | 15 | 2700 | 225.6 |
| h150_B_fast_s0-14 | 15 | 426 | 74.4 |
| h150_B_fast_s15-29 | 15 | 511 | 78.8 |
| h150_C_fast_s0-14 | 15 | 1513 | 126.0 |
| h150_C_fast_s15-29 | 15 | 2230 | 222.3 |
| h200_A_fast_s0-14 | 15 | 3199 | 275.0 |
| h200_A_fast_s15-29 | 15 | 2463 | 195.1 |
| h200_B_fast_s0-14 | 15 | 666 | 106.6 |
| h200_B_fast_s15-29 | 15 | 669 | 115.2 |
| h200_C_fast_s0-14 | 15 | 1525 | 176.6 |
| h200_C_fast_s15-29 | 15 | 1520 | 156.3 |

```
results/act2_bend_v6_h150-200_s0-29/all.json: 180 runs
cell = median [min-max] over seeds; N people = 860
horde world zombie  n        survivors     survived_awa     never_alerte     escaped_clea     hidden_clean     escaped_bitt            bites           turned      zombies_now      zombies_out     zombies_kill          injured         besieged     stores_close     stores_breac      max_density         horde_in            t_end
  150 A     fast   30    806 [784-825]    804 [783-823]          1 [0-3]      88 [38-154]    716 [637-766]       35 [18-52]       54 [35-76]        22 [7-33]       40 [10-93]      93 [60-132]       28 [12-80]          0 [0-0]    528 [149-753]       38 [34-40]          1 [0-3]   6.11 [5.6-6.7]    150 [150-150]  10800 [10800-10800]
  150 B     fast   30    778 [682-836]    775 [680-835]          1 [0-4]    778 [682-836]          0 [0-0]      54 [18-124]      82 [24-178]       16 [4-137]      92 [45-214]      80 [26-118]          0 [0-0]        0 [0-127]          0 [0-0]          0 [0-0]          0 [0-0]   6.16 [5.9-9.1]    150 [150-150]   5240 [2697-10800]
  150 C     fast   30    715 [590-817]    714 [588-816]          1 [0-5]    278 [158-400]    436 [391-477]     100 [21-155]     145 [43-270]      36 [12-163]      68 [21-186]      96 [52-134]        14 [0-51]        0 [0-131]    340 [119-476]       39 [36-40]          1 [0-4]   6.31 [5.8-9.8]    150 [150-150]  10800 [10800-10800]
  200 A     fast   30    800 [754-821]    800 [754-821]          1 [0-4]      68 [21-111]    730 [643-784]       33 [18-74]      60 [39-106]       25 [11-56]      53 [11-165]     122 [50-171]       31 [8-103]          0 [0-0]    617 [239-757]       38 [31-40]          1 [0-3]   6.39 [6.0-7.1]    200 [200-200]  10800 [10800-10800]
  200 B     fast   30    750 [662-836]    750 [660-835]          1 [0-3]    750 [661-836]          0 [0-0]      74 [14-138]     110 [24-198]       26 [6-154]     131 [72-256]     104 [56-152]          0 [0-0]        0 [0-126]          0 [0-0]          0 [0-0]          0 [0-0]   6.45 [6.0-11.2]    200 [200-200]   6606 [3165-10800]
  200 C     fast   30    653 [572-798]    653 [572-798]          1 [0-4]    215 [139-376]    439 [403-497]     132 [47-179]     207 [62-288]      46 [15-201]     104 [31-227]     143 [94-172]        16 [0-42]        4 [0-167]    384 [168-484]       39 [37-40]          0 [0-3]   6.73 [6.0-9.8]    200 [200-200]  10800 [10800-10800]

named people: how many runs (of n) each ended in each state; b = ever bitten
(150, 'A', 'fast'):
   Runner: escaped 19, escaped+b 8, zombie_out+b 1, zombie+b 1, dead+b 1
   Hider: hidden 24, escaped 5, dead+b 1
   Follower: hidden 28, escaped 2
   Fighter: escaped 29, hidden 1
   Worker: escaped 25, hidden 4, zombie_out+b 1
   Watcher: escaped 13, escaped+b 12, dead+b 2, zombie+b 2, zombie_out+b 1
   Regular: hidden 20, escaped 10
   Headphones: hidden 24, escaped 6
(150, 'B', 'fast'):
   Runner: escaped 25, escaped+b 3, zombie_out+b 1, zombie+b 1
   Hider: escaped 13, zombie+b 10, escaped+b 7
   Follower: escaped 29, escaped+b 1
   Fighter: escaped 30
   Worker: escaped 30
   Watcher: escaped 18, escaped+b 8, zombie+b 4
   Regular: escaped 30
   Headphones: escaped 28, unaware 1, escaped+b 1
(150, 'C', 'fast'):
   Runner: escaped 22, escaped+b 6, zombie+b 2
   Hider: hidden 27, escaped 2, zombie+b 1
   Follower: hidden 12, escaped 10, escaped+b 5, dead+b 1, zombie_out+b 1, run 1
   Fighter: escaped 27, escaped+b 2, hidden 1
   Worker: escaped 27, hidden 3
   Watcher: escaped+b 14, escaped 7, zombie+b 7, zombie_out+b 1, hidden 1
   Regular: escaped 19, hidden 11
   Headphones: hidden 30
(200, 'A', 'fast'):
   Runner: escaped 16, escaped+b 7, zombie+b 4, zombie_out+b 2, dead+b 1
   Hider: hidden 21, escaped 5, escaped+b 4
   Follower: hidden 29, escaped+b 1
   Fighter: escaped 25, escaped+b 3, hidden 2
   Worker: escaped 25, hidden 4, dead+b 1
   Watcher: escaped 14, escaped+b 9, zombie+b 3, dead+b 2, zombie_out+b 1, hidden+b 1
   Regular: hidden 22, escaped 8
   Headphones: hidden 28, escaped 1, dead+b 1
(200, 'B', 'fast'):
   Runner: escaped 26, escaped+b 3, zombie+b 1
   Hider: escaped 15, zombie+b 8, escaped+b 7
   Follower: escaped 27, escaped+b 2, zombie+b 1
   Fighter: escaped 30
   Worker: escaped 30
   Watcher: escaped 16, zombie+b 7, escaped+b 7
   Regular: escaped 30
   Headphones: escaped 27, escaped+b 3
(200, 'C', 'fast'):
   Runner: escaped+b 12, escaped 12, zombie+b 5, zombie_out+b 1
   Hider: hidden 22, escaped+b 4, escaped 4
   Follower: escaped+b 12, hidden 10, escaped 6, zombie+b 2
   Fighter: escaped 25, escaped+b 3, zombie+b 2
   Worker: escaped 24, hidden 6
   Watcher: escaped 16, escaped+b 10, zombie_out+b 2, zombie+b 2
   Regular: escaped 26, hidden 4
   Headphones: hidden 28, escaped+b 1, escaped 1

```
