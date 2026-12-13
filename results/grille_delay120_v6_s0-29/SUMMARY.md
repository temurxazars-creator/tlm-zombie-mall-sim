# grille_delay120_v6_s0-29

runs: 240; job files: 20; missing jobs: 0

Layout check: LAYOUT IDENTICAL TO LOCAL

| job | runs | sum wall s | max wall s |
|---|---|---|---|
| h1000_A_fast_s0-9 | 10 | 4389 | 658.7 |
| h1000_A_fast_s10-19 | 10 | 3969 | 515.6 |
| h1000_A_fast_s20-29 | 10 | 2706 | 373.2 |
| h1000_A_slow_s0-9 | 10 | 4036 | 488.1 |
| h1000_A_slow_s10-19 | 10 | 6824 | 819.0 |
| h1000_A_slow_s20-29 | 10 | 6880 | 804.9 |
| h1000_C_fast_s0-9 | 10 | 2352 | 402.1 |
| h1000_C_fast_s10-19 | 10 | 4129 | 539.2 |
| h1000_C_fast_s20-29 | 10 | 3084 | 447.0 |
| h1000_C_slow_s0-9 | 10 | 6490 | 831.5 |
| h1000_C_slow_s10-19 | 10 | 5228 | 599.9 |
| h1000_C_slow_s20-29 | 10 | 3950 | 476.9 |
| h300_A_fast_s0-14 | 15 | 3366 | 278.6 |
| h300_A_fast_s15-29 | 15 | 3298 | 284.5 |
| h300_A_slow_s0-14 | 15 | 3543 | 283.4 |
| h300_A_slow_s15-29 | 15 | 3355 | 274.7 |
| h300_C_fast_s0-14 | 15 | 1432 | 156.1 |
| h300_C_fast_s15-29 | 15 | 2307 | 208.6 |
| h300_C_slow_s0-14 | 15 | 2588 | 270.0 |
| h300_C_slow_s15-29 | 15 | 3684 | 354.7 |

