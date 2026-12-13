"""Video 5 (zombie mall): every model parameter with its source, or ASSUMED.  Units inside the model: metres, seconds,
kilograms.  Narration and screen use feet / mph (us_units.py).  Fact ids (A1, C5, D3 ...) point to
scripts/05-zombie-mall/facts.md.  ASSUMED values are swept in the sensitivity step (REC 2.3.6)."""

# ---- building ---------------------------------------------------------------------------------------------------
OUTLINE_NPY = "../data/mall/outline_m.npy"   # A7: real OSM outline (way 209286045), rotated so the long axis is x
CELL = 0.5               # m, navigation / wall raster
SPINE_Y = (-1.0, 11.0)   # D2 ASSUMED: main concourse 12 m (~40 ft) wide, along the long axis
SPINE_X = (-162.0, 172.0)    # runs into the W and E anchors
COURTS_X = (-90.0, 5.0, 100.0)   # D2 ASSUMED: three courts; the middle one is the food court (patient zero)
COURT_HALF = 17.0        # 34 m square courts
CROSS_W = 8.0            # cross corridors from courts to entrances / anchors
STORE_W = (14.0, 26.0)   # D2 ASSUMED store frontage range
STOREFRONT_W = 6.0       # opening closed by the roll-down grille
STAFF_DOOR_W = 1.0
SERVICE_W = 3.0          # back-of-house corridor along the outer wall (staff only)
EXIT_W = 4.0             # mall entrance: vestibule of ~4 single doors (D2 ASSUMED)

# ---- people -------------------------------------------------------------------------------------------------------
N_SHOPPERS = 800         # D1 ASSUMED weekday afternoon; sweep 300-3,000 (3,000 = Living Dead Weekend, A5)
STAFF_PER_STORE = 1      # ASSUMED
MASS = 80.0              # C1 Helbing 2000
RADIUS = (0.25, 0.35)    # C1: shoulder width 0.5-0.7 m
TAU = 0.5                # C1 acceleration time
A_SOC, B_SOC = 2000.0, 0.08    # C1
K_BODY, KAPPA = 1.2e5, 2.4e5   # C1
V_BROWSE = 0.6           # C2 "relaxed" 0.6 m/s (shopping, with stops)
V_ALERT = 1.34           # C7 free walking (Weidmann 1993; to verify)
V_PANIC = 3.0            # ASSUMED; C3: above 1.5 m/s faster-is-slower appears; sweep 1.5-5
HERDING_P = 0.4          # ASSUMED Helbing panic parameter p (C4); sweep 0-0.8
HERD_R = 5.0             # C4 Helbing used R = 5 m
P_FAMILIAR = 0.5         # ASSUMED share who head for the door they came in (C6 Sime 1985); sweep 0-1

# ---- awareness ----------------------------------------------------------------------------------------------------
SENSE_R = 30.0           # B5: Alemi 2015 "interact within 100 ft"; used for seeing a zombie and for zombies seeing humans
SCREAM_R = 30.0          # D6 ASSUMED: a panicking person alerts others within this range (walls ignored)
FILM_DELAY = 60.0        # named "Watcher" films for this long before reacting (ASSUMED)

# ---- zombies ------------------------------------------------------------------------------------------------------
V_ZOMBIE_SLOW = 0.3      # B5: ~1 ft/s (Alemi 2015)
V_ZOMBIE_FAST = 3.0      # D4 ASSUMED (6.7 mph); sweep 2-5
ZETA_PER_H = 2.0         # B2: Shaun of the Dead fit, mean 30 min from bite to zombie; sweep 3.6 (Night of the Living Dead)
KILL_SHARE = 0.8 / 1.8   # B2/B5: kill/bite ratio 0.8 -> a fighter wins 44% of contacts
BREAK_FREE = 0.3         # D5 ASSUMED chance an unarmed person breaks free from a grab; sweep 0.1-0.5
GRAB_COOLDOWN = 3.0      # s a zombie needs before the next grab after a miss (ASSUMED)
BITE_PAUSE = 10.0        # s a zombie stays on a victim after a bite (ASSUMED; films show feeding)
ZOMBIE_WANDER_TURN = 0.2 # rad/s random turning when no human in sight (ASSUMED)

# ---- stores -------------------------------------------------------------------------------------------------------
GRILLE_TRIGGER_R = 20.0  # ASSUMED: staff start closing when a zombie is this close to the storefront
GRILLE_ALERT_DELAY = 30.0  # ASSUMED: or this many seconds after the alarm reaches the store
GRILLE_CLOSE_S = 15.0    # D3 ASSUMED closing time; sweep 8-30
ANCHOR_LOCKDOWN = True   # ASSUMED: department stores pull their mall-side grilles like the small stores (False = test only)

