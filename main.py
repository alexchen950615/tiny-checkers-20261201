import os, sys, json
from urllib.request import Request, urlopen
from urllib.error import HTTPError

U = os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
F = "abcdefgh"
M = {"b": 1, "B": 2, "w": -1, "W": -2, ".": 0}

# Neighbour tables. JM[i][land] = jumped square; ST[i] = 4 diagonal
# neighbours in order up-left, up-right, down-left, down-right (up = +rank).
JM = {}
ST = {}
for i in range(32):
    r = i // 4
    f = (i % 4) * 2 + r % 2
    jm = {}
    st = []
    for df, dr in ((-1, 1), (1, 1), (-1, -1), (1, -1)):
        nf, nr = f + df, r + dr
        if 0 <= nf < 8 and 0 <= nr < 8:
            j = nr * 4 + (nf - nr % 2) // 2
            st.append(j)
            lf, lr = f + 2 * df, r + 2 * dr
            if 0 <= lf < 8 and 0 <= lr < 8:
                jm[lr * 4 + (lf - lr % 2) // 2] = j
    JM[i] = jm
    ST[i] = st

TT = {}
KIL = [[] for _ in range(64)]
HS = {}
N = [0]
BUD = [8000]


class AB(Exception):
    pass


def caps(b, s, i, p, path, out):
    anyj = False
    for land, mid in JM[i].items():
        if b[mid] * s < 0 and not b[land]:
            anyj = True
            q = path + [land]
            r = land // 4
            if abs(p) == 1 and (r == 7 if s > 0 else r == 0):
                out.append(tuple(q))
                continue
            v = b[mid]
            b[mid] = 0
            b[i] = 0
            b[land] = p
            caps(b, s, land, p, q, out)
            b[mid] = v
            b[i] = p
            b[land] = 0
    if not anyj and len(path) > 1:
        out.append(tuple(path))


def gen(b, s):
    out = []
    for i, p in enumerate(b):
        if p * s > 0:
            caps(b, s, i, p, [i], out)
    if out:
        return out
    for i, p in enumerate(b):
        if p * s > 0:
            ds = ST[i] if abs(p) == 2 else (ST[i][:2] if s > 0 else ST[i][2:])
            for j in ds:
                if not b[j]:
                    out.append((i, j))
    return out


def ev(b, s):
    m = 0
    n = 0
    for i, p in enumerate(b):
        if p:
            n += 1
            r = i // 4
            f = (i % 4) * 2 + r % 2
            c = min(f, 7 - f)
            if abs(p) == 1:
                adv = r if p > 0 else 7 - r
                v = 100 + adv * 6 + c * 3
                if (p > 0 and r == 0) or (p < 0 and r == 7):
                    v += 4
            else:
                v = 175 + (3 - abs(r - 3)) * 2 + c * 2
            m += v if p > 0 else -v
    m += m * (24 - n) // 40
    return m * s


def apply(b, m, s):
    a = m[0]
    p = b[a]
    b[a] = 0
    un = [(a, p)]
    for x, y in zip(m, m[1:]):
        if abs(y // 4 - x // 4) == 2:
            mid = JM[x][y]
            un.append((mid, b[mid]))
            b[mid] = 0
    l = m[-1]
    if abs(p) == 1 and (l // 4 == 7 if s > 0 else l // 4 == 0):
        p *= 2
    un.append((l, 0))
    b[l] = p
    return un


def undo(b, un):
    for i, v in un:
        b[i] = v


def order(mv, b, s, ttm, pl):
    def sc(m):
        if m == ttm:
            return 1000000
        v = 0
        if abs(m[1] // 4 - m[0] // 4) == 2:
            v += abs(b[JM[m[0]][m[1]]]) * 100
        l = m[-1]
        if abs(b[m[0]]) == 1 and (l // 4 == 7 if s > 0 else l // 4 == 0):
            v += 500
        if m in KIL[pl]:
            v += 400
        return v + HS.get((m[0], m[-1]), 0)
    return sorted(mv, key=sc, reverse=True)


def qs(b, s, a, be, pl):
    N[0] += 1
    if N[0] > BUD[0]:
        raise AB
    st = ev(b, s)
    if st >= be:
        return be
    if st > a:
        a = st
    if pl > 24:
        return a
    mv = gen(b, s)
    if not mv:
        return -100000 + pl
    cp = [m for m in mv if abs(m[1] // 4 - m[0] // 4) == 2]
    if not cp:
        return a
    for m in order(cp, b, s, None, pl):
        un = apply(b, m, s)
        try:
            sc = -qs(b, -s, -be, -a, pl + 1)
        except AB:
            undo(b, un)
            raise
        undo(b, un)
        if sc > a:
            a = sc
            if a >= be:
                break
    return a


def srch(b, s, d, a, be, pl):
    N[0] += 1
    if N[0] > BUD[0]:
        raise AB
    if d <= 0:
        return qs(b, s, a, be, pl)
    key = (tuple(b), s)
    e = TT.get(key)
    ttm = None
    if e and e[0] >= d:
        sc = e[1]
        if e[2] == 0:
            return sc
        if e[2] == 1 and sc >= be:
            return sc
        if e[2] == 2 and sc <= a:
            return sc
        ttm = e[3]
    mv = gen(b, s)
    if not mv:
        return -100000 + pl
    best = -1000000
    bm = None
    fl = 2
    for m in order(mv, b, s, ttm, pl):
        un = apply(b, m, s)
        try:
            sc = -srch(b, -s, d - 1, -be, -a, pl + 1)
        except AB:
            undo(b, un)
            raise
        undo(b, un)
        if sc > best:
            best = sc
            bm = m
        if sc > a:
            a = sc
            fl = 0
        if a >= be:
            fl = 1
            if len(m) == 2:
                if m not in KIL[pl]:
                    KIL[pl] = [m] + KIL[pl][:1]
                HS[(m[0], m[-1])] = HS.get((m[0], m[-1]), 0) + d * d
            break
    TT[key] = (d, best, fl, bm)
    return best


def choose(b, s):
    mv = gen(b, s)
    if len(mv) == 1:
        return mv[0]
    np = sum(1 for p in b if p)
    BUD[0] = 20000 if np > 14 else 40000 if np > 9 else 80000
    order_mv = mv
    bestm = mv[0]
    for d in range(1, 13):
        try:
            N[0] = 0
            scs = []
            a = -1000000
            for m in order_mv:
                un = apply(b, m, s)
                try:
                    sc = -srch(b, -s, d - 1, -1000000, -a, 1)
                except AB:
                    undo(b, un)
                    raise
                undo(b, un)
                scs.append((sc, m))
                if sc > a:
                    a = sc
            scs.sort(key=lambda t: t[0], reverse=True)
            order_mv = [m for _, m in scs]
            bestm = order_mv[0]
        except AB:
            break
    return bestm


def sqname(i):
    return F[(i % 4) * 2 + (i // 4) % 2] + str(i // 4 + 1)


def post(p, body):
    req = Request(U + p, data=json.dumps(body).encode(),
                  headers={"content-type": "application/json"})
    try:
        with urlopen(req) as r:
            return json.load(r)
    except HTTPError as e:
        return {"status": "err", "code": e.code}


while True:
    g = post("/game", {})
    if g.get("status") == "done":
        break
    while g.get("status") == "your_move":
        parts = g["position"].split()
        b = [M[c] for c in parts[0]]
        s = 1 if parts[1] == "b" else -1
        legal = g["legal_moves"]
        if len(legal) == 1:
            mv = legal[0]
        else:
            mv = "".join(sqname(i) for i in choose(b, s))
            if mv not in legal:
                mv = legal[0]
        g = post("/move", {"game": g["game"], "move": mv})
        if g.get("status") == "err":
            g = post("/move", {"game": g["game"], "move": legal[0]})
    print(f"game {g.get('game')}: {g.get('outcome')} by {g.get('reason')}",
          file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, "
      f"{g.get('losses')} lost", file=sys.stderr)
