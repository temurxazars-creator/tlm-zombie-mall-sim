"""Video 5: the mall as a raster.  Real outline (OSM, A7) + simplified interior (D2, ASSUMED, said on screen).

Region ids: 0 outside, 1 public (spine, courts, cross corridors), 2 service corridor (staff only),
10-13 anchors (W, E, N, S), 100+ stores.  Walls are the boundary cells between regions; doors are carved back in.
Fields (geodesic metres, Dijkstra on 8 neighbours) are cached in data/mall/layout_v1.npz.
"""
import json
import math
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage
from scipy.sparse import csgraph, csr_matrix

from . import zm_params as P

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT.parent / "data" / "mall" / "layout_v1.npz"
INF = np.float32(1e9)
ANCHORS = {10: "West", 11: "East", 12: "North", 13: "South"}


# ---------------------------------------------------------------------------------------------------------------------
_GRAPHS = {}


def _graph(walk, cell):
    """Sparse 8-neighbour graph of walkable cells (no corner cutting), cached per mask."""
    key = (walk.shape, hash(walk.tobytes()), cell)
    if key in _GRAPHS:
        return _GRAPHS[key]
    ny, nx = walk.shape
    idx = np.arange(ny * nx).reshape(ny, nx)
    rows, cols, wts = [], [], []
    for dy, dx in ((0, 1), (1, 0), (1, 1), (1, -1)):
        ys, xs = np.nonzero(walk)
        yy, xx = ys + dy, xs + dx
        ok = (yy >= 0) & (yy < ny) & (xx >= 0) & (xx < nx)
        ys, xs, yy, xx = ys[ok], xs[ok], yy[ok], xx[ok]
        ok = walk[yy, xx]
        if dy and dx:
            ok &= walk[ys, xx] & walk[yy, xs]
        ys, xs, yy, xx = ys[ok], xs[ok], yy[ok], xx[ok]
        rows.append(idx[ys, xs]); cols.append(idx[yy, xx])
        wts.append(np.full(len(ys), cell * (1.4142135 if dy and dx else 1.0), np.float32))
    r, c_, w = np.concatenate(rows), np.concatenate(cols), np.concatenate(wts)
    G = csr_matrix((np.r_[w, w], (np.r_[r, c_], np.r_[c_, r])), shape=(ny * nx, ny * nx))
    _GRAPHS.clear()
    _GRAPHS[key] = G
    return G


def dijkstra(walk, sources, cell):
    """Multi-source geodesic distance (m) on an 8-connected grid; walk[y, x] bool, sources = flat indices."""
    if len(sources) == 0:
        return np.full(walk.shape, 1e9, np.float32)
    d = csgraph.dijkstra(_graph(walk, cell), directed=False, indices=sources, min_only=True)
    d[~np.isfinite(d)] = 1e9
    return d.astype(np.float32).reshape(walk.shape)


def _segment_cells(cells, centre, half, axis):
    """Cells of a boundary set whose coordinate along `axis` is within `half` of centre."""
    return cells[np.abs(cells[:, axis] - centre) <= half]


