"""Music for the zombie town film: 5 songs, each with its own instruments. python score.py part ... -> mu/<part>.mp3 (starts at the time in PARTS)"""
import sys, os, subprocess
sys.path.insert(0, '/home/claude/film'); A_ = sys.argv[1:]; sys.argv = ['x', 'n']
from music import *
import music as M
PR.update(acc=21, tuba=58, tpt=56, trem=44, nyl=24, brass=61, pad2=89, cello=42, ob=68, org=16, xyl=13, tim2=47, ep=4)
CH.update({'Gm': (7, 10, 14), 'Bb': (10, 14, 17), 'Eb': (3, 7, 10), 'D': (2, 6, 9), 'A': (9, 13, 16), 'E': (4, 8, 11), 'Em': (4, 7, 11), 'Bdim': (11, 14, 17), 'Cm': (0, 3, 7), 'Ab': (8, 12, 15), 'F2': (5, 7, 12), 'G7': (7, 11, 17), 'Dm7': (2, 5, 12)})
# Nina's theme (C Am F G), sneaky theme (Am), happy theme (C G Am F)
TH['n'] = [(76, 1), (79, 1), (84, 1.5), (83, .5), (81, 1), (79, 1), (76, 2), (77, 1), (81, 1), (84, 1.5), (81, .5), (79, 1), (77, .5), (76, .5), (74, 2)]
TH['s'] = [(69, .5), (72, .5), (76, .5), (75, 1), (72, .5), (71, 1), (69, .5), (72, .5), (74, .5), (72, 1), (68, 1.5), (69, .5), (72, .5), (76, .5), (77, 1), (76, .5), (74, 1), (72, .5), (71, .5), (72, .5), (71, 1), (69, 1.5)]
TH['h'] = [(79, .5), (81, .5), (84, 1), (84, .5), (81, .5), (79, 1), (83, .5), (81, .5), (79, 1), (74, 1), (79, 1), (81, .5), (84, .5), (88, 1), (86, .5), (84, .5), (81, 1), (81, .5), (79, .5), (77, 1), (81, .5), (79, .5), (77, 1)]
TH['p'] = [(72, .75), (76, .25), (79, 1), (76, 1), (79, 1), (84, .75), (83, .25), (81, 1), (79, 2), (77, .75), (79, .25), (81, 1), (77, 1), (81, 1), (79, .75), (77, .25), (76, 1), (74, 2)]
N_ = ['C', 'Am', 'F', 'G']; S_ = ['Am', 'E', 'Dm', 'E']; D_ = ['Am', 'F', 'Dm', 'E']
def dr(s, t0, t1, b, kick=1, sn=1, hat=1, v=1.):
    """soft drums, b = seconds per beat"""
    n = int((t1-t0)/b)
    for i in range(n):
        t = t0+i*b
        if kick and i % 2 == 0: s.note('drum', t, 36, .1, 74*v)
        if sn and i % 2 == 1: s.note('drum', t, 38 if sn == 1 else 37, .1, 58*v)
        if hat: [s.note('drum', t+k*b/2, 42, .05, (44 if k else 54)*v) for k in range(2)]
def tick(s, t0, t1, step=1., v=54): [s.note('drum', t0+i*step, 76 if i % 2 else 77, .1, v) for i in range(int((t1-t0)/step))]
def low(s, t0, t1, ch=('Am',), v=.5, bar=5., ins='slow'): s.sec(t0, t1, list(ch), bar, v, pad=ins)
def swell(s, t, ps, d, v=70, ins='slow'): s.hit(ins, t, ps, d, v)
def oom(s, t0, t1, prog, b, mel='acc', v=1.):
    P = prog; n = round((t1-t0)/(b*4)); q = (t1-t0)/n/4
    for i in range(n):
        c = CH[P[i % len(P)]]; T = t0+i*4*q
        for k in range(4):
            if k % 2 == 0: s.note('tuba', T+k*q, 36+(c[0] if k == 0 else c[2]-12) % 12+0, q*.7, 84*v); s.note('drum', T+k*q, 36, .1, 70*v)
            else: [s.note('acc2' if 0 else 'nyl', T+k*q, 60+x-(12 if x > 9 else 0), q*.4, 62*v) for x in c]; s.note('drum', T+k*q, 38, .1, 44*v)
    t = t0; i = 0; S = TH['p']
    while t < t1-.05: p, d = S[i % len(S)]; s.note(mel, t, p, min(d*q*.95, t1-t), 78*v); t += d*q; i += 1
