"""Video 5 (zombie mall): agent model.  Every parameter: zm_params.py (source or ASSUMED).

People move with the social force model (Helbing, Farkas & Vicsek 2000): drive towards a desired velocity, repulsion
from people and walls, body contact and sliding friction.  Where they want to go comes from geodesic fields on the
mall raster (zm_mall.py): the nearest exit, the nearest open store, the staff exit.

Story of one run: patient zero turns in the food court.  People notice a zombie they can see (line of sight, within
SENSE_R, after a reaction delay) or hear someone panicking within SCREAM_R.  On alarm each person follows a policy:
  RUN    - head for an exit (nearest, or the door they came in: Sime 1985), steer away from zombies, herd (Helbing p)
  HIDE   - stay in the store you are in, or go to the nearest open store
  FREEZE - stand / film for a while, then run
  STAFF  - store staff close the roll-down grille once a zombie is near or after a delay (A, C); in B they leave
           through the back corridor
A zombie chases the nearest person it can see.  On contact: an unarmed person breaks free with BREAK_FREE, otherwise
is bitten; a fighter (named, or anyone cornered in a closed store) kills the zombie with KILL_SHARE.  A bitten person
behaves as before and turns after an exponential latent time (rate ZETA) - also inside a closed store, or outside
after escaping (counted: "escaped but bitten" is not a survivor).
Worlds differ ONLY in the crowd policy (zm_params.CROWD_POLICY) and in what staff do; named people keep their rule.
"""
import math

import numpy as np
from numba import njit
from scipy import ndimage

from . import zm_params as P
from .zm_mall import Mall

# states
UNAWARE, RUN, HIDE_GO, HIDDEN, FREEZE, ESCAPED, ZOMBIE, DEAD, STAFF_GO, ZOUT, ZWAIT, INJURED = range(12)
STATE_NAMES = ["unaware", "run", "hide_go", "hidden", "freeze", "escaped", "zombie", "dead", "staff_go", "zombie_out",
               "zombie_waiting", "injured"]
# alarm policies
POL_RUN, POL_HIDE, POL_FREEZE, POL_STAFF_OUT, POL_STAFF_HIDE = range(5)
# named rules (-1 = crowd)
NAMED = ["Runner", "Hider", "Follower", "Fighter", "Worker", "Watcher", "Regular", "Headphones"]
R_RUNNER, R_HIDER, R_FOLLOWER, R_FIGHTER, R_WORKER, R_WATCHER, R_REGULAR, R_HEADPHONES = range(8)
# where the named people start (mall metres, ASSUMED, same in every run so N-of-30 is per person)
NAMED_START = {R_RUNNER: (-90, 5), R_HIDER: (60, 5), R_FOLLOWER: (25, 8), R_FIGHTER: (15, 2),
               R_WORKER: (-40, 25), R_WATCHER: (100, 5), R_REGULAR: (20, 60), R_HEADPHONES: (185, 0)}

# prm vector layout
(I_DT, I_TAU, I_M, I_A, I_B, I_K, I_KAP, I_VP, I_VA, I_VZ, I_HR, I_SR, I_SCR, I_KILL, I_BREAK, I_COOL, I_BITE,
 I_ZETA, I_RECOG, I_X0, I_Y0, I_C, I_NSENSE, I_AVOID, I_HC, I_CC, I_INJ, I_DR, I_DCRIT, I_IBF, I_TAUP,
 I_RESP) = range(32)


# --------------------------------------------------------------------------------------------------------------------
@njit(cache=True)
def _cell(x, y, prm, ny, nx):
    ix = int((x - prm[I_X0]) / prm[I_C])
    iy = int((y - prm[I_Y0]) / prm[I_C])
    if ix < 0:
        ix = 0
    elif ix >= nx:
        ix = nx - 1
    if iy < 0:
        iy = 0
    elif iy >= ny:
        iy = ny - 1
    return iy, ix


@njit(cache=True)
def _descent(F, iy, ix):
    """Unit direction of steepest descent of a geodesic field at a cell (0, 0 at the target)."""
    ny, nx = F.shape
    fc = F[iy, ix]
    if fc >= 1e8:   # pushed into a wall / unreachable cell: point to the best neighbour
        best, by, bx = 1e9, 0, 0
        for dy in range(-2, 3):
            for dx in range(-2, 3):
                yy, xx = iy + dy, ix + dx
                if 0 <= yy < ny and 0 <= xx < nx and F[yy, xx] < best:
                    best, by, bx = F[yy, xx], dy, dx
        n = math.sqrt(by * by + bx * bx)
        if best >= 1e8 or n == 0:
            return 0.0, 0.0
        return bx / n, by / n
    if fc == 0.0:
        return 0.0, 0.0
    l = F[iy, ix - 1] if ix > 0 else 1e9
    r = F[iy, ix + 1] if ix < nx - 1 else 1e9
    d = F[iy - 1, ix] if iy > 0 else 1e9
    u = F[iy + 1, ix] if iy < ny - 1 else 1e9
    if l >= 1e8:
        l = fc + 1.0
    if r >= 1e8:
        r = fc + 1.0
    if d >= 1e8:
        d = fc + 1.0
    if u >= 1e8:
        u = fc + 1.0
    gx, gy = r - l, u - d
    n = math.sqrt(gx * gx + gy * gy)
    if n < 1e-9:
        return 0.0, 0.0
    return -gx / n, -gy / n


@njit(cache=True)
def _los(obst, x0, y0, x1, y1, prm):
    """Line of sight on the obstacle raster (closed grilles are obstacles)."""
    ny, nx = obst.shape
    d = math.hypot(x1 - x0, y1 - y0)
    n = int(d / (0.5 * prm[I_C])) + 1
    for k in range(1, n):
        f = k / n
        iy, ix = _cell(x0 + f * (x1 - x0), y0 + f * (y1 - y0), prm, ny, nx)
        if obst[iy, ix]:
            return False
    return True


@njit(cache=True)
def _exit_ok(e, iy, ix, exit_anchor, store_open, cell_store):
    k = exit_anchor[e]
    return k < 0 or store_open[k] == 1 or cell_store[iy, ix] == k


@njit(cache=True)
def _choose_exit(iy, ix, zdx, zdy, avoid, exit_fields, exit_anchor, store_open, cell_store):
    """Nearest usable exit; if avoid, exits whose first step points at the zombie get a large penalty."""
    best, be = 1e18, -1
    for e in range(exit_fields.shape[0]):
        if not _exit_ok(e, iy, ix, exit_anchor, store_open, cell_store):
            continue
        f = exit_fields[e, iy, ix]
        if f >= 1e8:
            continue
        if avoid:
            ex, ey = _descent(exit_fields[e], iy, ix)
            if ex * zdx + ey * zdy > 0.3:
                f += 1e6
        if f < best:
            best, be = f, e
    return be


@njit(cache=True)
def _choose_store(iy, ix, store_fields, store_open):
    best, bk = 1e18, -1
    for k in range(store_fields.shape[0]):
        if store_open[k] == 1 and store_fields[k, iy, ix] < best:
            best, bk = store_fields[k, iy, ix], k
    if best >= 1e8:
        return -1
    return bk


