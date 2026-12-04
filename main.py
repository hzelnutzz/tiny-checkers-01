import json, os, time, urllib.request as u
def post(p, o):
    q = u.Request(URL + p, json.dumps(o).encode(), {'Content-Type': 'application/json'})
    return json.loads(u.urlopen(q).read())
URL = os.environ['MAKEFUN_ENV_URL']
DIRS = ((1, -1), (1, 1), (-1, -1), (-1, 1))
DIRS_OF = {'b': (0, 1), 'w': (2, 3), 'B': (0, 1, 2, 3), 'W': (0, 1, 2, 3)}
ENEMIES = {'b': 'wW', 'B': 'wW', 'w': 'bB', 'W': 'bB'}
CROWN = {'b': 7, 'w': 0}
NAMES = [chr(97 + (i & 3) * 2 + (i >> 2 & 1)) + chr(49 + (i >> 2)) for i in range(32)]
INDEX = {q: i for i, q in enumerate(NAMES)}
STEP, JUMP, MID = [], [], [[0] * 32 for _ in range(32)]
for i in range(32):
    r, f = i >> 2, (i & 3) * 2 + (i >> 2 & 1)
    ns, ms = [], []
    for dr, df in DIRS:
        r2, f2 = r + dr, f + df
        ns.append(r2 * 4 + (f2 >> 1) if 0 <= r2 < 8 and 0 <= f2 < 8 else -1)
        r3, f3 = r + 2 * dr, f + 2 * df
        ms.append(r3 * 4 + (f3 >> 1) if 0 <= r3 < 8 and 0 <= f3 < 8 else -1)
    STEP.append(tuple(ns)); JUMP.append(tuple(ms))
    for d in range(4):
        if ns[d] >= 0 and ms[d] >= 0: MID[i][ms[d]] = ns[d]
KX = [8-abs((i>>2)-3.5)-abs((i&3)*2+((i>>2)&1)-3.5) for i in range(32)]
MAN_ROW = [100 + 4 * (i >> 2) + (6 if i < 4 else 0) for i in range(32)]
VALUE = {'b': MAN_ROW, 'B': [150 + k for k in KX], 'w': [-v for v in MAN_ROW[::-1]], 'W': [-150 - k for k in KX], '.': [0] * 32}
def jp(b, i, p, o, h):
    x = 0
    for d in DIRS_OF[p]:
        e = STEP[i][d]
        if e >= 0 and b[e] in ENEMIES[p]:
            t = JUMP[i][d]
            if t >= 0 and b[t] == '.':
                x = 1
                c = b[:]
                c[i] = '.'; c[e] = '-'
                if p in CROWN and t >> 2 == CROWN[p]: o.append(h + [t])
                else: jp(c, t, p, o, h + [t])
    if not x: o.append(h)
def gm(b, s):
    ca, qu = [], []
    own = 'bB' if s == 'b' else 'wW'
    for i in range(32):
        p = b[i]
        if p in own:
            js = []
            jp(b, i, p, js, [i])
            js = [q for q in js if len(q) > 1]
            if js: ca += js
            elif not ca:
                for d in DIRS_OF[p]:
                    t = STEP[i][d]
                    if t >= 0 and b[t] == '.': qu.append([i, t])
    return (ca, 1) if ca else (qu, 0)
def put(b, m):
    p = b[m[0]]
    b[m[0]] = '.'
    for a, t in zip(m, m[1:]):
        q = MID[a][t]
        if q: b[q] = '.'
    if p in CROWN and m[-1] >> 2 == CROWN[p]: p = p.upper()
    b[m[-1]] = p
def ev(b, s):
    v = 0
    for i, p in enumerate(b):
        if p != '.': v += VALUE[p][i]
    return v if s == 'b' else -v
class X(Exception): pass
CAP = 40000
N = 0
def sh(b, s, d, a, be):
    global N
    N += 1
    if N > CAP: raise X()
    ms, cp = gm(b, s)
    if not ms: return -99999 - d
    if d < 1 and not cp: return ev(b, s)
    ms.sort(key=len, reverse=True)
    bb = -1000000
    for m in ms:
        c = b[:]
        put(c, m)
        v = -sh(c, 'w' if s == 'b' else 'b', d-(1-cp), -be, -a)
        if v > bb: bb = v
        if v > a:
            a = v
            if a >= be: break
    return bb
def best(b, s, lg):
    global N
    if len(lg) == 1: return lg[0]
    ms = sorted(zip(lg, [[INDEX[q[j:j+2]] for j in range(0, len(q), 2)] for q in lg]), key=lambda x: -len(x[1]))
    N = 0
    bm = lg[0]
    for d in range(1, 22):
        try:
            a = -1000000
            cb, cv = lg[0], -1000000
            for mv, m in ms:
                c = b[:]
                put(c, m)
                v = -sh(c, 'w' if s == 'b' else 'b', d - 1, -1000000, -a)
                if v > cv: cv, cb = v, mv
                if v > a: a = v
            bm = cb
            if cv > 90000: break
        except X:
            break
    return bm
while 1:
    g = post('/game', {})
    st = g.get('status')
    if st == 'done': break
    if st == 'your_move':
        lm = g.get('legal_moves') or []
        if lm:
            w = g['position'].split()
            post('/move', {'game': g['game'], 'move': best(list(w[0]), w[1], lm)})
        else:
            post('/resign', {'game': g['game']})
    else:
        time.sleep(0.3)