def p1(z):          # 0 .. 219.5
    s = Song(219.5-z, 0)
    s.sec(0, 10.8, 'a', 1.8, .85, pluck='pizz', mel='marim', th='h', bass='bass', shaker=70); s.sec(10.9, 20.0, ['F', 'G', 'C', 'Am'], 1.52, .85, arp='harp', pluck='pizz', mel='clar', th='h', bass='bass', shaker=70); s.sec(20.0, 24.1, ['F', 'G'], 2.05, .8, pluck='pizz', arp='harp'); s.sec(24.2, 26.5, ['Am'], 2.3, .8, pad='str', bass='bsn'); s.hit('str', 26.6, (57, 60, 64, 69), 1., 62)
    s.sec(27.7, 33.2, ['C', 'F', 'C', 'G'], 1.375, .75, arp='harp', mel='clar', th='n', pad='slow'); s.sec(33.3, 37.4, ['C', 'Am'], 2.05, .7, arp='cel', mel='cel', th='n', pad='slow'); s.sec(37.5, 43.5, ['Am', 'E'], 3., .7, pad='str', arp='vib'); s.sec(43.7, 49.1, ['C', 'G'], 2.7, 1.05, arp='harp', pad='str', mel='horn', th='n', bass='bass'); s.hit('drum', 43.7, (49,), 2.4, 56); s.note('timp', 43.7, 36, 1.2, 80)
    s.hit('pizz', 49.35, (48, 60, 64), .3, 84); s.sec(51.1, 57.6, S_, 1.625, .8, pluck='pizz', mel='bsn', th='s', octv=0); s.sec(57.7, 61.5, ['Am', 'E'], .95, .9, pluck='pizz', bass='bsn', shaker=70); s.sec(61.6, 67.0, ['F', 'C'], 2.7, .7, arp='cel', pad='slow'); tick(s, 67.1, 70.6, .25, 50); s.sec(67.0, 70.7, ['Am'], 3.7, .55, pad='slow')
    s.hit('slow', 70.9, (45, 52, 57), 3.8, 54); s.sec(75.6, 83.7, ['C', 'F', 'C', 'G'], 2.02, .72, arp='harp', pad='slow', mel='clar', th='n'); s.sec(83.8, 101.0, ['F', 'C', 'G', 'C'], 1.72, .82, pluck='pizz', mel='clar', th='h', bass='bass'); s.sec(101.0, 114.2, N_, 1.65, .72, arp='cel', pad='slow', mel='vib', th='n')
    low(s, 114.4, 121.9, ('Am', 'E'), .7, 3.7, 'str'); [s.note('bsn', 114.6+i*1.2, 45-(i % 2), .8, 60) for i in range(5)]; s.hit('str', 120.6, (44, 50, 56, 59), .8, 86); low(s, 122.1, 125.8, ('Am',), .6, 3.7); s.hit('str', 124.75, (45, 51, 57, 60), 1.1, 74)
    s.sec(128.5, 143.4, S_, 1.86, .85, pluck='pizz', mel='bsn', th='s', shaker=70); s.sec(143.5, 149.6, ['C', 'F'], 1.52, .65, arp='cel', mel='vib', th='n'); s.hit('pizz', 151.7, (45, 48), .5, 60); s.sec(153.8, 160.0, ['F', 'G', 'F', 'G'], .775, .9, pluck='pizz', mel='marim', th='h', shaker=70); s.sec(160.1, 164.2, ['C', 'G'], 1.02, 1., pluck='pizz', mel='marim', th='h', bass='bsn', shaker=70)
    low(s, 164.4, 176.7, ('Am', 'F', 'Dm', 'E'), .62, 3.1, 'slow'); s.sec(169.1, 176.7, ['Am', 'E'], 1.9, .5, pluck='pizz'); s.sec(176.8, 188.8, S_, 1.7, .66, pluck='pizz', pad='slow', mel='vib', th='s')
    s.hit('timp', 189.0, (33,), 1., 84); s.hit('str', 189.0, (45, 52, 57), 1.8, 66); s.render(f'mu/p1')