# ---- crowd policy per world (named characters keep their own rule in every world) -------------------------------
# A "Hide": the Dawn of the Dead plan.  B "Run": everyone heads for an exit.  C "Mixed": shares ASSUMED, swept.
CROWD_POLICY = {
    "A": {"hide": 1.0},
    "B": {"run": 1.0},
    "C": {"run": 0.5, "hide": 0.3, "freeze": 0.2},
}
FREEZE_S = (20.0, 120.0)  # ASSUMED: "freeze" people stand / film for a while, then run

# ---- time ---------------------------------------------------------------------------------------------------------
DT = 0.025               # s (body force stiffness K_BODY needs dt well under 0.05 s)
T_END = 3 * 3600.0       # ASSUMED: help arrives after 3 hours; hidden people still alive then count as survivors
SNAP_EVERY = 1.0         # s between recorded frames for the film run

# ---- added with the model (all ASSUMED unless noted) --------------------------------------------------------------
RECOGNIZE_S = 5.0        # mean delay between seeing a zombie and reacting (normalcy bias); sweep 1-20
SENSE_DT = 0.5           # s between looks around (model step, not a behaviour claim)
AVOID_R = 10.0           # m: fleeing people steer away from a visible zombie closer than this
STAFF_ANCHOR = 4         # staff in each anchor store (STAFF_PER_STORE for the small stores)
SHARE_IN_STORES = 0.6    # of shoppers inside stores when it starts (rest in the walkways)
SHARE_BROWSING = 0.5     # of unaware people walking (rest standing / looking at goods)

# ---- crowd crush (same force model, same paper) -------------------------------------------------------------------
INJURY_PRESSURE = 1600.0 # N/m. Helbing, Farkas & Vicsek 2000 (Fig. 1 caption): a person is injured and becomes a
                         # non-moving obstacle when the sum of the magnitudes of the radial forces on them divided by
                         # their circumference exceeds 1,600 N/m.  0 switches injuries off.
DENSITY_R = 1.0          # m. Local density as in Helbing, Johansson & Al-Abideen 2007 (Gaussian kernel, R = 1 m)
DENSITY_CRIT = 6.0       # persons/m2. Helbing 2007: above a local density of 6 /m2 the local flow drops by a factor 3+
BODY_AREA = 0.113        # m2, horizontal projection of an adult in mid-season street dress (Predtechenskii & Milinskii,
                         # as used by EXIT89 / WAYOUT, NIST review; 0.100 summer, 0.125 winter).  The model's bodies are
                         # 0.5-0.7 m discs (0.20-0.38 m2), so 6 real people/m2 cannot be counted head for head (touching
                         # discs max out at ~3 /m2).  The crush condition compares the share of floor covered by bodies
                         # instead: 6 /m2 x 0.113 m2 = 0.68 of the floor.  Reported densities are real-equivalent /m2.
INJURED_BREAK_FREE = 0.0 # ASSUMED: an injured person lying in the crowd cannot break free from a grab

# ---- Act 2: a horde comes in from outside (all ASSUMED: no source gives a number of zombies) ----------------------
PATIENT_ZERO = True      # Act 1: one shopper turns in the food court at t = 0.  Act 2: False
HORDE_N = 0              # zombies arriving from outside; swept (10 ... 1,000) to find where the outcome flips
HORDE_EXITS = (0, 1, 2, 3)   # the four public mall entrances (doors are open: the mall is trading)
HORDE_DENSITY = 2.0      # ASSUMED zombies per m2 in the stream at a door -> arrival rate = density x speed x door width
HORDE_JS_MAX = 1.9       # per (m s): arrival rate capped at the specific flow measured through a 1 m bottleneck
                         # (Seyfried et al. 2009, C5: 1.90 for b = 1.0 m).  Fast zombies would otherwise pour in 3x faster.
HORDE_T0 = 0.0           # s, when the first zombie of the horde reaches a door
SIEGE_R = 20.0           # m: at the end, a closed store counts as besieged if a zombie stands this close to its front
PRESSURE_AVG_S = 1.0     # ASSUMED: the injury rule is applied to the pressure averaged over ~1 s (a crush is sustained
                         # compression; Helbing 2000 applied it per time step with no counter-flow).  Sweep 0.5-5 s.
SOCIAL_RESPONSE_S = 30.0 # s, mean delay before reacting to OTHER people panicking (no zombie in own sight).  van der Wal
                         # et al. 2021 (126 real emergency videos) use 30 s as the cut-off for a delayed response, citing
                         # it as close to the modal response time (Purser & Bensilum 2001); 32 of 78 measurable videos
                         # (41%) had a delay of 30 s or more.  Exponential with mean 30 s ASSUMED: 37% of people take
                         # longer than 30 s.  The effect of a visible threat on delay was not significant (p = 0.06).
                         # Sweep 5-90 s.
                         # Before 2026-12-13 this cue acted at once, so the whole mall knew within seconds.
