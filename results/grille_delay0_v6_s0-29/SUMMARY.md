# grille_delay0_v6_s0-29

runs: 240; job files: 20; missing jobs: 0

Layout check: LAYOUT IDENTICAL TO LOCAL

| job | runs | sum wall s | max wall s |
|---|---|---|---|
| h1000_A_fast_s0-9 | 10 | 5216 | 742.7 |
| h1000_A_fast_s10-19 | 10 | 3397 | 519.6 |
| h1000_A_fast_s20-29 | 10 | 2729 | 359.8 |
| h1000_A_slow_s0-9 | 10 | 5584 | 644.8 |
| h1000_A_slow_s10-19 | 10 | 6788 | 799.9 |
| h1000_A_slow_s20-29 | 10 | 6754 | 796.5 |
| h1000_C_fast_s0-9 | 10 | 2298 | 302.7 |
| h1000_C_fast_s10-19 | 10 | 3048 | 393.5 |
| h1000_C_fast_s20-29 | 10 | 2851 | 405.5 |
| h1000_C_slow_s0-9 | 10 | 7600 | 885.7 |
| h1000_C_slow_s10-19 | 10 | 7127 | 806.2 |
| h1000_C_slow_s20-29 | 10 | 7365 | 864.0 |
| h300_A_fast_s0-14 | 15 | 2142 | 173.9 |
| h300_A_fast_s15-29 | 15 | 3290 | 283.2 |
| h300_A_slow_s0-14 | 15 | 4378 | 342.9 |
| h300_A_slow_s15-29 | 15 | 2614 | 222.1 |
| h300_C_fast_s0-14 | 15 | 3164 | 330.0 |
| h300_C_fast_s15-29 | 15 | 2359 | 198.6 |
| h300_C_slow_s0-14 | 15 | 4228 | 365.7 |
| h300_C_slow_s15-29 | 15 | 4722 | 380.6 |