class Mall:
    """Geometry in metres: x along the long axis, y across; grid index [iy, ix], iy = 0 at the smallest y."""

    def __init__(self):
        Q = np.load(ROOT / P.OUTLINE_NPY) if not Path(P.OUTLINE_NPY).is_absolute() else np.load(P.OUTLINE_NPY)
        self.outline = Q
        c = P.CELL
        self.x0, self.y0 = Q[:, 0].min() - 3, Q[:, 1].min() - 3
        self.nx = int((Q[:, 0].max() + 3 - self.x0) / c) + 1
        self.ny = int((Q[:, 1].max() + 3 - self.y0) / c) + 1
        if CACHE.exists():
            z = np.load(CACHE)   # our own cache: plain arrays, meta as a JSON string (no pickle)
            for k in z.files:
                setattr(self, k, z[k])
            self.meta = json.loads(str(z["meta_json"]))
            self.meta["stores"] = {int(k): v for k, v in self.meta["stores"].items()}
            return
        self._build()
        self._fields()
        np.savez_compressed(CACHE, **{k: getattr(self, k) for k in self._saved}, meta_json=np.array(json.dumps(self.meta)))

    # -- coordinates ---------------------------------------------------------------------------------------------
    def xs(self):
        return self.x0 + (np.arange(self.nx) + 0.5) * P.CELL

    def ys(self):
        return self.y0 + (np.arange(self.ny) + 0.5) * P.CELL

    def cell_of(self, x, y):
        return int((y - self.y0) / P.CELL), int((x - self.x0) / P.CELL)

    # -- build ---------------------------------------------------------------------------------------------------
    def _build(self):
        c, nx, ny = P.CELL, self.nx, self.ny
        img = Image.new("L", (nx, ny), 0)
        ImageDraw.Draw(img).polygon([((x - self.x0) / c, (y - self.y0) / c) for x, y in self.outline], fill=1)
        inside = np.array(img, dtype=bool)
        X, Y = np.meshgrid(self.xs(), self.ys())
        reg = np.zeros((ny, nx), np.int16)
        reg[inside] = -1   # unassigned inside

        # anchors (ASSUMED placement on the real outline's ends and the two centre bumps)
        reg[inside & (X < -158)] = 10
        reg[inside & (X > 168)] = 11
        reg[inside & (Y > 40) & (X > -30) & (X < 50)] = 12
        reg[inside & (Y < -40) & (X > -45) & (X < 50)] = 13

        # public: spine, courts, cross corridors
        pub = (X >= P.SPINE_X[0]) & (X <= P.SPINE_X[1]) & (Y >= P.SPINE_Y[0]) & (Y <= P.SPINE_Y[1])
        cy = 0.5 * (P.SPINE_Y[0] + P.SPINE_Y[1])
        for cx in P.COURTS_X:
            pub |= (np.abs(X - cx) <= P.COURT_HALF) & (np.abs(Y - cy) <= P.COURT_HALF)
            pub |= (np.abs(X - cx) <= P.CROSS_W / 2) & inside & (reg == -1)
        pub &= inside & (reg == -1)
        reg[pub] = 1

        # service strip along the outer wall, behind the stores
        din = ndimage.distance_transform_edt(inside) * c
        serv = inside & (din <= P.SERVICE_W + c) & (reg == -1)
        reg[serv] = 2

        # stores: split the rest by side and by frontage widths
        rng = np.random.default_rng(2026)
        cuts, x = [], -158.0
        while x < 168:
            cuts.append(x)
            x += rng.uniform(*P.STORE_W)
        cuts.append(168.0)
        sid = 100
        rest = inside & (reg == -1)
        for side in (Y > cy, Y <= cy):
            for a, b in zip(cuts[:-1], cuts[1:]):
                m = rest & side & (X >= a) & (X < b)
                lab, n = ndimage.label(m)
                for k in range(1, n + 1):
                    mk = lab == k
                    if mk.sum() * c * c < 60:      # fragment: back of house
                        reg[mk] = 2
                        continue
                    reg[mk] = sid
                    sid += 1
        self.n_stores = sid - 100

        # walls: any cell whose 4-neighbour has another region
        wall = np.zeros_like(inside)
        for sh in ((0, 1), (0, -1), (1, 0), (-1, 0)):
            nb = np.roll(reg, sh, axis=(0, 1))
            wall |= (reg != nb) & (reg != 0)
        walk = (reg != 0) & ~wall

        door_store = np.full((ny, nx), -1, np.int16)    # grille cells: region id of the store / anchor
        exit_id = np.full((ny, nx), -1, np.int16)       # public exits
        staff_door = np.zeros((ny, nx), bool)
        staff_exit = np.zeros((ny, nx), bool)
        meta = {"stores": {}, "exits": [], "staff_exits": []}

        def carve(mask_cells, store=None, ex=None, staff=False, sexit=False):
            for (iy, ix) in mask_cells:
                for yy in range(iy - 1, iy + 2):
                    for xx in range(ix - 1, ix + 2):
                        if 0 <= yy < ny and 0 <= xx < nx and wall[yy, xx] and reg[yy, xx] != 0:
                            walk[yy, xx] = True
                            if store is not None:
                                door_store[yy, xx] = store
                            if staff:
                                staff_door[yy, xx] = True
                walk[iy, ix] = True
                if store is not None:
                    door_store[iy, ix] = store
                if ex is not None:
                    exit_id[iy, ix] = ex
                if staff:
                    staff_door[iy, ix] = True
                if sexit:
                    staff_exit[iy, ix] = True

        def contact(a_mask, b_mask):
            """Cells of a_mask's wall that touch b_mask (4-neighbour)."""
            t = np.zeros_like(a_mask)
            for sh in ((0, 1), (0, -1), (1, 0), (-1, 0)):
                t |= np.roll(b_mask, sh, axis=(0, 1))
            return np.argwhere(a_mask & t)

        regpub = reg == 1
        # storefronts (stores and anchors) on the public side
        for s in list(range(100, sid)) + list(ANCHORS):
            ms = reg == s
            cc = contact(ms & wall, regpub)
            if len(cc) == 0:
                continue
            horiz = np.ptp(cc[:, 1]) >= np.ptp(cc[:, 0])
            axis = 1 if horiz else 0
            centre = np.median(cc[:, axis])
            half = (12.0 if s in ANCHORS else P.STOREFRONT_W) / 2 / c
            seg = _segment_cells(cc, centre, half, axis)
            carve(seg, store=s)
            front = seg.mean(0)
            meta["stores"][s] = {"front_iyx": front.tolist(), "area_m2": float(ms.sum() * c * c),
                                 "name": ANCHORS.get(s, f"Store {s - 99}")}
            # staff door to the service strip
            sc = contact(ms & wall, reg == 2)
            if len(sc) and s not in ANCHORS:
                ax2 = 1 if np.ptp(sc[:, 1]) >= np.ptp(sc[:, 0]) else 0
                carve(_segment_cells(sc, np.median(sc[:, ax2]), P.STAFF_DOOR_W / 2 / c, ax2), staff=True)

        out = reg == 0
        ex = 0
        # mall entrances at the outer ends of the cross corridors (public region touching outside)
        lab, n = ndimage.label(regpub & ndimage.binary_dilation(out, iterations=2))
        for k in range(1, n + 1):
            cells = np.argwhere(lab == k)
            if len(cells) * c < 2:
                continue
            carve(cells, ex=ex)
            meta["exits"].append({"id": ex, "kind": "entrance", "iyx": cells.mean(0).tolist()})
            ex += 1
        # anchor exterior doors (ASSUMED: W and E two each, N and S one)
        targets = {10: [(-1e9, cy), (-180, 1e9)], 11: [(1e9, cy), (200, -1e9)], 12: [(10, 1e9)], 13: [(0, -1e9)]}
        for a, pts in targets.items():
            cc = contact((reg == a) & wall, out)
            if len(cc) == 0:
                continue
            xy = np.c_[self.x0 + (cc[:, 1] + 0.5) * c, self.y0 + (cc[:, 0] + 0.5) * c]
            for tx, ty in pts:
                k = np.argmin(np.hypot(np.clip(xy[:, 0] - tx, -1e5, 1e5), np.clip(xy[:, 1] - ty, -1e5, 1e5)))
                ref = xy[k]
                seg = cc[np.hypot(xy[:, 0] - ref[0], xy[:, 1] - ref[1]) <= P.EXIT_W / 2]
                carve(seg, ex=ex)
                meta["exits"].append({"id": ex, "kind": f"{ANCHORS[a]} anchor door", "iyx": seg.mean(0).tolist()})
                ex += 1
        self.n_exits = ex
        # service exits: one per service component, where it touches the outside nearest its middle
        lab, n = ndimage.label((reg == 2) & walk)
        for k in range(1, n + 1):
            comp = lab == k
            cc = contact(comp, ndimage.binary_dilation(out, iterations=2))   # a wall cell sits between
            if len(cc) < 4 or comp.sum() * c * c < 40:
                continue
            mid = np.argwhere(comp).mean(0)
            j = np.argmin(np.hypot(cc[:, 0] - mid[0], cc[:, 1] - mid[1]))
            seg = cc[np.hypot(cc[:, 0] - cc[j, 0], cc[:, 1] - cc[j, 1]) <= 1.0 / c]
            carve(seg, sexit=True)
            meta["staff_exits"].append(seg.mean(0).tolist())

        serv_walk = (reg == 2) & walk
        self.reg, self.wall, self.inside = reg, wall, inside
        self.walk_pub = walk & ~serv_walk & ~staff_door & ~staff_exit
        self.walk_staff = walk.copy()
        self.door_store, self.exit_id, self.staff_door, self.staff_exit = door_store, exit_id, staff_door, staff_exit
        self.meta = meta

    def _fields(self):
        flat = lambda m: np.flatnonzero(m.ravel()).astype(np.int64)
        hide_ids = sorted(self.meta["stores"])
        F = np.zeros((len(hide_ids), self.ny, self.nx), np.float32)
        for k, s in enumerate(hide_ids):
            tgt = (self.reg == s) & self.walk_pub & (self.door_store < 0)
            F[k] = dijkstra(self.walk_pub, flat(tgt), P.CELL)
        E = np.zeros((self.n_exits, self.ny, self.nx), np.float32)
        for e in range(self.n_exits):
            E[e] = dijkstra(self.walk_pub, flat(self.exit_id == e), P.CELL)
        self.store_fields, self.store_ids = F, np.array(hide_ids)
        self.exit_fields = E
        self.staff_field = dijkstra(self.walk_staff, flat(self.staff_exit | (self.exit_id >= 0)), P.CELL)
        self._saved = ["reg", "wall", "inside", "walk_pub", "walk_staff", "door_store", "exit_id", "staff_door",
                       "staff_exit", "store_fields", "store_ids", "exit_fields", "staff_field", "n_stores", "n_exits"]

    # -- quick look ------------------------------------------------------------------------------------------------
    def draw(self, path, scale=4):
        col = np.full((self.ny, self.nx, 3), 255, np.uint8)
        col[self.inside] = (235, 228, 210)
        col[self.reg == 1] = (250, 247, 238)
        col[self.reg == 2] = (205, 200, 190)
        col[(self.reg >= 10) & (self.reg < 20)] = (225, 215, 195)
        col[self.wall & ~self.walk_staff] = (60, 55, 50)
        col[self.door_store >= 0] = (180, 120, 60)
        col[self.exit_id >= 0] = (40, 140, 60)
        col[self.staff_door] = (120, 120, 200)
        col[self.staff_exit] = (60, 60, 200)
        im = Image.fromarray(col[::-1]).resize((self.nx * scale // 2, self.ny * scale // 2), Image.NEAREST)
        im.save(path)
        return im