def p2(z):          # 191.3 .. 293.5
    s = Song(293.5-191.3, 0); o = 191.3
    def S(a, b, *r, **k): s.sec(a-o, b-o, *r, **k)
    oom(s, .05, 194.0-o, ['C', 'G'], .33); S(194.0, 206.6, ['F', 'C', 'G', 'C'], 1.26, .55, pluck='pizz', bass='bass'); oom(s, 206.7-o, 216.4-o, ['C', 'F', 'G', 'C'], .345); s.hit('str', 216.5-o, (45, 51, 57, 60), 2.8, 70)
    S(219.8, 225.0, ['Am', 'F'], 2.6, .4, pad='slow'); S(225.2, 232.8, ['Am', 'F', 'C', 'G'], 1.9, .62, arp='piano', pad='slow', mel='cel', th='n'); S(232.9, 237.4, ['Dm', 'E'], 2.25, .66, pad='str', arp='piano'); s.hit('str', 237.9-o, (44, 50, 56, 59), 1.3, 84); S(239.4, 250.4, ['Am', 'F', 'Dm', 'E'], 2.75, .52, block='piano', pad='slow', mel='cel', th='n')
    s.hit('drum', 250.7-o, (49,), 2.4, 84); S(250.7, 264.4, ['Am', 'Am', 'F', 'E'], 1.142, 1.12, pluck='pizz', pad='str', bass='bass', mel='brass', th='m', shaker=70); dr(s, 250.7-o, 264.4-o, .2855, v=1.1); [s.note('timp', 250.7-o+i*.571, 45-(i % 4 == 3), .4, 84) for i in range(24)]
    s.hit('brass', 264.6-o, (45, 52, 57, 60), 2.6, 78); s.hit('timp', 264.6-o, (33,), 1.5, 96); s.hit('brass', 267.8-o, (44, 50, 56, 59), 2.4, 84); s.hit('timp', 267.8-o, (32,), 1.5, 100); S(270.5, 275.0, ['F', 'C', 'G', 'C'], 1.12, .75, pluck='pizz', mel='acc', th='p', bass='tuba'); s.hit('str', 275.1-o, (45, 51, 57), 1.2, 70); S(276.6, 286.4, ['Am', 'F', 'Dm', 'E'], 2.45, .7, pad='str', bass='bass', arp='piano')
    [s.hit('slow', t-o, c, 3.0, v) or s.hit('piano', t-o, tuple(x-12 for x in c[:2]), 3., v) for t, c, v in ((286.6, (45, 52, 57, 60), 62), (289.7, (41, 48, 53, 57), 58), (291.9, (40, 47, 52, 56), 54))]; s.render('mu/p2')
def p3(z):          # 293.5 .. 499
    o = 293.5; s = Song(499-o, 0)
    def S(a, b, *r, **k): s.sec(a-o, b-o, *r, **k)
    S(293.6, 303.6, ['Am', 'F'], 5., .5, pad='slow', arp='vib'); S(303.8, 319.6, S_, 1.97, .62, pluck='pizz', pad='slow', mel='bsn', th='s'); S(319.7, 329.4, ['F', 'C', 'G', 'C'], 1.62, .66, arp='harp', mel='clar', th='n', pad='slow'); S(329.5, 346.5, ['C', 'Am', 'F', 'G'], 2.12, .62, arp='piano', pad='slow', mel='vib', th='n'); S(346.7, 349.6, ['Am'], 2.9, .32, pad='slow'); S(352.2, 361.0, ['Am', 'F'], 4.4, .42, pad='slow', block='piano')
    S(361.3, 373.2, ['Am', 'G', 'F', 'E'], 1.49, .8, pluck='pizz', bass='bass', mel='clar', th='s', shaker=70); s.hit('slow', 373.4-o, (45, 51, 57, 60), 3., 58); S(376.5, 382.5, ['F', 'G'], 1.5, .7, pluck='pizz', arp='harp', pad='slow'); S(386.1, 395.5, ['Am', 'F', 'C', 'G'], 1.175, .95, pluck='pizz', pad='str', bass='bass', mel='horn', th='h'); dr(s, 386.1-o, 395.5-o, .2937, v=.75)
    S(395.7, 402.1, ['C', 'G', 'Am', 'F'], .8, 1.08, pluck='pizz', pad='str', bass='bass', mel='marim', th='h', shaker=70); dr(s, 395.7-o, 402.1-o, .2, v=.9); s.hit('slow', 402.2-o, (45, 51, 57), 1.2, 60)
    S(403.5, 417.4, D_, 3.45, .56, block='piano', pad='slow', mel='cello', th='m'); S(417.5, 428.4, ['F', 'C', 'Dm', 'Am'], 2.72, .52, arp='cel', pad='slow', block='piano'); S(428.6, 440.6, D_, 3., .6, pad='str', arp='piano', mel='cello', th='m'); tick(s, 440.9-o, 452.4-o, 1., 52); [s.hit('slow', t-o, c, 3., 46) for t, c in ((443.0, (45, 52, 57)), (447.0, (44, 50, 56)), (449.9, (43, 50, 55, 59)))]
    S(452.8, 462.5, ['C', 'F', 'G', 'C'], 1.21, 1.0, arp='harp', pad='str', mel='horn', th='h', bass='bass', shaker=70); s.hit('drum', 452.8-o, (49,), 2., 74); S(462.7, 480.0, ['Am', 'F', 'Dm', 'E'], 4.3, .5, pad='slow', block='piano'); S(480.3, 494.0, ['Am', 'F', 'C', 'G'], 3.4, .42, pad='slow', arp='vib'); s.hit('slow', 494.3-o, (45, 52), 4., 44); s.render('mu/p3')
