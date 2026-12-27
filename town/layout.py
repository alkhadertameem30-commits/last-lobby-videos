"""Maplewick: one map for the simulation, the 3D town and the camera. Units ~ 1 m. Buildings face -y (yaw 0) or -x (yaw -90)."""
import math, random, json
H_, V_ = (-36, 0, 36), (-52, -8, 36)            # streets along x at these y, along y at these x
X0, X1, Y0, Y1 = -92, 176, -66, 72; RIV = (82, 100); BR = 5.0   # river between these x, bridge on Main Street (y=0)
COL = [(-90, -58.5), (-45.5, -14.5), (-1.5, 29.5), (42.5, 78)]; ROW = [(-62, -42.5), (-29.5, -6.5), (6.5, 29.5), (42.5, 68)]
AZ, EL = math.radians(-118), math.radians(37); RT = (-math.sin(AZ), math.cos(AZ)); FX, FY = -math.cos(AZ)*math.cos(EL), -math.sin(AZ)*math.cos(EL); FZ = -math.sin(EL)
UP = (-math.cos(AZ)*math.sin(EL), -math.sin(AZ)*math.sin(EL), math.cos(EL))
def scr(x, y, z=0.): return x*RT[0]+y*RT[1], x*UP[0]+y*UP[1]+z*UP[2]         # right, up on the screen in units
def dep(x, y, z=0.): return x*FX+y*FY+z*FZ                                   # away from the camera
R = random.Random(21); B = []
def add(kind, name, x, y, w, d, yaw=0, **k):
    a = abs(yaw) > .7; b = dict(id=len(B), kind=kind, name=name, x=x, y=y, w=w, d=d, yaw=yaw, hx=(d if a else w)/2, hy=(w if a else d)/2, **k); b['door'] = (x-d/2-1.6, y) if a else (x+k.get('dx', -w*.22), y-d/2-1.6); B.append(b); return b
add('bakery', 'BAKERY', -21, 11.6, 10.5, 7, dx=-2.2); add('hospital', 'HOSPITAL', 60, 14.8, 17, 9.5, dx=0); add('school', 'SCHOOL', -31, 50.5, 20, 8, dx=0); add('hall', 'TOWN HALL', 14, 51, 15, 8, dx=0)
add('market', 'MARKET', 13, -23.6, 17, 9.5, dx=0); add('police', 'POLICE', 48.5, -25.4, 9, 7, dx=-1.8); add('barn', 'FARM', -74, -51, 11, 8, dx=0); add('mill', 'SAWMILL', 68, -51, 14, 9, dx=0)
SPEC = {b['kind']: b for b in B}; TOWER = (24.6, 25.0); FOUNT = (13.5, 15.5)
def free(x, y, hx, hy, m=1.6): return all(abs(x-b['x']) > hx+b['hx']+m or abs(y-b['y']) > hy+b['hy']+m for b in B)
def row(x0, x1, y, n, yaw=0):
    for i in range(n):
        x = x0+(x1-x0)*(i+.5)/n; w = R.choice((6.6, 7.3, 8.0))
        if free(x, y, w/2, 3): add('house', f'h{len(B)}', x, y, w, 6., yaw, style=R.randrange(6), seed=R.randrange(99))
def side(x, y0, y1, n):
    for i in range(n):
        y = y0+(y1-y0)*(i+.5)/n
        if free(x, y, 3, 3.6): add('house', f'h{len(B)}', x, y, R.choice((6.6, 7.3)), 6., -math.pi/2, style=R.randrange(6), seed=R.randrange(99))
for c, (a, b) in enumerate(COL):
    for r, (p, q) in enumerate(ROW):
        if (c, r) == (2, 2): continue
        if (c, r) == (0, 0): side(-60.8, p, q, 0); row(-66, -58.5, p+4, 1); continue
        n = 3; row(a, b, p+4.2, n); row(a+(3 if r % 2 else 0), b, q-4., n if (b-a) > 30 else 2)
