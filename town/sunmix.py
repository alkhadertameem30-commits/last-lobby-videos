"""voice + music + effects for the sun film. python sunmix.py out.wav  (AUD=folder with v0.mp3, MU=folder with q1..q6, EV, CUE)"""
import os, sys, re, json
H_ = os.path.dirname(os.path.abspath(__file__)); src = open(H_+'/mix.py').read(); T0 = json.load(open(H_+'/suntimes.json')); W_ = json.load(open(os.environ['CUE'])); NW_ = [re.sub(r"[^a-z0-9']", '', w[0].lower().replace('’', "'")) for w in W_]
def span(p, n=0): q = [re.sub(r"[^a-z0-9']", '', w.lower()) for w in p.split()]; k = [i for i in range(len(NW_)) if NW_[i:i+len(q)] == q]; return W_[k[n]][1], W_[k[n]+len(q)-1][2]
cue = lambda p, n=0: span(p, n)[0]
a = src.index('# ---- what appears'); b = src.index('# ---- the voice'); __file__ = H_+'/mix.py'
exec(src[:a].replace('END = 1189.4', 'END = 722.5'))
t0 = T0; last = {}
for t, kind, s in json.load(open(os.environ['EV'])):
    if t < 0 or t > END-1 or abs(last.get(kind, -9)-t) < .07: continue
    last[kind] = t
    if kind == 'day': whoosh(t, .5); thud(t+.10, .42, 80)
    elif kind == 'tag': pop(t+.04, .20, 520)
    elif kind == 'bubble': pop(t+.03, .22, 380)
    elif kind == 'clock': tick(t+.02, .22, 1500); tick(t+.10, .16, 1900)
    elif kind == 'burst': spark(t+.02, .055)
    elif kind == 'btn': pop(t+.02, .45, 420); bell(t+.12, 1700, .10); tick(t+1.0, .5, 900); thud(t+1.0, .3, 220)
    elif kind == 'note':
        u = s.upper()
        if 'KNOCK' in u: [knock(t+i*.22, .6) for i in range(3)]
        elif 'HRR' in u or u in ('Z', '...', 'NOBODY FROZE'): pass
        elif 'TWEEE' in u: rec('whistle', t, .12, 0, 1.3)
        elif u.isdigit(): pop(t+.02, .16, 420+int(u)*30)
        elif 'FROZEN' in u or 'STUCK' in u: thud(t+.03, .5, 120); [bell(t+.02+i*.03, 3100+i*430, .03, .5) for i in range(5)]
        else: pop(t+.04, .20, 460)
def ice(t, g=.05):          # something freezes: small high crackles
    for i in range(16): bell(t+i*.035+.02*R.rand(), 2600+2600*R.rand(), g*(1-i*.04), .35)
    add(t, bp(R.randn(int(.5*SR)), 3000, 9000)*np.exp(-T_(.5)*7), g*1.2)
def click(t, g=.8): thud(t, g, 150); tick(t, g*.8, 700); tick(t+.03, g*.5, 1900); rec('switch', t-.02, .5, 0, .8)
def snore(t, g=.16, n=1):
    for i in range(n):
        u = T_(1.15); x = bp(R.randn(len(u)), 90, 620)*(.35+.65*np.abs(np.sin(2*np.pi*13*u)))*np.sin(np.pi*u/1.15)**.7; add(t+i*2.1, x, g*2.2); u = T_(.8); add(t+i*2.1+1.2, bp(R.randn(len(u)), 900, 2600)*np.sin(np.pi*u/.8)**2, g*.35)
def steps(a, b, dt=.33, g=.10):
    t = a
    while t < b: add(t, bp(R.randn(int(.09*SR)), 700, 3600)*np.exp(-T_(.09)*34), g*(.7+.5*R.rand())); t += dt*(.85+.3*R.rand())