```
results/grille_delay120_v6_s0-29/all.json: 240 runs
cell = median [min-max] over seeds; N people = 860
horde world zombie  n        survivors     survived_awa     never_alerte     escaped_clea     hidden_clean     escaped_bitt            bites           turned      zombies_now      zombies_out     zombies_kill          injured         besieged     stores_close     stores_breac      max_density         horde_in            t_end
  300 A     fast   30    794 [745-816]    793 [745-813]          1 [0-4]      54 [19-137]    737 [649-791]       38 [11-62]      66 [44-115]       28 [19-64]     100 [43-229]     196 [73-257]       32 [12-91]          0 [0-1]    704 [509-791]       38 [36-40]          1 [0-3]   6.58 [6.3-7.8]    300 [300-300]  10800 [10800-10800]
  300 A     slow   30    828 [798-849]    824 [750-848]         2 [0-51]        21 [2-64]    806 [735-839]         9 [1-15]       32 [11-62]        22 [6-47]     204 [70-289]     102 [21-247]         8 [0-84]          0 [0-0]    472 [232-800]       38 [36-40]          0 [0-3]   4.99 [4.6-5.4]    300 [300-300]  10800 [10800-10800]
  300 C     fast   30    656 [607-828]    654 [607-828]          1 [0-5]    342 [271-496]    324 [274-361]     118 [16-163]     204 [32-253]      64 [16-141]     138 [50-237]    200 [166-266]        14 [0-76]         0 [0-87]    318 [209-361]       39 [36-40]          1 [0-3]   6.78 [6.1-10.4]    300 [300-300]  10800 [10800-10800]
  300 C     slow   30    699 [620-842]    696 [619-840]          1 [0-5]    372 [288-508]    332 [296-358]        38 [5-73]     161 [18-238]     122 [13-217]    306 [175-445]      90 [13-226]         0 [0-52]       30 [0-158]     222 [48-330]       40 [38-40]          0 [0-1]   7.39 [5.4-8.6]    300 [300-300]  10800 [10800-10800]
 1000 A     fast   30    773 [722-821]    772 [721-821]          1 [0-3]      40 [10-106]    724 [679-779]        24 [9-56]      87 [39-138]      65 [25-107]    462 [144-938]     554 [95-864]       52 [9-149]          2 [0-8]    717 [475-778]       38 [36-40]          2 [0-5]   8.60 [6.8-11.5]   1000 [1000-1000]  10800 [10800-10800]
 1000 A     slow   30    819 [772-842]    814 [770-842]         1 [0-66]        16 [7-31]    804 [746-828]         4 [1-16]       41 [18-88]       35 [14-77]    789 [554-1009]     189 [11-481]       20 [0-220]          0 [0-0]    659 [373-825]       39 [37-40]          0 [0-3]   5.49 [5.0-6.2]   1000 [1000-1000]  10800 [10800-10800]
 1000 C     fast   30    628 [576-706]    628 [572-703]          1 [0-4]    306 [226-384]    331 [283-368]     105 [45-157]    232 [154-284]     132 [63-191]    540 [237-801]    586 [334-859]        17 [0-69]         3 [0-67]    328 [282-368]       39 [36-40]          1 [0-3]   8.81 [7.7-10.3]   1000 [1000-1000]  10800 [10800-10800]
 1000 C     slow   30    594 [562-669]    594 [560-669]          1 [0-5]    264 [239-330]    333 [290-361]        12 [2-27]    266 [191-298]    252 [171-291]   1049 [737-1225]     195 [41-509]        2 [0-140]         0 [0-97]    270 [220-352]       40 [38-40]          0 [0-2]   6.04 [5.5-7.9]   1000 [1000-1000]  10800 [10800-10800]

named people: how many runs (of n) each ended in each state; b = ever bitten
(300, 'A', 'fast'):
   Runner: escaped+b 13, escaped 7, zombie+b 6, zombie_out+b 3, dead+b 1
   Hider: hidden 24, escaped 5, escaped+b 1
   Follower: hidden 28, escaped 2
   Fighter: escaped 29, hidden 1
   Worker: escaped 27, hidden 3
   Watcher: escaped+b 12, escaped 7, zombie+b 5, zombie_out+b 4, dead+b 2
   Regular: hidden 18, escaped 11, dead+b 1
   Headphones: hidden 20, escaped 9, zombie+b 1
(300, 'A', 'slow'):
   Runner: zombie+b 14, escaped 10, escaped+b 4, zombie_out+b 2
   Hider: hidden 24, escaped 2, zombie+b 2, escaped+b 2
   Follower: hidden 29, zombie+b 1
   Fighter: escaped 28, zombie+b 2
   Worker: escaped 22, hidden 8
   Watcher: escaped 17, escaped+b 4, zombie+b 4, zombie_out+b 3, dead+b 1, hidden 1
   Regular: hidden 23, escaped 7
   Headphones: hidden 30
(300, 'C', 'fast'):
   Runner: escaped 16, escaped+b 9, zombie+b 4, dead+b 1
   Hider: hidden 29, zombie+b 1
   Follower: escaped 13, hidden 12, escaped+b 4, zombie+b 1
   Fighter: escaped 29, zombie+b 1
   Worker: escaped 29, escaped+b 1
   Watcher: escaped 14, escaped+b 9, zombie+b 6, zombie_out+b 1
   Regular: escaped 30
   Headphones: hidden 30
(300, 'C', 'slow'):
   Runner: zombie+b 12, escaped 10, escaped+b 4, zombie_out+b 3, hidden 1
   Hider: hidden 29, zombie+b 1
   Follower: escaped 16, hidden 10, zombie+b 3, zombie_out+b 1
   Fighter: escaped 30
   Worker: escaped 30
   Watcher: escaped 15, zombie+b 11, escaped+b 4
   Regular: escaped 29, hidden 1
   Headphones: hidden 30
(1000, 'A', 'fast'):
   Runner: escaped+b 12, zombie+b 11, escaped 5, dead+b 1, zombie_out+b 1
   Hider: hidden 21, zombie+b 3, escaped 3, dead+b 1, escaped+b 1, zombie_out+b 1
   Follower: hidden 27, escaped 1, escaped+b 1, zombie+b 1
   Fighter: escaped 27, zombie+b 2, escaped+b 1
   Worker: escaped 24, hidden 5, zombie_out+b 1
   Watcher: zombie+b 18, escaped+b 5, escaped 3, dead+b 3, hidden 1
   Regular: hidden 24, escaped 6
   Headphones: hidden 21, escaped 9
(1000, 'A', 'slow'):
   Runner: escaped 15, zombie+b 14, zombie_out+b 1
   Hider: hidden 29, dead+b 1
   Follower: hidden 29, zombie+b 1
   Fighter: escaped 22, hidden 4, zombie+b 3, escaped+b 1
   Worker: escaped 20, hidden 9, zombie+b 1
   Watcher: escaped 14, zombie+b 13, zombie_out+b 2, dead+b 1
   Regular: hidden 19, escaped 10, zombie+b 1
   Headphones: hidden 29, unaware 1
(1000, 'C', 'fast'):
   Runner: escaped+b 11, zombie+b 9, escaped 5, zombie_out+b 4, hidden 1
   Hider: hidden 27, zombie+b 2, dead+b 1
   Follower: escaped 15, hidden 8, escaped+b 3, zombie+b 3, zombie_out+b 1
   Fighter: escaped 29, escaped+b 1
   Worker: escaped 29, hidden 1
   Watcher: zombie+b 14, escaped+b 12, escaped 3, zombie_out+b 1
   Regular: escaped 29, hidden 1
   Headphones: hidden 28, escaped 2
(1000, 'C', 'slow'):
   Runner: zombie+b 23, zombie_out+b 5, escaped+b 1, escaped 1
   Hider: hidden 28, zombie+b 2
   Follower: escaped 12, hidden 9, zombie+b 9
   Fighter: escaped 30
   Worker: escaped 30
   Watcher: zombie+b 26, escaped+b 2, zombie_out+b 2
   Regular: escaped 30
   Headphones: hidden 29, zombie+b 1

```