@njit(cache=True)
def _alert(i, t, st, tgt, pol, homeexit, timer, t_alert, alarm_store, x, y, prm, cell_store, store_open,
           exit_fields, exit_anchor, store_fields, home):
    ny, nx = cell_store.shape
    iy, ix = _cell(x[i], y[i], prm, ny, nx)
    t_alert[i] = t
    k = cell_store[iy, ix]
    if k >= 0 and alarm_store[k] > t:
        alarm_store[k] = t
    p = pol[i]
    if p == POL_RUN:
        st[i] = RUN
        if homeexit[i] >= 0 and _exit_ok(homeexit[i], iy, ix, exit_anchor, store_open, cell_store):
            tgt[i] = homeexit[i]
        else:
            tgt[i] = _choose_exit(iy, ix, 0.0, 0.0, False, exit_fields, exit_anchor, store_open, cell_store)
    elif p == POL_HIDE:
        if k >= 0:                     # already inside a store (grille up or down): hide here
            st[i] = HIDDEN
            tgt[i] = k
        else:
            kk = _choose_store(iy, ix, store_fields, store_open)
            if kk < 0:
                st[i] = RUN
                tgt[i] = _choose_exit(iy, ix, 0.0, 0.0, False, exit_fields, exit_anchor, store_open, cell_store)
            else:
                st[i] = HIDE_GO
                tgt[i] = kk
    elif p == POL_FREEZE:
        st[i] = FREEZE
        timer[i] = t + timer[i]       # timer held the freeze duration until now
    elif p == POL_STAFF_OUT:
        st[i] = STAFF_GO
    else:
        st[i] = HIDDEN
        tgt[i] = home[i]


@njit(cache=True)
def seed_numba(s):
    np.random.seed(s)