def p4(z):          # 499 .. 787
    o = 499.; s = Song(787.2-o, 0)
    def S(a, b, *r, **k): s.sec(a-o, b-o, *r, **k)
    S(499.2, 520.4, N_, 2.65, .58, arp='cel', pad='slow', mel='box', th='n'); S(520.9, 531.8, ['Am', 'F'], 2.7, .45, pad='slow'); S(532.5, 545.0, ['F', 'G', 'Am', 'C'], 1.56, .78, arp='piano', pad='str', bass='bass'); S(545.0, 558.8, N_, 1.725, .74, arp='harp', pad='slow', mel='clar', th='n'); S(559.0, 579.0, ['F', 'G', 'C', 'Am'], 1.667, .95, arp='piano', pad='str', bass='bass', mel='horn', th='n'); S(579.1, 590.7, ['F', 'G', 'Am', 'F', 'C', 'G'], .967, 1.05, arp='piano', pad='str', bass='bass', pluck='pizz', shaker=70, mel='horn', th='h'); dr(s, 579.1-o, 590.7-o, .2417, sn=2, v=.7); s.hit('drum', 590.9-o, (49,), 2., 64)
    # everybody is at work: a small jazz band
    b = .42
    for i in range(int((613.6-596)/b)): c = CH[['C', 'Am', 'Dm', 'G'][(i//4) % 4]]; s.note('bass', 596-o+i*b, 36+[c[0], c[1], c[2], c[1]+1][i % 4] % 12, b*.8, 78); s.note('drum', 596-o+i*b, 42 if i % 2 else 51, .1, 46); i % 2 and [s.note('ep', 596-o+i*b+(b*.5 if i % 4 == 3 else 0), 60+x-(12 if x > 9 else 0), b*.5, 48) for x in c]
    t = 597.7-o; k = 0
    while t < 613.2-o: p, d = TH['h'][k % len(TH['h'])]; k += 1; s.note('vib', t, p-12, d*b*.9, 62); t += d*b
    S(613.9, 626.3, ['F', 'C', 'G', 'C'], 1.55, .6, pluck='pizz', mel='vib', th='h'); S(626.5, 639.8, ['Am', 'F', 'Dm', 'E'], 3.32, .55, pad='slow', block='piano'); S(642.9, 669.4, ['C', 'Am', 'Dm', 'G'], 1.66, .82, pluck='pizz', mel='clar', th='s', bass='bsn', shaker=70); tick(s, 669.6-o, 684.0-o, .5, 50); S(669.6, 684.2, ['Am', 'E'], 3.65, .5, pad='slow'); S(684.5, 689.0, ['Am'], 4.5, .35, pad='slow')
    s.hit('cel', 689.4-o, (72, 76, 79, 84, 88, 91), 2.4, 70); s.hit('drum', 690.9-o, (49,), 2., 62); S(690.9, 693.3, ['F', 'G'], 1.2, 1.1, arp='harp', pad='str', mel='horn', th='h', shaker=70); S(693.4, 704.9, ['Am', 'F', 'Dm', 'E'], 2.87, .5, pad='slow', arp='vib'); S(705.4, 716.4, ['F', 'G', 'Am', 'G'], 2.75, .62, pad='str', arp='cel'); s.hit('slow', 716.7-o, (48, 55, 60, 64, 67), 5., 62); S(718.4, 726.0, ['C', 'F'], 1.9, .62, arp='piano', pad='slow', mel='cel', th='n'); S(726.2, 735.0, ['Am', 'F', 'G', 'G'], 2.2, .75, pad='str', arp='piano', bass='bass')
    [s.note('timp', 735.2-o+i*1.25, 33, .5, 60) or s.note('timp', 735.5-o+i*1.25, 33, .5, 46) for i in range(20)]; S(735.1, 756.0, S_, 2.6, .5, pluck='pizz', pad='slow'); s.hit('str', 756.9-o, (45, 51, 57, 60, 63), 3.4, 58); s.hit('str', 760.8-o, (44, 50, 56, 59, 62), 2.2, 76); s.hit('slow', 764.4-o, (45, 51, 57), 6., 46); S(773.0, 777.6, ['C', 'G', 'C'], 1.5, .9, pluck='pizz', mel='bsn', th='h', shaker=70); S(777.8, 787.1, ['F', 'C', 'G', 'C'], 1.55, .75, pluck='pizz', mel='clar', th='h', bass='bass'); s.render('mu/p4')
def p5(z):          # 787.2 .. 955
    o = 787.2; s = Song(955-o, 0)
    def S(a, b, *r, **k): s.sec(a-o, b-o, *r, **k)
    s.hit('timp', 787.4-o, (36,), 1.4, 84); s.hit('str', 787.4-o, (48, 55, 60, 64), 1.8, 66); S(789.3, 801.6, ['C', 'F', 'Am', 'G'], 1.54, .7, arp='piano', pluck='pizz', pad='slow'); S(801.8, 814.0, ['Am', 'F', 'C', 'G'], 2.03, .62, pad='str', arp='piano', bass='bass'); tick(s, 814.3-o, 818.0-o, .5, 54); S(818.2, 828.8, ['Am', 'E', 'F', 'E'], 2.65, .5, pad='slow', pluck='pizz')
    s.hit('drum', 835.8-o, (49,), 2., 74); S(835.8, 840.4, ['C', 'G', 'F', 'G'], .766, 1.1, pluck='pizz', arp='harp', pad='str', mel='horn', th='h', bass='bass', shaker=70); dr(s, 835.8-o, 840.4-o, .1915, v=.8); S(840.6, 850.6, ['F', 'Am'], 2.5, .5, block='piano', pad='slow'); S(850.7, 861.0, D_, 2.57, .52, pad='slow', mel='cello', th='m', block='piano')
    S(861.2, 877.7, ['F', 'C', 'G', 'Am'], 1.65, .75, arp='piano', pad='slow', bass='bass', mel='clar', th='n'); S(877.9, 888.5, ['F', 'G', 'C', 'Am'], 1.325, .85, pluck='pizz', arp='piano', bass='bass', pad='slow', shaker=70); S(888.6, 898.8, N_, 2.55, .55, arp='cel', pad='slow', mel='box', th='n'); S(899.0, 911.0, ['F', 'G', 'Am', 'G'], 1.2, .95, pluck='pizz', arp='piano', bass='bass', pad='str', shaker=70); s.hit('slow', 911.7-o, (45, 52, 57, 60), 4.6, 58); s.hit('cel', 912.2-o, (76, 72, 69), 3., 50)
    S(917.0, 934.6, ['F', 'C', 'G', 'Am'], 1.6, .85, arp='harp', pad='str', mel='clar', th='h', bass='bass', shaker=70); s.hit('timp', 934.9-o, (36,), 1.2, 88)
    # 6:00 .. 6:31: the same four chords, a little faster and louder every time
    t = 936.6; k = 0
    while t < 951.3: b = 1.25-.45*(t-936.6)/14.7; c = ['Am', 'F', 'C', 'G'][k % 4]; S(t, min(t+b, 951.4), [c], b, .78+.42*(t-936.6)/14.7, pluck='pizz', arp='piano', pad='str', bass='bass', shaker=70); s.note('timp', t-o, 33+CH[c][0] % 12, .4, 70+30*(t-936.6)/14.7); t += b; k += 1
    dr(s, 940.9-o, 951.4-o, .26, v=.75); s.hit('slow', 951.6-o, (69, 76), 3.2, 38); s.render('mu/p5')
def p6(z):          # 955 .. 1189
    o = 955.; s = Song(1189.2-o, 0)
    def S(a, b, *r, **k): s.sec(a-o, b-o, *r, **k)
    S(955.2, 973.0, N_, 2.22, .66, arp='piano', pad='slow', mel='cel', th='n'); s.hit('slow', 973.1-o, (53, 57, 60, 64), 1.8, 50); s.hit('cel', 975.0-o, (72, 76, 79, 84, 88), 2., 72); S(975.1, 984.2, ['F', 'G'], 2.27, .72, arp='harp', pad='str', mel='horn', th='n')
    s.hit('drum', 987.6-o, (49,), 2., 74); S(987.9, 1002.8, ['C', 'G', 'Am', 'F'], .93, 1.05, pluck='pizz', pad='str', bass='bass', mel='marim', th='h', shaker=70); dr(s, 987.9-o, 1002.8-o, .2325, v=.85); S(1002.9, 1011.0, ['C', 'G'], 1.15, .85, pluck='pizz', mel='bsn', th='s', bass='bass'); S(1011.1, 1021.3, ['F', 'G', 'C', 'Am'], .85, 1.12, pluck='pizz', pad='str', bass='bass', mel='horn', th='h', shaker=70); dr(s, 1011.1-o, 1021.3-o, .2125, v=.95); s.hit('pizz', 1021.5-o, (48,), .3, 70)
    S(1025.8, 1041.3, ['C', 'F', 'G', 'C'], 1.55, .75, pluck='pizz', mel='clar', th='s', bass='bsn'); S(1041.5, 1051.6, ['Am', 'F'], 2.5, .55, pad='slow', arp='vib'); S(1051.8, 1060.6, ['C', 'G', 'F', 'G'], 1.1, .8, pluck='pizz', mel='bsn', th='h', bass='bass'); S(1060.7, 1071.4, ['F', 'C', 'Dm', 'Am'], 2.67, .6, arp='piano', pad='slow', mel='cello', th='n'); S(1071.6, 1082.0, N_, 2.6, .62, arp='cel', pad='slow', mel='box', th='n')
    s.hit('timp', 1082.3-o, (36,), 1.2, 78); S(1084.0, 1099.6, ['F', 'Am', 'G', 'G'], 3.9, .45, pad='slow'); tick(s, 1090.3-o, 1098.2-o, 1., 46); S(1099.9, 1118.0, ['C', 'Am', 'F', 'G'], 2.26, .66, arp='piano', pad='slow', mel='cello', th='n'); S(1118.0, 1129.2, ['F', 'C'], 2.8, .5, arp='cel', pad='slow'); s.hit('slow', 1129.5-o, (53, 57, 60, 64), 4.2, 46); s.hit('cel', 1133.9-o, (76, 79, 84), 2.6, 48)
    s.hit('slow', 1136.9-o, (55, 59, 62, 67), 1.9, 60); s.hit('drum', 1138.8-o, (49,), 2.6, 70); s.hit('timp', 1138.8-o, (36,), 1.6, 92); S(1138.8, 1143.0, ['C', 'F'], 2.1, 1.05, arp='harp', pad='str', mel='horn', th='n', bass='bass', shaker=70); S(1143.1, 1155.8, ['F', 'C', 'G', 'C'], 2.1, .65, arp='piano', pad='slow', mel='clar', th='n'); s.hit('pizz', 1156.1-o, (48, 55), .4, 60); S(1156.6, 1161.8, ['Am', 'E'], 2.6, .5, pluck='pizz', pad='slow')
    S(1162.0, 1180.0, ['C', 'G', 'Am', 'F'], 1.285, .9, pluck='pizz', mel='marim', th='h', bass='bass', shaker=70, arp='harp'); S(1180.1, 1186.6, ['F', 'G', 'C'], 2.16, .95, arp='harp', pad='str', mel='horn', th='n', bass='bass', shaker=70); s.hit('piano', 1186.7-o, (36, 48, 60, 64, 67, 72), 2.4, 74); s.hit('cel', 1186.8-o, (84, 88, 91, 96), 2.2, 66); s.render('mu/p6')
PARTS = dict(p1=0, p2=191.3, p3=293.5, p4=499., p5=787.2, p6=955.)
if __name__ == '__main__':
    os.makedirs('mu', exist_ok=True)
    for p in (A_ or PARTS): globals()[p](0); wav = next(x for x in (f'mu/{p}.wav',) if os.path.exists(x)); subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', wav, '-b:a', '176k', f'mu/{p}.mp3'], check=True); [os.path.exists(x) and os.remove(x) for x in (f'mu/{p}.wav', f'mu/{p}.raw.wav', f'mu/{p}.mid')]; print(p, os.path.getsize(f'mu/{p}.mp3')//1024, 'KB', flush=True)