def crunch(a, b, n=5, g=.05): [steps(a+.1*i, b, .42, g) for i in range(n)]
def drop(t, g=.35): u = T_(.12); add(t, np.sin(2*np.pi*(900*u+3800*u*u))*np.exp(-u*30), g)
def hum(a, b, f=62, g=.05): u = T_(b-a); add(a, (np.sin(2*np.pi*f*u)+.5*np.sin(2*np.pi*f*1.5*u+1))*np.minimum(1, u*2)*np.minimum(1, (b-a-u)*2), g)
W2 = lambda *L: [whoosh(t0[q] if isinstance(q, str) else q, .24) for q in L]
W2('a2', 'a5', 'a7', 'b1', 'b2', 'b4', 'b6', 'b8', 'c1', 'c5', 'c11', 'c13', 'c16', 'd3', 'd5', 'd8', 'd11', 'd13', 'e2', 'e4', 'h1', 'h11', 'h13', 'i2', 'i4', 'i5', 'j1', 'j11', 'k2', 'k6', 'k9', 'l14', 'l19', 'l20', 'l21', 'l22', 'l23', 'm7', 'n1', 'n5', 'n9', 'n11', 'n14', 'p1', 'p7', 'p10')
hum(0, 1.7, 70, .05); click(cue('Click'), .9); rec('birds', t0['a5'], .08, 10, 4.9); rec('birds', t0['b1'], .05, 20, 3); whoosh(t0['a7']+.3, .5, 3.6, 300, 3000); growl(t0['b2']+.2, .16, 0); growl(t0['b2']+1.2, .13, 2); growl(t0['b3']+.1, .14, 1); boom(t0['b4']+1.55, .8); click(t0['b4']+1.5, .5)
q = cue('you freeze'); ice(q, .06); whoosh(cue('something warms you')+.3, .4, 1.4, 200, 1400); spark(cue('something warms you')+.9, .06); click(cue('the switch again'), .7); rec('birds', t0['c1'], .06, 60, 16, 1.5); rec('shop', t0['c2']+.2, .08, 0, 1.8); [thud(t0['c3']+.1+i*.3, .08, 230) for i in range(5)]; rec('kids', t0['c5'], .03, 8, 3)
w3 = [i for i in range(len(NW_)) if NW_[i:i+3] == ['three', 'two', 'one']][0]; [(thud(W_[w3+i][1], .6, 90), bell(W_[w3+i][1], 900, .07, .5)) for i in range(3)]
d = cue('Dark'); boom(d, 1.1); thud(d, .8, 60); add(d-.02, bp(R.randn(int(1.6*SR)), 60, 900)*np.exp(-T_(1.6)*2.4), .35); wind(d+.4, t0['c11'], .05); [bell(d+1.7+i*.62, 4300, .012, .09) for i in range(9)]; [bell(d+1.76+i*.62, 4300, .012, .09) for i in range(9)]
rec('squeak', t0['c14']+.2, .07, 0, .5, rate=1.3); [add(t0['c14']+.15+i*.42, np.sin(2*np.pi*(520*T_(.13)+500*np.sin(2*np.pi*9*T_(.13))/9))*np.exp(-T_(.13)*16), .10) for i in range(3)]; [(tick(t0['c15']+.55+x, .35, 1200), buzz(t0['c15']+.55+x, .10, .10)) for x in (0, .14, .28, .5)]; rec('cheer', t0['d1'], .10, 2, 5.4, 1.5); rec('kids', t0['d2'], .10, 8, 3.2, 1.); spark(t0['d3']+.7, .07)
wind(t0['d6'], t0['d9'], .05); ice(t0['d6']+.3, .045); wind(t0['d11'], t0['d13'], .03); thud(cue('stopped eating'), .5, 70); rec('shop', t0['d9']+.2, .08, 0, 1.6); rec('door', t0['d9']+.1, .10, 0, 1.2); [thud(t0['d16']+.32+i*.42, .30, 260) for i in range(6)]
q = cue('was fire'); add(q, bp(R.randn(int(2.6*SR)), 120, 1500)*np.exp(-T_(2.6)*1.3), .22); rec('fire', t0['e1'], .06, 0, 4.6); rec('fire', t0['e2']+2.2, .05, 0, 2.6); wind(t0['e3'], t0['g1'], .045); [thud(t0['e5']+.7+i*.09, .32, 170+20*(i % 3)) for i in range(8)]; q = cue('the lights went out'); [(tick(q+x, .4, 1000), buzz(q+x, .08, .13)) for x in (0, .18, .36, .55)]; boom(q+.7, .7); q = cue('And the river froze'); ice(q+.1, .08); ice(q+.6, .06); add(q+.2, np.sin(2*np.pi*(90*T_(1.2)-22*T_(1.2)**2))*np.exp(-T_(1.2)*2.4), .4)
wind(t0['g1'], t0['h2'], .055); steps(t0['g1']+.9, t0['g1']+2.6, .34, .16); rec('clap', t0['g1']+1.2, .05, 0, 1.6); q = span('town is very very', 1)[1]; ice(q-.5, .06); ice(q, .09); thud(q+.05, .4, 160); [bell(q+1.0+i*.55, 4300, .010, .09) for i in range(2)]; [rec('squeak', t0['g6']+.3+i*.6, .05, 0, .5) for i in range(3)]; [thud(t0['g6']+.3+i*.6, .25, 120) for i in range(3)]; pop(t0['g7']+.9, .4, 500)
[ice(cue(c, n)+.05, .05) for c, n in (('31 popsicles', 0), ('88 popsicles', 0), ('163', 0))]; [boom(t0[x]+.1, .45) for x in ('g8', 'g9', 'g10')]; [tick(t0['g12']+.2+i*.5, .14, 1000+(i % 2)*250) for i in range(8)]; ice(t0['h2']+.2, .03); steps(t0['h4'], t0['h4']+2.6, .16, .10); rec('laugh', t0['h6']+.2, .05, 0, 1.6); [pop(t0['h6']+.27+i*.28, .2, 380+40*i) for i in range(4)]; rec('creak', t0['h8']+.8, .09, 0, 1.); rec('cheer', t0['h11']+.1, .14, 2, 4., 1.2); spark(t0['h11']+.1, .09)
hum(t0['h12']+.6, t0['h13'], 98, .04); [pop(t0['h13']+.05+i*.06, .07, 300+14*i) for i in range(22)]; boom(cue("That's one hundred thousand")+.3, .7); [rec('gulp', t0['h14']+2.6+i*.4, .06, 0, .4) for i in range(2)]; crunch(t0['i1'], t0['i2'], 6, .05); wind(t0['i1'], t0['i2'], .05); rec('door', t0['i2'], .10, 0, 1.2); [rec('kids', t0[x], g, o, d_, 1.) for x, g, o, d_ in (('i2', .06, 3, 5.), ('i5', .05, 20, 2.8), ('i10', .04, 12, 6.6), ('j8', .06, 26, 4.5), ('l20', .06, 3, 2.6), ('m2', .035, 30, 3.8))]; [rec('fire', t0[x], .05, 0, d_) for x, d_ in (('i2', 5), ('i5', 2.8), ('i6', 2.4), ('m7', 3.8), ('p7', 3.8))]; rec('laugh', t0['i3']+.6, .06, 4, 1.2); wind(t0['i4'], t0['i5'], .10)
snore(t0['i7']+.3, .17); snore(t0['i7']+2.0, .15); snore(t0['i8']+.35, .24); snore(t0['i8']+2.1, .18); [paper(t, .24) for t in (t0['i10']+.4, t0['i10']+4.2, t0['i12']+.2)]; steps(t0['i10']+.4, t0['i11'], .30, .12); [tick(t0['i11']+.05+i*.10, .20, 900+(i % 2)*200) for i in range(19)]; steps(t0['j3'], t0['j3']+1.4, .3, .12); wind(t0['j1'], t0['j8'], .04); q = cue('rang that bell'); [church(q+i*.63*2, g) for i, g in enumerate((.42, .36, .30, .22))]; [church(t0['j8']+i*1.26, .10) for i in range(2)]
bl = lambda t, f=2300: [(tick(t+x, .32, f), bell(t+x, f, .05, .25)) for x in (0, .84)]; bl(cue('And she blinked')+.45); q = cue('a little lamp blinked')+.55; bl(q, 1500); wind(t0['j11'], t0['j13'], .05)
for i in range(4): bl(cue('Blink blink', i)); i < 3 and bl(cue('Blink blink', i)+1.25, 1500)
bl(cue('Blink blink', 4)); wind(t0['j16'], t0['j20'], .075); q = t0['j20']; tick(q+.08, .4, 500); add(q, np.sin(2*np.pi*(420*T_(.4)-430*T_(.4)**2))*np.exp(-T_(.4)*4), .18); rec('fire', t0['j22'], .05, 0, 3); spark(cue('Thank you'), .09); bell(t0['j22']+.95, 1568, .10); bell(t0['j22']+1.1, 2093, .08); hum(cue('And press like'), cue('Thank you'), 131, .035)
wind(t0['k1'], t0['k4'], .13); [tick(t0['k2']+i*.5, .14, 1000+(i % 2)*250) for i in range(13)]; rec('creak', t0['k4']+1.5, .07, 0, .8); wind(t0['k6'], t0['l1'], .10); [add(t0['k6']+.3+i*.47+.2*R.rand(), np.sign(np.sin(2*np.pi*(240+60*R.rand())*T_(.22)))*np.sin(np.pi*T_(.22)/.22)*(.6+.4*np.sin(2*np.pi*28*T_(.22))), .025) for i in range(32)]; steps(t0['k7'], t0['l1'], .12, .05)
q = t0['l1']; rec('door', q+.1, .25, 0, 1.5); rec('creak', q+.2, .12, 0, 1.); wind(q, t0['l10'], .11); crunch(q+1., t0['l10'], 8, .055); [rec('whistle', cue('blew his whistle')+x, .13, 0, 1.) for x in (0,)]; [tick(t0[x]+.05, .3, 1500) for x in ('l5', 'l6', 'l7', 'l9')]; ice(t0['l11']+.1, .04); wind(t0['l10'], t0['l14'], .055); steps(t0['l10']+.2, t0['l10']+1.6, .34, .14); rec('fire', t0['l13'], .03, 0, 5); q = cue('He saved it'); bl(q+1.0+.9 if 0 else q+1.9, 1500)
wind(t0['l14'], t0['l18'], .05); crunch(t0['l15'], t0['l17']-1., 8, .05); q = cue('What time is it'); [drop(q-1.8+i*.35, .12) for i in range(5)]; boing(cue('You missed eight')+1.0, .10); crunch(t0['l19'], t0['l24'], 7, .05); wind(t0['l19'], t0['m2'], .045); [(ice(t0['l20']+.6+i*.18, .02), drop(t0['l20']+1.2+i*.2, .16)) for i in range(6)]; rec('cheer', t0['l20']+1.2, .07, 2, 2.4, 1.); [rec('squeak', t0['l24']+.9+i*.6, .05, 0, .5) for i in range(3)]
[thud(t0['m3']+.5+i*.2, .15, 300-20*i) for i in range(6)]; whoosh(t0['m4']+.6, .3); snore(t0['m6']+1.2, .05); snore(t0['m7']+.6, .07, 2); q = cue('Click', 1); click(q, 1.); boom(q+.05, .5); hum(q, q+1.4, 131, .05); whoosh(t0['n5']+1.2, .5, 2.4, 300, 3400); steps(t0['n6'], t0['n7'], .36, .12); wind(t0['n4'], t0['n8'], .045); [tick(t0['n9']+i*.5, .10+.008*i, 1000+(i % 2)*250) for i in range(17)]; rec('creak', t0['n10']+.6, .07, 0, .8)
q = span("Nine o'clock And")[0]+.75; [church(q+i*1.26, g) for i, g in enumerate((.50, .44, .38, .28, .20, .13))]; b_ = T0['BIG']; add(b_-1.2, bp(R.randn(int(5.5*SR)), 80, 700)*np.sin(np.pi*T_(5.5)/5.5)**1.6, .10); spark(b_+2.2, .07); rec('birds', t0['n14'], .07, 10, 13, 2.); steps(t0['n15'], t0['n15']+2.6, .10, .06)
drop(cue('a drop of water')+1.1, .40); [drop(cue('Drip', i)+.5, .50) for i in (0, 1)]; q = cue('BRIGHT'); boom(q, .8); rec('cheer', q+.35, .20, 2, 4.6, 1.6); [ice(q+x, .04) for x in (0, .1)]; rec('clap', q+.6, .08, 0, 2.6); rec('laugh', t0['n20']+.3, .06, 0, 2.); add(cue('and the river started'), bp(R.randn(int(2.2*SR)), 300, 2600)*np.sin(np.pi*T_(2.2)/2.2)*(.7+.3*np.sin(2*np.pi*5*T_(2.2))), .12); [drop(t0['p1']+.3+i*.16, .14) for i in range(8)]; q = cue('and the lights came'); [(tick(q+x, .35, 1200), buzz(q+x, .08, .09)) for x in (0, .16, .32, .5)]; rec('cheer', q+.5, .10, 6, 2.6, 1.); rec('kids', t0['p2'], .09, 3, 4.4, 1.4)
[bell(t0['p3']+.4+i*.58, 4300, .008, .08) for i in range(15)]; [tick(t0['p4']+.4+i, .08, 700) for i in range(5)]; steps(t0['p5'], t0['p6'], .24, .12); rec('door', t0['p6']+.4, .18, 0, 1.4); snore(t0['p7']+1., .06); snore(t0['p8']+.7, .20); snore(t0['p8']+2.4, .10); bl(cue('a little lamp blinked', 1)+.5, 1500); [bell(t0['p9']+.3+i*.58, 4300, .008, .08) for i in range(13)]; [click(t, .35) for t in (cue('The ocean Gravity'), cue('Gravity'))]; [boing(cue('maybe wear')+.9, .20)]; rec('bonk', cue('maybe wear')+.9, .16); rec('birds', t0['p11'], .06, 95, 6, 1.5)
tail = src[b:].replace("f'{A}/liam.mp3'", "f'{A}/v0.mp3'").replace("PT = dict(p1=0, p2=191.3, p3=293.5, p4=499., p5=787.2, p6=955.)", "PT = dict(q1=T0['a1'], q2=T0['d1'], q3=T0['g1'], q4=T0['i1'], q5=T0['k1'], q6=T0['m1'])").replace("f'{HERE}/mu/{p}.mp3'", "f'{MU}/{p}.mp3'").replace('tgt = .064', 'tgt = .066')
MU = os.environ['MU']; exec(tail)