nina = min((b for b in B if b['kind'] == 'house'), key=lambda b: (b['x']+38)**2+(b['y']-10.7)**2); nina['tag'] = 'nina'; gary = min((b for b in B if b['kind'] == 'house'), key=lambda b: (b['x']-48)**2+(b['y']+58)**2); gary['tag'] = 'gary'
def road(x, y, m=6.4): return any(abs(y-h) < m for h in H_) and x < 176 or any(abs(x-v) < m for v in V_) and Y0-60 < y < Y1+60
TREES = []; k = 0
while len(TREES) < 175 and k < 9000:            # trees in the gardens
    k += 1; x, y = R.uniform(-90, 79), R.uniform(-63, 69)
    if road(x, y, 7.6) or not free(x, y, .5, .5, 1.9) or (-1.5 < x < 29.5 and 6 < y < 30) or (x < -58 and y < -42) or any((x-a)**2+(y-b)**2 < 14 for a, b, *_ in TREES) or any(abs(x-b['x']) < b['hx']+1 and 0 < b['y']-b['hy']-y < 3.4 and not b['yaw'] for b in B): continue
    TREES.append((round(x, 2), round(y, 2), R.randrange(6), round(R.uniform(.85, 1.25), 2)))
for x, y in ((3.0, 11.5), (24.5, 10.6), (3.4, 25.5), (17.5, 27)): TREES.append((x, y, R.randrange(4), 1.1))
WOOD = []; k = 0
while len(WOOD) < 900 and k < 60000:            # the forest around the town
    k += 1; x, y = R.uniform(-190, 215), R.uniform(-185, 185); ins = -93 < x < 80 and -66 < y < 72
    if ins or 79 < x < 103 or (abs(y) < 7 and x > 78) or (abs(y) < 7 and x < -90) or any(abs(x-v) < 7 for v in V_) or any(abs(y-h) < 7 for h in H_) and x < 80 or (-96 < x < -58 and -100 < y < -40): continue
    if any((x-a)**2+(y-b)**2 < 20 for a, b, *_ in WOOD[-260:]): continue
    WOOD.append((round(x, 1), round(y, 1), R.randrange(6), round(R.uniform(1.0, 1.7), 2)))
LAMPS = [(x, y+q*5.6) for y in H_ for x in range(-88, 79, 16) for q in (-1, 1) if min(abs(x-v) for v in V_) > 7.5]
CELL = 2.; GX0, GY0, GW, GH = -92., -66., 98, 69     # simulation grid
def grid():
    g = []
    for j in range(GH):
        for i in range(GW):
            x, y = GX0+(i+.5)*CELL, GY0+(j+.5)*CELL; c = 1 if road(x, y, 6.2) or (-1.5 < x < 29.5 and 6 < y < 30) else 3
            if any(abs(x-b['x']) < b['hx']+.4 and abs(y-b['y']) < b['hy']+.4 for b in B) or abs(x-TOWER[0]) < 2.4 and abs(y-TOWER[1]) < 2.4 or math.hypot(x-FOUNT[0], y-FOUNT[1]) < 3.4: c = 0
            if RIV[0]-2 < x < RIV[1]+2 and abs(y) > BR: c = 0
            if x > RIV[1]-3: c = 0      # the truck closes the far end of the bridge
            g.append(c)
    return g
if __name__ == '__main__':
    g = grid(); n = {}; [n.__setitem__(b['kind'], n.get(b['kind'], 0)+1) for b in B]; print(len(B), 'buildings', n, 'trees', len(TREES), len(WOOD), 'nina', nina['id'], nina['x'], nina['y'], 'gary', gary['id'], gary['x'], gary['y'])
    with open('map.txt', 'w') as f:
        f.write(f'{GW} {GH} {len(B)}\n'); [f.write(' '.join(map(str, g[j*GW:(j+1)*GW]))+'\n') for j in range(GH)]
        for b in B:
            i, j = int((b['door'][0]-GX0)/CELL), int((b['door'][1]-GY0)/CELL); best = min(((a-i)**2+(c-j)**2, a, c) for a in range(GW) for c in range(GH) if g[c*GW+a]); f.write(f"{b['id']} {b['kind']} {best[1]} {best[2]} {b['x']} {b['y']}\n")