@njit(cache=True)
def run_chunk(n_steps, t, step_i, prm,
              x, y, vx, vy, r, st, tgt, rule, pol, staff, home, homeexit, deaf, hp,
              timer, turn_t, hold, cool, ang, v0b, nzx, nzy, nzd, ztx, zty, zhas, hdx, hdy,
              t_alert, t_out, t_bit, out_exit,
              obst, dwall, gwx, gwy, exit_fields, exit_anchor, store_fields, store_open, cell_store, exit_id,
              staff_exit, staff_field, centroid, alarm_store, counters, rho, prs, pe, pmax, t_inj, fstats):
    N = x.shape[0]
    ny, nx = obst.shape
    dt = prm[I_DT]
    HC = prm[I_HC]
    CC = prm[I_CC]
    x0, y0 = prm[I_X0], prm[I_Y0]
    hnx = int(nx * prm[I_C] / HC) + 2
    hny = int(ny * prm[I_C] / HC) + 2
    cnx = int(nx * prm[I_C] / CC) + 2
    cny = int(ny * prm[I_C] / CC) + 2
    head = np.empty(hny * hnx, np.int64)
    nxt = np.empty(N, np.int64)
    chead = np.empty(cny * cnx, np.int64)
    cnxt = np.empty(N, np.int64)
    fx = np.zeros(N)
    fy = np.zeros(N)
    ex = np.zeros(N)
    ey = np.zeros(N)
    v0 = np.zeros(N)
    A, B, K, KAP, M, TAU = prm[I_A], prm[I_B], prm[I_K], prm[I_KAP], prm[I_M], prm[I_TAU]
    nsense = int(prm[I_NSENSE])
    for _ in range(n_steps):
        # ---- spatial hash (2 m cells) of active agents ------------------------------------------------------------
        head[:] = -1
        for i in range(N):
            s = st[i]
            if s == ESCAPED or s == DEAD or s == ZOUT or s == ZWAIT:
                continue
            hx = int((x[i] - x0) / HC)
            hy = int((y[i] - y0) / HC)
            h = hy * hnx + hx
            nxt[i] = head[h]
            head[h] = i
        # ---- sensing every SENSE tick (coarse 10 m hash) --------------------------------------------------------
        if step_i % nsense == 0:
            chead[:] = -1
            for i in range(N):
                s = st[i]
                if s == ESCAPED or s == DEAD or s == ZOUT or s == ZWAIT:
                    continue
                h = int((y[i] - y0) / CC) * cnx + int((x[i] - x0) / CC)
                cnxt[i] = chead[h]
                chead[h] = i
            SR, SCR = prm[I_SR], prm[I_SCR]
            rad = int(SR / CC) + 1
            p_recog = 1.0 - math.exp(-prm[I_RECOG] * nsense * dt)
            p_social = 1.0 - math.exp(-nsense * dt / prm[I_RESP])   # cue from other people, no zombie in sight
            for i in range(N):
                s = st[i]
                if s == ESCAPED or s == DEAD or s == ZOUT or s == ZWAIT or s == INJURED:
                    continue
                cx = int((x[i] - x0) / CC)
                cy = int((y[i] - y0) / CC)
                iz = s == ZOMBIE
                # nearest visible opposite (zombie -> human, human -> zombie); up to 3 LOS attempts
                dprev = -1.0
                found = -1
                fd = 1e9
                for attempt in range(3):
                    bj, bd = -1, 1e9
                    for gy in range(cy - rad, cy + rad + 1):
                        if gy < 0 or gy >= cny:
                            continue
                        for gx in range(cx - rad, cx + rad + 1):
                            if gx < 0 or gx >= cnx:
                                continue
                            j = chead[gy * cnx + gx]
                            while j >= 0:
                                sj = st[j]
                                if (sj == ZOMBIE) != iz and j != i:
                                    d = math.hypot(x[j] - x[i], y[j] - y[i])
                                    if dprev < d < bd and d < SR:
                                        bj, bd = j, d
                                j = cnxt[j]
                    if bj < 0:
                        break
                    if _los(obst, x[i], y[i], x[bj], y[bj], prm):
                        found, fd = bj, bd
                        break
                    dprev = bd
                if iz:
                    if found >= 0:
                        ztx[i], zty[i], zhas[i] = x[found], y[found], 1
                    elif zhas[i] == 1:
                        zhas[i] = 2          # keep walking to where it was last seen
                else:
                    if found >= 0:
                        nzx[i], nzy[i], nzd[i] = x[found], y[found], fd
                    else:
                        nzd[i] = 1e9
                    if s == UNAWARE:
                        alarmed = found >= 0 and np.random.random() < p_recog
                        if not alarmed and deaf[i] == 0 and np.random.random() < p_social:
                            # someone panicking within earshot (walls ignored, ASSUMED); people respond to such cues
                            # after a delay (mean SOCIAL_RESPONSE_S, Purser & Bensilum 2001 via van der Wal 2021)
                            rs = int(SCR / prm[I_CC]) + 1
                            for gy in range(cy - rs, cy + rs + 1):
                                if alarmed or gy < 0 or gy >= cny:
                                    continue
                                for gx in range(cx - rs, cx + rs + 1):
                                    if alarmed or gx < 0 or gx >= cnx:
                                        continue
                                    j = chead[gy * cnx + gx]
                                    while j >= 0:
                                        sj = st[j]
                                        if (sj == RUN or sj == HIDE_GO or sj == STAFF_GO) and \
                                                math.hypot(x[j] - x[i], y[j] - y[i]) < SCR:
                                            alarmed = True
                                            break
                                        j = cnxt[j]
                        if alarmed:
                            _alert(i, t, st, tgt, pol, homeexit, timer, t_alert, alarm_store, x, y, prm, cell_store,
                                   store_open, exit_fields, exit_anchor, store_fields, home)
                    # herding direction: mean heading of moving people within HERD_R
                    if st[i] == RUN or st[i] == HIDE_GO:
                        sx, sy = 0.0, 0.0
                        for gy in range(cy - 1, cy + 2):
                            if gy < 0 or gy >= cny:
                                continue
                            for gx in range(cx - 1, cx + 2):
                                if gx < 0 or gx >= cnx:
                                    continue
                                j = chead[gy * cnx + gx]
                                while j >= 0:
                                    if j != i and st[j] != ZOMBIE and math.hypot(x[j] - x[i], y[j] - y[i]) < prm[I_HR]:
                                        sp = math.hypot(vx[j], vy[j])
                                        if sp > 0.3:
                                            sx += vx[j] / sp
                                            sy += vy[j] / sp
                                    j = cnxt[j]
                        n = math.hypot(sx, sy)
                        if n > 0:
                            hdx[i], hdy[i] = sx / n, sy / n
                        else:
                            hdx[i], hdy[i] = 0.0, 0.0
                    # re-plan: target store closed, or the zombie stands between me and my exit
                    iy, ix = _cell(x[i], y[i], prm, ny, nx)
                    if st[i] == HIDE_GO:
                        kin = cell_store[iy, ix]
                        if kin >= 0 and store_open[kin] == 0:
                            st[i] = HIDDEN            # sealed in a store on the way: hidden there
                            tgt[i] = kin
                    if st[i] == HIDE_GO and store_open[tgt[i]] == 0:
                        kk = _choose_store(iy, ix, store_fields, store_open)
                        if kk < 0:
                            st[i] = RUN
                            tgt[i] = _choose_exit(iy, ix, 0.0, 0.0, False, exit_fields, exit_anchor, store_open,
                                                  cell_store)
                        else:
                            tgt[i] = kk
                    if st[i] == RUN:
                        kin = cell_store[iy, ix]
                        if kin >= 0 and store_open[kin] == 0 and (tgt[i] < 0 or exit_anchor[tgt[i]] != kin):
                            st[i] = HIDDEN            # the grille came down with me inside: I am sealed in
                            tgt[i] = kin
                            continue
                        if tgt[i] < 0 or not _exit_ok(tgt[i], iy, ix, exit_anchor, store_open, cell_store):
                            tgt[i] = _choose_exit(iy, ix, 0.0, 0.0, False, exit_fields, exit_anchor, store_open,
                                                  cell_store)
                        if nzd[i] < prm[I_AVOID] and tgt[i] >= 0:
                            zdx, zdy = (nzx[i] - x[i]) / nzd[i], (nzy[i] - y[i]) / nzd[i]
                            ddx, ddy = _descent(exit_fields[tgt[i]], iy, ix)
                            if ddx * zdx + ddy * zdy > 0.3:
                                e2 = _choose_exit(iy, ix, zdx, zdy, True, exit_fields, exit_anchor, store_open,
                                                  cell_store)
                                if e2 >= 0:
                                    tgt[i] = e2
                    if st[i] == HIDDEN and nzd[i] < 15.0:
                        k = cell_store[iy, ix]
                        if k >= 0 and store_open[k] == 1:      # a zombie got into my open store: run
                            st[i] = RUN
                            tgt[i] = _choose_exit(iy, ix, (nzx[i] - x[i]) / nzd[i], (nzy[i] - y[i]) / nzd[i], True,
                                                  exit_fields, exit_anchor, store_open, cell_store)
        step_i += 1
        # ---- desired velocities ------------------------------------------------------------------------------
        for i in range(N):
            s = st[i]
            ex[i], ey[i], v0[i] = 0.0, 0.0, 0.0
            if s == ESCAPED or s == DEAD or s == ZOUT or s == ZWAIT:
                continue
            if hold[i] > 0:
                continue
            iy, ix = _cell(x[i], y[i], prm, ny, nx)
            ux, uy, sp = 0.0, 0.0, 0.0
            if s == UNAWARE:
                ang[i] += np.random.normal() * 0.6 * math.sqrt(dt)
                ux, uy, sp = math.cos(ang[i]), math.sin(ang[i]), v0b[i]
                if dwall[iy, ix] < 1.5:   # turn away from walls while browsing
                    ux += gwx[iy, ix]
                    uy += gwy[iy, ix]
                    ang[i] = math.atan2(uy, ux)
            elif s == RUN or s == HIDE_GO or s == STAFF_GO:
                if s == RUN:
                    if tgt[i] < 0:
                        tgt[i] = _choose_exit(iy, ix, 0.0, 0.0, False, exit_fields, exit_anchor, store_open, cell_store)
                    if tgt[i] >= 0:
                        ux, uy = _descent(exit_fields[tgt[i]], iy, ix)
                    else:                       # e.g. in a service corridor: only the staff exits are reachable
                        ux, uy = _descent(staff_field, iy, ix)
                elif s == HIDE_GO:
                    ux, uy = _descent(store_fields[tgt[i]], iy, ix)
                else:
                    ux, uy = _descent(staff_field, iy, ix)
                if nzd[i] < prm[I_AVOID]:   # steer away from the nearest visible zombie
                    w = (prm[I_AVOID] - nzd[i]) / prm[I_AVOID]
                    ux += w * (x[i] - nzx[i]) / nzd[i]
                    uy += w * (y[i] - nzy[i]) / nzd[i]
                if hp[i] > 0 and (hdx[i] != 0.0 or hdy[i] != 0.0):
                    n = math.hypot(ux, uy)
                    if n > 0:
                        ux, uy = ux / n, uy / n
                    ux = (1 - hp[i]) * ux + hp[i] * hdx[i]
                    uy = (1 - hp[i]) * uy + hp[i] * hdy[i]
                sp = prm[I_VP]
            elif s == HIDDEN:
                k = tgt[i]
                if nzd[i] < 15.0:      # zombie inside a closed store: back away
                    ux, uy, sp = (x[i] - nzx[i]) / nzd[i], (y[i] - nzy[i]) / nzd[i], prm[I_VP]
                elif k >= 0 and cell_store[iy, ix] != k:
                    ux, uy = _descent(store_fields[k], iy, ix)
                    sp = prm[I_VP]
                elif k >= 0:
                    dx, dy = centroid[k, 0] - x[i], centroid[k, 1] - y[i]
                    d = math.hypot(dx, dy)
                    if d > 4.0:
                        ux, uy, sp = dx / d, dy / d, 0.5
            elif s == FREEZE:
                if t >= timer[i]:
                    st[i] = RUN
                    tgt[i] = _choose_exit(iy, ix, 0.0, 0.0, False, exit_fields, exit_anchor, store_open, cell_store)
            elif s == ZOMBIE:
                if zhas[i] > 0:
                    dx, dy = ztx[i] - x[i], zty[i] - y[i]
                    d = math.hypot(dx, dy)
                    if zhas[i] == 2 and d < 1.0:
                        zhas[i] = 0
                    if d > 1e-6:
                        ux, uy = dx / d, dy / d
                    sp = prm[I_VZ]
                else:
                    ang[i] += np.random.normal() * 0.4 * math.sqrt(dt)
                    ux, uy, sp = math.cos(ang[i]), math.sin(ang[i]), 0.5 * prm[I_VZ]
                    if dwall[iy, ix] < 1.5:
                        ux += gwx[iy, ix]
                        uy += gwy[iy, ix]
                        ang[i] = math.atan2(uy, ux)
            n = math.hypot(ux, uy)
            if n > 0:
                ex[i], ey[i], v0[i] = ux / n, uy / n, sp
        # ---- forces --------------------------------------------------------------------------------------------
        fx[:] = 0.0
        fy[:] = 0.0
        DR2 = prm[I_DR] * prm[I_DR]
        for i in range(N):
            rho[i] = math.pi * r[i] * r[i]   # own body, kernel weight exp(0); rho = share of floor covered by bodies
            prs[i] = 0.0          # sum of radial body-compression forces (Helbing 2000 injury rule)
        for i in range(N):
            s = st[i]
            if s == ESCAPED or s == DEAD or s == ZOUT or s == ZWAIT:
                continue
            hx = int((x[i] - x0) / HC)
            hy = int((y[i] - y0) / HC)
            for gy in range(hy - 1, hy + 2):
                for gx in range(hx - 1, hx + 2):
                    j = head[gy * hnx + gx]
                    while j >= 0:
                        if j > i:
                            dx, dy = x[i] - x[j], y[i] - y[j]
                            d = math.sqrt(dx * dx + dy * dy)
                            if 1e-9 < d < 2.0:
                                w = math.exp(-d * d / DR2)
                                rho[i] += w * math.pi * r[j] * r[j]   # Gaussian kernel (Helbing 2007), weighted by
                                rho[j] += w * math.pi * r[i] * r[i]   # body area: occupancy, see BODY_AREA
                                nxv, nyv = dx / d, dy / d
                                ov = r[i] + r[j] - d
                                f = 0.0
                                if (s == ZOMBIE) == (st[j] == ZOMBIE):
                                    f = A * math.exp(ov / B)
                                gx2, gy2 = 0.0, 0.0
                                if ov > 0:
                                    f += K * ov
                                if ov > 0 and s != ZOMBIE and st[j] != ZOMBIE:
                                    # crowd pressure = physical body compression k*overlap between people.  The
                                    # psychological repulsion A*exp() is not a force on the body (2,000 N at mere
                                    # touching would 'injure' anyone in a slow queue, contradicting Helbing 2000:
                                    # see crush_check).  Zombies piling onto someone are an attack, not a crush.
                                    prs[i] += K * ov
                                    prs[j] += K * ov
                                if ov > 0:
                                    tx, ty = -nyv, nxv
                                    dvt = (vx[j] - vx[i]) * tx + (vy[j] - vy[i]) * ty
                                    gx2, gy2 = KAP * ov * dvt * tx, KAP * ov * dvt * ty
                                fx[i] += f * nxv + gx2
                                fy[i] += f * nyv + gy2
                                fx[j] -= f * nxv + gx2
                                fy[j] -= f * nyv + gy2
                        j = nxt[j]
            # wall: exact distance to the nearest obstacle cell (point-to-box), not the 0.5 m raster value
            iy, ix = _cell(x[i], y[i], prm, ny, nx)
            if dwall[iy, ix] < 3.0:
                c_ = prm[I_C]
                dw, nwx, nwy = 1e9, 0.0, 0.0
                for yy in range(iy - 4, iy + 5):
                    if yy < 0 or yy >= ny:
                        continue
                    by0 = y0 + yy * c_
                    py = min(max(y[i], by0), by0 + c_)
                    for xx in range(ix - 4, ix + 5):
                        if xx < 0 or xx >= nx or not obst[yy, xx]:
                            continue
                        bx0 = x0 + xx * c_
                        px = min(max(x[i], bx0), bx0 + c_)
                        ddx, ddy = x[i] - px, y[i] - py
                        dd = math.sqrt(ddx * ddx + ddy * ddy)
                        if dd < dw:
                            dw, nwx, nwy = dd, ddx, ddy
                if dw > 2.0:
                    continue
                if dw < 1e-9:      # centre inside an obstacle cell: use the raster normal
                    nwx, nwy = gwx[iy, ix], gwy[iy, ix]
                else:
                    nwx, nwy = nwx / dw, nwy / dw
                ov = r[i] - dw
                f = A * math.exp(ov / B)
                if ov > 0:
                    f += K * ov
                    tx, ty = -nwy, nwx
                    vt = vx[i] * tx + vy[i] * ty
                    fx[i] -= KAP * ov * vt * tx
                    fy[i] -= KAP * ov * vt * ty
                    prs[i] += K * ov          # pressed against a wall (body compression only)
                fx[i] += f * nwx
                fy[i] += f * nwy
        # ---- crowd pressure, local density, injuries (humans only) --------------------------------------------------
        inv_area = 1.0 / (math.pi * DR2)
        for i in range(N):
            s = st[i]
            if s == ESCAPED or s == DEAD or s == ZOUT or s == ZWAIT or s == ZOMBIE:
                continue
            rho[i] *= inv_area
            if rho[i] > fstats[1]:
                fstats[1], fstats[3], fstats[4], fstats[5] = rho[i], t, x[i], y[i]
            if rho[i] > prm[I_DCRIT]:
                fstats[2] += dt                      # person-seconds above the critical density
            # pressure averaged over TAU_P (ASSUMED): a crush is sustained compression, not a collision
            pe[i] += (prs[i] / (2.0 * math.pi * r[i]) - pe[i]) * dt / prm[I_TAUP]
            pr = pe[i]
            if pr > pmax[i]:
                pmax[i] = pr
            if s == INJURED:
                continue
            if pr > fstats[0]:
                fstats[0] = pr
            # both sourced crush conditions: Helbing 2000 pressure AND a crowd as dense as 6 real people /m2
            # (Helbing 2007), compared as the share of floor covered by bodies (prm[I_DCRIT] = 6 x 0.113 m2 = 0.68).
            # Pressure alone fires in sparse head-on counter-flows of this isotropic model: an artefact, not an injury.
            if prm[I_INJ] > 0 and pr > prm[I_INJ] and rho[i] > prm[I_DCRIT]:
                st[i] = INJURED                      # Helbing 2000: injured, becomes a non-moving obstacle
                t_inj[i] = t
                vx[i], vy[i] = 0.0, 0.0
                counters[5] += 1
        # ---- integrate -----------------------------------------------------------------------------------------
        for i in range(N):
            s = st[i]
            if s == ESCAPED or s == DEAD or s == ZOUT or s == ZWAIT:
                continue
            if s == INJURED:
                vx[i], vy[i] = 0.0, 0.0
                if hold[i] > 0:
                    hold[i] -= dt
                continue
            ax = (v0[i] * ex[i] - vx[i]) / TAU + fx[i] / M
            ay = (v0[i] * ey[i] - vy[i]) / TAU + fy[i] / M
            vx[i] += dt * ax
            vy[i] += dt * ay
            vmax = 1.3 * max(v0[i], 0.6)
            sp = math.hypot(vx[i], vy[i])
            if sp > vmax:
                vx[i] *= vmax / sp
                vy[i] *= vmax / sp
            nx_, ny_ = x[i] + dt * vx[i], y[i] + dt * vy[i]
            iy, ix = _cell(nx_, ny_, prm, ny, nx)
            if obst[iy, ix]:
                vx[i], vy[i] = 0.0, 0.0
            else:
                x[i], y[i] = nx_, ny_
            if hold[i] > 0:
                hold[i] -= dt
            if cool[i] > 0:
                cool[i] -= dt
        # ---- contacts: grabs and bites ---------------------------------------------------------------------------
        for i in range(N):
            if st[i] != ZOMBIE or hold[i] > 0 or cool[i] > 0:
                continue
            hx = int((x[i] - x0) / HC)
            hy = int((y[i] - y0) / HC)
            done = False
            for gy in range(hy - 1, hy + 2):
                if done:
                    break
                for gx in range(hx - 1, hx + 2):
                    if done:
                        break
                    j = head[gy * hnx + gx]
                    while j >= 0:
                        sj = st[j]
                        if sj != ZOMBIE and sj != DEAD and sj != ESCAPED and sj != ZOUT and hold[j] <= 0:
                            if math.hypot(x[j] - x[i], y[j] - y[i]) < r[i] + r[j] + 0.15:
                                iyj, ixj = _cell(x[j], y[j], prm, ny, nx)
                                kj = cell_store[iyj, ixj]
                                cornered = kj >= 0 and store_open[kj] == 0
                                u = np.random.random()
                                bitten = False
                                if rule[j] == R_FIGHTER or cornered:
                                    if u < prm[I_KILL]:
                                        st[i] = DEAD
                                        counters[1] += 1
                                    else:
                                        bitten = True
                                elif u < (prm[I_IBF] if sj == INJURED else prm[I_BREAK]):
                                    cool[i] = prm[I_COOL]
                                    counters[2] += 1
                                else:
                                    bitten = True
                                if bitten:
                                    hold[i] = prm[I_BITE]
                                    hold[j] = prm[I_BITE]
                                    zhas[i] = 0
                                    if turn_t[j] > 1e17:
                                        turn_t[j] = t + np.random.exponential(1.0 / prm[I_ZETA])
                                        t_bit[j] = t
                                        counters[0] += 1
                                    if st[j] == UNAWARE:
                                        _alert(j, t, st, tgt, pol, homeexit, timer, t_alert, alarm_store, x, y, prm,
                                               cell_store, store_open, exit_fields, exit_anchor, store_fields, home)
                                done = True
                                break
                        j = nxt[j]
        # ---- state changes: turning, exits, arrivals -----------------------------------------------------------
        for i in range(N):
            s = st[i]
            if s == DEAD or s == ZOUT or s == ZWAIT:
                continue
            if s != ZOMBIE and turn_t[i] <= t:
                if s == ESCAPED:
                    counters[4] += 1          # turned outside after escaping
                    turn_t[i] = 1e18 + 1.0    # count once
                    continue
                st[i] = ZOMBIE
                zhas[i] = 0
                counters[3] += 1
                continue
            if s == ESCAPED or s == INJURED:
                continue
            iy, ix = _cell(x[i], y[i], prm, ny, nx)
            e = exit_id[iy, ix]
            if s == ZOMBIE:
                if e >= 0:
                    if zhas[i] > 0:           # follows its prey out of the mall
                        st[i] = ZOUT
                        t_out[i] = t
                    else:                     # a wandering zombie turns back at the door (ASSUMED D13)
                        ux, uy = _descent(exit_fields[e], iy, ix)
                        ang[i] = math.atan2(-uy, -ux)
                        vx[i], vy[i] = -vx[i], -vy[i]
                continue
            if e >= 0 or staff_exit[iy, ix]:
                st[i] = ESCAPED
                t_out[i] = t
                out_exit[i] = e
                continue
            if s == HIDE_GO and cell_store[iy, ix] == tgt[i]:
                st[i] = HIDDEN
        t += dt
    return t, step_i