```
results/grille_delay0_v6_s0-29/all.json: 240 runs
cell = median [min-max] over seeds; N people = 860
horde world zombie  n        survivors     survived_awa     never_alerte     escaped_clea     hidden_clean     escaped_bitt            bites           turned      zombies_now      zombies_out     zombies_kill          injured         besieged     stores_close     stores_breac      max_density         horde_in            t_end
  300 A     fast   30    781 [748-816]    780 [747-815]          1 [0-4]       50 [21-97]    728 [685-783]       42 [13-69]      79 [44-112]       37 [18-62]     112 [45-185]    193 [125-236]      38 [11-125]          0 [0-0]    694 [451-773]       38 [36-40]          1 [0-4]   6.51 [6.2-7.3]    300 [300-300]  10800 [10800-10800]
  300 A     slow   30    825 [790-845]    821 [775-844]         2 [0-15]        18 [7-66]    800 [710-830]         9 [3-15]       35 [15-70]        24 [8-55]     188 [50-287]     111 [30-233]       18 [0-123]          0 [0-0]    499 [258-727]       39 [36-40]          0 [0-2]   5.01 [4.6-6.1]    300 [300-300]  10800 [10800-10800]
  300 C     fast   30    613 [559-758]    611 [557-756]          1 [0-5]     124 [59-308]    490 [445-529]     157 [60-212]    247 [102-301]      81 [25-197]     144 [52-310]    213 [151-280]        20 [2-55]       12 [0-147]    471 [151-524]       39 [36-40]          1 [0-3]   7.25 [6.2-10.4]    300 [300-300]  10800 [10800-10800]
  300 C     slow   30    662 [579-826]    660 [568-815]          1 [0-6]     158 [83-315]    502 [462-547]        36 [6-93]     190 [34-281]     142 [21-248]    338 [167-415]      79 [15-211]         7 [0-99]       21 [0-205]     352 [91-486]       40 [37-40]          0 [0-2]   7.29 [5.8-8.5]    300 [300-300]  10800 [10800-10800]
 1000 A     fast   30    764 [688-808]    762 [687-806]          1 [0-3]       42 [12-95]    728 [643-764]        26 [8-57]      96 [52-172]      62 [33-124]    414 [106-857]    602 [195-910]       54 [4-157]          1 [0-6]    720 [523-764]       38 [35-40]          1 [0-8]   8.62 [6.8-10.3]   1000 [1000-1000]  10800 [10800-10800]
 1000 A     slow   30    819 [757-844]    814 [754-844]          1 [0-9]        16 [2-28]    802 [729-831]         4 [2-14]      41 [16-103]       34 [14-84]    874 [524-1002]     122 [11-476]       17 [0-262]          0 [0-0]    622 [319-824]       39 [37-40]          0 [0-4]   5.44 [5.0-6.5]   1000 [1000-1000]  10800 [10800-10800]
 1000 C     fast   30    557 [512-653]    556 [512-653]          1 [0-4]      78 [35-154]    487 [432-528]     124 [67-156]    303 [207-348]    185 [105-246]    539 [262-819]    586 [347-863]       39 [0-153]        6 [0-115]    478 [332-528]       39 [37-40]          1 [0-4]   8.87 [7.5-11.1]   1000 [1000-1000]  10800 [10800-10800]
 1000 C     slow   30    578 [519-636]    574 [518-634]          1 [0-6]      66 [41-127]    502 [456-548]        11 [0-41]    282 [224-341]    268 [203-318]   1070 [425-1247]     143 [20-768]       26 [0-145]        1 [0-164]    430 [218-548]       40 [38-40]          0 [0-3]   6.23 [5.7-8.5]   1000 [1000-1000]  10800 [10800-10800]

named people: how many runs (of n) each ended in each state; b = ever bitten
(300, 'A', 'fast'):
   Runner: escaped 9, escaped+b 9, zombie+b 7, dead+b 3, zombie_out+b 2
   Hider: hidden 24, escaped+b 3, escaped 2, zombie_out+b 1
   Follower: hidden 30
   Fighter: escaped 26, hidden 3, escaped+b 1
   Worker: escaped 20, hidden 9, zombie+b 1
   Watcher: escaped+b 13, escaped 9, zombie+b 5, zombie_out+b 2, dead+b 1
   Regular: hidden 23, escaped 7
   Headphones: hidden 26, escaped 4
(300, 'A', 'slow'):
   Runner: zombie+b 12, escaped 10, escaped+b 7, zombie_out+b 1
   Hider: hidden 24, zombie+b 3, escaped 2, dead+b 1
   Follower: hidden 29, zombie+b 1
   Fighter: escaped 23, escaped+b 2, hidden 2, zombie+b 2, run+b 1
   Worker: escaped 20, hidden 9, staff_go 1
   Watcher: escaped 15, zombie+b 7, escaped+b 4, hidden 2, dead+b 1, zombie_out+b 1
   Regular: hidden 20, escaped 10
   Headphones: hidden 29, escaped 1
(300, 'C', 'fast'):
   Runner: escaped+b 13, escaped 7, zombie+b 6, zombie_out+b 4
   Hider: hidden 27, dead+b 2, escaped+b 1
   Follower: hidden 16, escaped+b 7, zombie+b 4, escaped 3
   Fighter: escaped 19, escaped+b 7, zombie+b 2, hidden 1, zombie_out+b 1
   Worker: escaped 23, hidden 6, staff_go 1
   Watcher: escaped+b 15, escaped 6, zombie+b 6, zombie_out+b 3
   Regular: escaped 17, hidden 13
   Headphones: hidden 30
(300, 'C', 'slow'):
   Runner: zombie+b 14, escaped 10, escaped+b 4, hidden 1, run 1
   Hider: hidden 26, dead+b 1, escaped+b 1, escaped 1, zombie+b 1
   Follower: hidden 13, zombie+b 7, escaped 4, escaped+b 4, injured+b 1, zombie_out+b 1
   Fighter: escaped 17, escaped+b 6, zombie+b 5, hidden 1, zombie_out+b 1
   Worker: escaped 26, hidden 4
   Watcher: escaped 15, zombie+b 10, escaped+b 4, zombie_out+b 1
   Regular: escaped 20, hidden 10
   Headphones: hidden 30
(1000, 'A', 'fast'):
   Runner: zombie+b 13, escaped+b 10, escaped 4, dead+b 2, zombie_out+b 1
   Hider: hidden 22, zombie+b 4, dead+b 2, escaped 1, escaped+b 1
   Follower: hidden 28, zombie+b 1, escaped 1
   Fighter: escaped 26, hidden 3, escaped+b 1
   Worker: escaped 20, hidden 10
   Watcher: zombie+b 18, escaped+b 8, escaped 4
   Regular: hidden 20, escaped 10
   Headphones: hidden 24, escaped 6
(1000, 'A', 'slow'):
   Runner: zombie+b 15, escaped 13, zombie_out+b 2
   Hider: hidden 29, zombie+b 1
   Follower: hidden 25, zombie+b 4, dead+b 1
   Fighter: escaped 24, hidden 4, zombie+b 2
   Worker: escaped 22, hidden 7, staff_go 1
   Watcher: escaped 16, zombie+b 11, zombie_out+b 3
   Regular: hidden 23, escaped 7
   Headphones: hidden 29, dead+b 1
(1000, 'C', 'fast'):
   Runner: zombie+b 16, escaped+b 8, escaped 3, zombie_out+b 3
   Hider: hidden 27, zombie+b 1, zombie_out+b 1, escaped+b 1
   Follower: escaped+b 10, hidden 9, zombie+b 8, zombie_out+b 1, escaped 1, dead+b 1
   Fighter: escaped+b 13, escaped 9, hidden 6, zombie_out+b 2
   Worker: escaped 23, hidden 6, zombie_out+b 1
   Watcher: zombie+b 19, escaped+b 7, zombie_out+b 3, escaped 1
   Regular: escaped 17, hidden 13
   Headphones: hidden 30
(1000, 'C', 'slow'):
   Runner: zombie+b 23, zombie_out+b 4, escaped+b 3
   Hider: hidden 28, zombie+b 2
   Follower: zombie+b 16, hidden 12, zombie_out+b 2
   Fighter: escaped 14, zombie+b 11, hidden 2, escaped+b 2, zombie_out+b 1
   Worker: escaped 26, hidden 4
   Watcher: zombie+b 24, zombie_out+b 3, dead+b 1, escaped 1, escaped+b 1
   Regular: escaped 18, hidden 12
   Headphones: hidden 30

```