# --------------------------------------------------------------------------------------------------------------------
class ZombieMall:
    def __init__(self, world="A", zombie="slow", seed=0, record=False, **over):
        self.world, self.zombie, self.seed = world, zombie, seed
        self.p = {k: getattr(P, k) for k in dir(P) if k.isupper()}
        self.p.update(over)
        p = self.p
        self.rng = np.random.default_rng(seed)
        m = self.m = Mall()
        self.ny, self.nx = m.ny, m.nx
        # store index maps
        sid = m.store_ids
        K = len(sid)
        lut = np.full(int(m.reg.max()) + 2, -1, np.int16)
        lut[sid] = np.arange(K)
        self.cell_store = np.where(m.reg >= 10, lut[np.clip(m.reg, 0, None)], -1).astype(np.int16)
        self.cell_store[~m.walk_pub] = -1
        self.door_k = np.where(m.door_store >= 0, lut[np.clip(m.door_store, 0, None)], -1).astype(np.int16)
        self.centroid = np.zeros((K, 2))
        X, Y = np.meshgrid(m.xs(), m.ys())
        for k in range(K):
            msk = self.cell_store == k
            self.centroid[k] = X[msk].mean(), Y[msk].mean()
        self.front = np.array([[m.x0 + (v["front_iyx"][1] + 0.5) * P.CELL, m.y0 + (v["front_iyx"][0] + 0.5) * P.CELL]
                               for _, v in sorted(m.meta["stores"].items())])
        anchors_k = {int(s): k for k, s in enumerate(sid) if s < 100}
        name2a = {"West": 10, "East": 11, "North": 12, "South": 13}
        self.exit_anchor = np.full(m.n_exits, -1, np.int32)
        for ex_ in m.meta["exits"]:
            if "anchor" in ex_["kind"]:
                self.exit_anchor[ex_["id"]] = anchors_k[name2a[ex_["kind"].split()[0]]]
        self.store_open = np.ones(K, np.int8)
        self.closing_end = np.full(K, np.inf)
        self.t_closed = np.full(K, np.inf)
        self.alarm_store = np.full(K, 1e18)
        self.obst = ~m.walk_staff.copy()
        self._walls()
        self._spawn()
        self.prm = np.zeros(32)
        vz = p["V_ZOMBIE_SLOW"] if zombie == "slow" else p["V_ZOMBIE_FAST"]
        dt = p["DT"]
        vals = {I_DT: dt, I_TAU: p["TAU"], I_M: p["MASS"], I_A: p["A_SOC"], I_B: p["B_SOC"], I_K: p["K_BODY"],
                I_KAP: p["KAPPA"], I_VP: p["V_PANIC"], I_VA: p["V_ALERT"], I_VZ: vz, I_HR: p["HERD_R"],
                I_SR: p["SENSE_R"], I_SCR: p["SCREAM_R"], I_KILL: p["KILL_SHARE"], I_BREAK: p["BREAK_FREE"],
                I_COOL: p["GRAB_COOLDOWN"], I_BITE: p["BITE_PAUSE"], I_ZETA: p["ZETA_PER_H"] / 3600.0,
                I_RECOG: 1.0 / p["RECOGNIZE_S"], I_X0: m.x0, I_Y0: m.y0, I_C: P.CELL,
                I_NSENSE: max(1, round(p["SENSE_DT"] / dt)), I_AVOID: p["AVOID_R"], I_HC: 2.0, I_CC: 10.0,
                I_INJ: p["INJURY_PRESSURE"], I_DR: p["DENSITY_R"], I_DCRIT: p["DENSITY_CRIT"] * p["BODY_AREA"],
                I_IBF: p["INJURED_BREAK_FREE"], I_TAUP: p["PRESSURE_AVG_S"],
                I_RESP: p["SOCIAL_RESPONSE_S"]}
        for k, v in vals.items():
            self.prm[k] = v
        self.t, self.step_i = 0.0, 0
        self.counters = np.zeros(8, np.int64)
        N = self.N
        self.rho, self.prs, self.pe, self.pmax = np.zeros(N), np.zeros(N), np.zeros(N), np.zeros(N)
        self.t_inj = np.full(N, np.inf)
        self.fstats = np.zeros(6)   # max pressure N/m, max density /m2, person-s above DENSITY_CRIT, t, x, y of max density
        # Act 2 horde: arrival rate per entrance = density x zombie speed x door width (ASSUMED)
        self.vz = vz
        self.horde_rate = min(p["HORDE_DENSITY"] * vz, p["HORDE_JS_MAX"]) * P.EXIT_W
        self.horde_acc = np.zeros(len(p["HORDE_EXITS"]))
        self._horde_cells()
        self.record = record
        self.frames, self.series = [], []
        seed_numba(int(seed) * 7919 + {"A": 1, "B": 2, "C": 3}[world] * 101 + (0 if zombie == "slow" else 50))

    # -- walls ------------------------------------------------------------------------------------------------------
    def _walls(self):
        d = ndimage.distance_transform_edt(~self.obst) * P.CELL
        gy, gx = np.gradient(d)
        n = np.hypot(gx, gy) + 1e-9
        self.dwall = d.astype(np.float32)
        self.gwx, self.gwy = (gx / n).astype(np.float32), (gy / n).astype(np.float32)

    # -- people ------------------------------------------------------------------------------------------------------
    def _spawn(self):
        p, m, rng = self.p, self.m, self.rng
        K = len(m.store_ids)
        crowd = p["CROWD_POLICY"][self.world]
        cells_pub = np.argwhere((m.reg == 1) & m.walk_pub & (self.dwall_safe() > 0.8))
        cells_store = np.argwhere((self.cell_store >= 0) & (self.dwall_safe() > 0.8))
        rows = []   # x, y, rule, pol, staff, home, homeexit, deaf, hp, freeze
        placed = []          # no two people start overlapping (model hygiene, not a behaviour claim)
        def xy(c, pool=None):
            for _ in range(30):
                iy, ix = c
                px, py = m.x0 + (ix + rng.random()) * P.CELL, m.y0 + (iy + rng.random()) * P.CELL
                if not placed or np.min(np.hypot(np.asarray(placed)[:, 0] - px, np.asarray(placed)[:, 1] - py)) > 0.75:
                    break
                if pool is not None:
                    c = pool[rng.integers(len(pool))]
            placed.append((px, py))
            return px, py
        def crowd_pol():
            u, acc = rng.random(), 0.0
            for k, v in crowd.items():
                acc += v
                if u < acc:
                    return {"run": POL_RUN, "hide": POL_HIDE, "freeze": POL_FREEZE}[k]
            return POL_RUN
        exits_pub = np.arange(m.n_exits)
        # staff
        for k, s in enumerate(m.store_ids):
            n = p["STAFF_ANCHOR"] if s < 100 else p["STAFF_PER_STORE"]
            cs = cells_store[self.cell_store[cells_store[:, 0], cells_store[:, 1]] == k]
            for _ in range(n):
                x, y = xy(cs[rng.integers(len(cs))], cs)
                pol = POL_STAFF_OUT if self.world == "B" else POL_STAFF_HIDE
                rows.append((x, y, -1, pol, 1, k, -1, 0, 0.0, 0.0))
        # crowd: share in stores vs walkways (ASSUMED)
        for _ in range(p["N_SHOPPERS"]):
            pool = cells_store if rng.random() < p["SHARE_IN_STORES"] else cells_pub
            x, y = xy(pool[rng.integers(len(pool))], pool)
            pol = crowd_pol()
            he = int(rng.choice(exits_pub)) if (pol == POL_RUN and rng.random() < p["P_FAMILIAR"]) else -1
            fr = rng.uniform(*p["FREEZE_S"])
            rows.append((x, y, -1, pol, 0, -1, he, 0, p["HERDING_P"], fr))
        # named
        named_pol = {R_RUNNER: POL_RUN, R_HIDER: POL_HIDE, R_FOLLOWER: None, R_FIGHTER: POL_RUN,
                     R_WORKER: POL_STAFF_OUT, R_WATCHER: POL_FREEZE, R_REGULAR: POL_RUN, R_HEADPHONES: None}
        self.named_idx = {}
        ok_cells = np.vstack([cells_pub, cells_store])
        ok_xy = np.c_[m.x0 + (ok_cells[:, 1] + 0.5) * P.CELL, m.y0 + (ok_cells[:, 0] + 0.5) * P.CELL]
        for rr, (nx_, ny_) in NAMED_START.items():
            j = np.argmin(np.hypot(ok_xy[:, 0] - nx_, ok_xy[:, 1] - ny_))   # snap to the nearest open floor cell
            nx_, ny_ = float(ok_xy[j, 0]), float(ok_xy[j, 1])
            pol = named_pol[rr] if named_pol[rr] is not None else crowd_pol()
            he = -1
            if rr == R_REGULAR:   # came in through the North anchor's outside door
                he = int(np.flatnonzero(self.exit_anchor == np.flatnonzero(m.store_ids == 12)[0])[0])
            hp = 0.9 if rr == R_FOLLOWER else (0.0 if rr in (R_RUNNER, R_REGULAR) else p["HERDING_P"])
            home = -1
            if rr == R_WORKER:
                iy, ix = m.cell_of(nx_, ny_)
                home = int(self.cell_store[iy, ix])
            fr = p["FILM_DELAY"] if rr == R_WATCHER else rng.uniform(*p["FREEZE_S"])
            self.named_idx[NAMED[rr]] = len(rows)
            rows.append((nx_, ny_, rr, pol, 1 if rr == R_WORKER else 0, home, he, 1 if rr == R_HEADPHONES else 0,
                         hp, fr))
        # patient zero: a shopper in the food court who turns at t = 0 (Act 1)
        n_h = len(rows)
        if p["PATIENT_ZERO"]:
            rows.append((P.COURTS_X[1], 0.5 * (P.SPINE_Y[0] + P.SPINE_Y[1]), -1, POL_RUN, 0, -1, -1, 0, 0.0, 0.0))
        # Act 2: the horde waits outside until it reaches an entrance (positions set when it walks in)
        n_z0 = len(rows)
        for _ in range(p["HORDE_N"]):
            rows.append((0.0, 0.0, -1, POL_RUN, 0, -1, -1, 0, 0.0, 0.0))
        R = np.array(rows, dtype=object)
        N = len(rows)
        f = lambda c, dt=np.float64: np.array([row[c] for row in rows], dtype=dt)
        self.N = N
        self.x, self.y = f(0), f(1)
        self.rule, self.pol, self.staff = f(2, np.int32), f(3, np.int32), f(4, np.int8)
        self.home, self.homeexit, self.deaf, self.hp = f(5, np.int32), f(6, np.int32), f(7, np.int8), f(8)
        self.timer = f(9)
        self.vx, self.vy = np.zeros(N), np.zeros(N)
        self.r = rng.uniform(*P.RADIUS, N)
        self.st = np.full(N, UNAWARE, np.int32)
        self.is_human = np.zeros(N, bool)
        self.is_human[:n_h] = True
        self.st[n_h:n_z0] = ZOMBIE
        self.st[n_z0:] = ZWAIT
        self.tgt = np.full(N, -1, np.int32)
        self.turn_t = np.full(N, 1e18)
        self.hold, self.cool = np.zeros(N), np.zeros(N)
        self.ang = rng.uniform(0, 2 * np.pi, N)
        self.v0b = np.where(rng.random(N) < p["SHARE_BROWSING"], P.V_BROWSE, 0.0)
        self.nzx, self.nzy, self.nzd = np.zeros(N), np.zeros(N), np.full(N, 1e9)
        self.ztx, self.zty, self.zhas = np.zeros(N), np.zeros(N), np.zeros(N, np.int8)
        self.hdx, self.hdy = np.zeros(N), np.zeros(N)
        self.t_alert, self.t_out, self.t_bit = np.full(N, np.inf), np.full(N, np.inf), np.full(N, np.inf)
        self.out_exit = np.full(N, -2, np.int32)

    def _horde_cells(self):
        """Walkway cells 2-10 m inside each entrance (geodesic): where the horde first appears."""
        m, ds = self.m, self.dwall_safe()
        self.hcells = []
        for e in self.p["HORDE_EXITS"]:
            F = m.exit_fields[e]
            c = np.argwhere((F > 2.0) & (F < 10.0) & m.walk_pub & (self.cell_store < 0) & (ds > 0.6))
            self.hcells.append(np.c_[m.x0 + (c[:, 1] + 0.5) * P.CELL, m.y0 + (c[:, 0] + 0.5) * P.CELL])

    def _horde_arrive(self, secs):
        wait = np.flatnonzero(self.st == ZWAIT)
        if len(wait) == 0 or self.t < self.p["HORDE_T0"]:
            return
        act = ~np.isin(self.st, (ESCAPED, DEAD, ZOUT, ZWAIT))
        ax, ay = self.x[act], self.y[act]
        w = 0
        for k, cells in enumerate(self.hcells):
            self.horde_acc[k] += self.horde_rate * secs
            tries = 0
            while self.horde_acc[k] >= 1.0 and w < len(wait) and tries < 50:
                tries += 1
                cx, cy = cells[self.rng.integers(len(cells))]
                cx += self.rng.uniform(-0.2, 0.2)
                cy += self.rng.uniform(-0.2, 0.2)
                if len(ax) and np.min(np.hypot(ax - cx, ay - cy)) < 0.7:
                    continue          # door area full: the rest wait outside
                i = wait[w]
                w += 1
                self.horde_acc[k] -= 1.0
                self.x[i], self.y[i], self.vx[i], self.vy[i] = cx, cy, 0.0, 0.0
                self.st[i], self.zhas[i] = ZOMBIE, 0
                iy0 = int(np.clip((cy - self.m.y0) / P.CELL, 0, self.ny - 1))
                ix0 = int(np.clip((cx - self.m.x0) / P.CELL, 0, self.nx - 1))
                ux, uy = _descent(self.m.exit_fields[self.p["HORDE_EXITS"][k]], iy0, ix0)
                self.ang[i] = np.arctan2(-uy, -ux)       # walking in, away from the door
                ax, ay = np.append(ax, cx), np.append(ay, cy)
            self.horde_acc[k] = min(self.horde_acc[k], 1.0 + self.horde_rate * secs)

    def dwall_safe(self):
        return ndimage.distance_transform_edt(~self.obst) * P.CELL

    # -- grilles (once a second) ------------------------------------------------------------------------------------
    def _grilles(self):
        p, t = self.p, self.t
        zm = self.st == ZOMBIE
        zx, zy = self.x[zm], self.y[zm]
        iy = ((self.y - self.m.y0) / P.CELL).astype(int).clip(0, self.ny - 1)
        ix = ((self.x - self.m.x0) / P.CELL).astype(int).clip(0, self.nx - 1)
        inside = self.cell_store[iy, ix]
        changed = False
        for k in range(len(self.store_open)):
            if self.store_open[k] == 0:
                continue
            if not p["ANCHOR_LOCKDOWN"] and self.m.store_ids[k] < 100:   # counter-test: anchors stay open
                continue
            if np.isfinite(self.closing_end[k]):
                if t >= self.closing_end[k]:
                    self._close(k, iy, ix)
                    changed = True
                continue
            staff_here = np.any((self.staff == 1) & (self.home == k) & (self.st == HIDDEN) & (inside == k)
                                & (self.turn_t > 1e17))
            if not staff_here:
                continue
            near = len(zx) and np.min(np.hypot(zx - self.front[k, 0], zy - self.front[k, 1])) < p["GRILLE_TRIGGER_R"]
            if near or t - self.alarm_store[k] > p["GRILLE_ALERT_DELAY"]:
                self.closing_end[k] = t + p["GRILLE_CLOSE_S"]
        if changed:
            self._walls()

    def _close(self, k, iy, ix):
        self.store_open[k] = 0
        self.t_closed[k] = self.t
        # people inside see the grille come down (ASSUMED): they are sealed in, i.e. hidden
        run = (self.st == RUN) & (self.tgt >= 0) & (self.tgt < len(self.exit_anchor))
        own_door = run & (self.exit_anchor[np.where(run, self.tgt, 0)] == k)
        ins = (self.cell_store[iy, ix] == k) & self.is_human & np.isin(self.st, (UNAWARE, RUN, HIDE_GO, FREEZE)) \
            & ~own_door
        self.st[ins] = HIDDEN
        self.tgt[ins] = k
        self.t_alert[ins] = np.minimum(self.t_alert[ins], self.t)
        door = self.door_k == k
        self.obst |= door
        # people standing in the doorway are pushed inside, zombies outside (ASSUMED)
        on = door[iy, ix] & np.isin(self.st, (UNAWARE, RUN, HIDE_GO, HIDDEN, FREEZE, ZOMBIE, INJURED))
        for i in np.flatnonzero(on):
            d = self.centroid[k] - (self.x[i], self.y[i])
            d /= np.linalg.norm(d) + 1e-9
            if self.st[i] == ZOMBIE:
                d = -d
            self.x[i] += 1.5 * d[0]
            self.y[i] += 1.5 * d[1]

    # -- run ---------------------------------------------------------------------------------------------------------
    def step_seconds(self, secs=1.0):
        n = int(round(secs / self.p["DT"]))
        self._horde_arrive(secs)
        self.t, self.step_i = run_chunk(
            n, self.t, self.step_i, self.prm,
            self.x, self.y, self.vx, self.vy, self.r, self.st, self.tgt, self.rule, self.pol, self.staff, self.home,
            self.homeexit, self.deaf, self.hp, self.timer, self.turn_t, self.hold, self.cool, self.ang, self.v0b,
            self.nzx, self.nzy, self.nzd, self.ztx, self.zty, self.zhas, self.hdx, self.hdy,
            self.t_alert, self.t_out, self.t_bit, self.out_exit,
            self.obst, self.dwall, self.gwx, self.gwy, self.m.exit_fields, self.exit_anchor, self.m.store_fields,
            self.store_open, self.cell_store, self.m.exit_id, self.m.staff_exit, self.m.staff_field, self.centroid,
            self.alarm_store, self.counters, self.rho, self.prs, self.pe, self.pmax, self.t_inj, self.fstats)
        self._grilles()

    def counts(self):
        c = np.bincount(self.st, minlength=12)
        latent = int(np.sum((self.turn_t < 1e17) & ~np.isin(self.st, (ZOMBIE, DEAD, ZOUT))))
        return [self.t] + c.tolist() + [latent, int(self.counters[0]), int(self.counters[1]),
                                        int(np.sum(self.store_open == 0))]

    def run(self, t_end=None, every=10.0, quiet_stop=True):
        t_end = t_end or self.p["T_END"]
        while self.t < t_end - 1e-6:
            self.step_seconds(1.0)
            if self.record:
                self.frames.append((self.t, self.x.astype(np.float32).copy(), self.y.astype(np.float32).copy(),
                                    self.st.astype(np.int8).copy(), (self.turn_t < 1e17).copy(),
                                    self.store_open.copy()))
            if int(round(self.t)) % int(every) == 0:
                self.series.append(self.counts())
            if quiet_stop and self.done():
                break
        return self.result()

    def done(self):
        """Nothing can change any more: no zombie can reach a living person and nobody is latent."""
        if np.any(self.st == ZWAIT):
            return False
        alive = np.isin(self.st, (UNAWARE, RUN, HIDE_GO, HIDDEN, FREEZE, STAFF_GO, INJURED))
        latent = np.any((self.turn_t < 1e17) & alive)
        zombies = np.any(self.st == ZOMBIE)
        moving = np.any(np.isin(self.st, (RUN, HIDE_GO, FREEZE, STAFF_GO, UNAWARE)))
        return not latent and not moving and (not zombies or not np.any(alive))

    def result(self):
        st = self.st
        bitten = self.turn_t < 1e17
        ever_bitten = np.isfinite(self.t_bit)
        humans = self.is_human
        injured = np.isfinite(self.t_inj)
        inside = self._inside()
        zm = st == ZOMBIE
        besieged_store = np.zeros(len(self.store_open), bool)
        for k in range(len(self.store_open)):
            if self.store_open[k] == 0 and zm.any():
                besieged_store[k] = np.min(np.hypot(self.x[zm] - self.front[k, 0],
                                                    self.y[zm] - self.front[k, 1])) < self.p["SIEGE_R"]
        hid = (st == HIDDEN) & ~ever_bitten & humans
        besieged = hid & (inside >= 0) & besieged_store[np.clip(inside, 0, None)]
        escaped_clean = (st == ESCAPED) & ~ever_bitten
        hidden_clean = (st == HIDDEN) & ~ever_bitten
        out = {
            "world": self.world, "zombie": self.zombie, "seed": self.seed, "t_end": self.t, "N": int(humans.sum()),
            "escaped_clean": int(np.sum(escaped_clean)), "hidden_clean": int(np.sum(hidden_clean)),
            "survivors": int(np.sum(escaped_clean | hidden_clean | (np.isin(st, (UNAWARE, RUN, HIDE_GO, FREEZE,
                                                                                  STAFF_GO)) & ~ever_bitten))),
            "escaped_bitten": int(np.sum((st == ESCAPED) & ever_bitten)),
            "injured": int(np.sum(injured & humans)), "injured_then_bitten": int(np.sum(injured & ever_bitten)),
            "besieged": int(np.sum(besieged)), "stores_besieged": int(besieged_store.sum()),
            "max_pressure_Npm": float(self.fstats[0]), "max_density": float(self.fstats[1] / self.p["BODY_AREA"]),
            "max_occupancy": float(self.fstats[1]),
            "person_s_over_crit": float(self.fstats[2]), "max_density_at": [float(v) for v in self.fstats[3:6]],
            "horde_in": int(np.sum(~humans & (st != ZWAIT))) - int(self.p["PATIENT_ZERO"]),
            "final_states": {STATE_NAMES[k]: int(v) for k, v in enumerate(np.bincount(st[humans], minlength=12)) if v},
            "t_alert_median": float(np.median(self.t_alert[humans][np.isfinite(self.t_alert[humans])]))
            if np.isfinite(self.t_alert[humans]).any() else None,
            "never_alerted": int(np.sum(~np.isfinite(self.t_alert[humans]))),
            "survived_aware": int(np.sum((escaped_clean | hidden_clean) & np.isfinite(self.t_alert) & humans)),
            "left_unaware": int(np.sum(escaped_clean & ~np.isfinite(self.t_alert) & humans)),
            "injured_not_bitten": int(np.sum(injured & ~ever_bitten & humans)),
            "bitten_alive_end": int(np.sum(ever_bitten & humans & ~np.isin(st, (ZOMBIE, DEAD, ZOUT, ESCAPED)))),
            "turned": int(self.counters[3]), "bites": int(self.counters[0]), "zombies_killed": int(self.counters[1]),
            "break_free": int(self.counters[2]), "zombies_now": int(np.sum(st == ZOMBIE)),
            "zombies_out": int(np.sum(st == ZOUT)), "stores_closed": int(np.sum(self.store_open == 0)),
            "stores_breached": int(sum(1 for k in range(len(self.store_open)) if self.store_open[k] == 0 and np.any(
                (st == ZOMBIE) & (self._inside() == k)))),
            "named": {n: {"state": STATE_NAMES[st[i]], "bitten": bool(ever_bitten[i]),
                          "t_alert": float(self.t_alert[i]), "t_out": float(self.t_out[i]),
                          "t_bit": float(self.t_bit[i])} for n, i in self.named_idx.items()},
            "series": self.series,
        }
        return out

    def _inside(self):
        iy = ((self.y - self.m.y0) / P.CELL).astype(int).clip(0, self.ny - 1)
        ix = ((self.x - self.m.x0) / P.CELL).astype(int).clip(0, self.nx - 1)
        return self.cell_store[iy, ix]
