"""voice + music + effects. python mix.py out.wav  (needs a/liam.mp3, cue.json, mu/*.mp3, ev.json)"""
import sys, os, json, subprocess, math, numpy as np
from scipy.signal import butter, sosfilt
from scipy.io import wavfile
from scipy.ndimage import uniform_filter1d
def ma(x, w): return uniform_filter1d(np.asarray(x, np.float64), max(1, int(w)), mode='constant')
HERE = os.path.dirname(os.path.abspath(__file__)); SR = 48000; END = 1189.4; A = os.environ.get('AUD', os.path.expanduser('~/long/a')); FX = os.environ.get('SFX', os.path.expanduser('~/film3')); R = np.random.RandomState(5)
def load(p, ch=1): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', str(ch), '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).reshape(-1, ch).copy()
def bp(x, lo, hi): return sosfilt(butter(2, [lo, hi], 'bandpass', fs=SR, output='sos'), x)
N = int(END*SR); fx = np.zeros((N, 2), np.float32)
def add(t, x, g=1., pan=0.):
    i = int(t*SR); x = np.asarray(x, np.float32)
    if i < 0: x = x[-i:]; i = 0
    x = x[:max(0, N-i)]
    if x.ndim == 1: fx[i:i+len(x), 0] += x*g*(1-max(0, pan)); fx[i:i+len(x), 1] += x*g*(1+min(0, pan))
    else: fx[i:i+len(x)] += x*g
def T_(d): return np.arange(int(d*SR))/SR
def pop(t, g=.3, f=420): u = T_(.09); add(t, np.sin(2*np.pi*(f*u+f*5*u*u))*np.exp(-u*42), g)
def whoosh(t, g=.3, d=.42, lo=300, hi=2600): n = int(d*SR); add(t-d*.5, bp(R.randn(n), lo, hi)*np.sin(np.linspace(0, np.pi, n))**2.2, g*.5)
def thud(t, g=.4, f=95): u = T_(.25); add(t, np.sin(2*np.pi*f*u*(1-u*.8))*np.exp(-u*20)+.25*bp(R.randn(len(u)), 200, 1800)*np.exp(-u*70), g)
def boom(t, g=.5): u = T_(1.6); add(t, np.sin(2*np.pi*(52*u-6*u*u))*np.exp(-u*3.0), g)
def bell(t, f=1200, g=.12, d=1.6): u = T_(d); add(t, sum(a*np.sin(2*np.pi*f*k*u)*np.exp(-u*(3+k)) for k, a in ((1, 1), (2.76, .5), (5.4, .22))), g)
def church(t, g=.3): u = T_(4.5); x = sum(a*np.sin(2*np.pi*196*k*u+k)*np.exp(-u*d) for k, a, d in ((.5, .5, .7), (1, 1, .9), (1.2, .55, 1.2), (1.5, .4, 1.5), (2, .6, 1.6), (2.52, .25, 2.4), (3.01, .2, 3), (4.1, .14, 4))); add(t, x/3*np.minimum(1, u*400), g)
def spark(t, g=.06, n=9): [bell(t+i*.05, 1500*2**([0, 4, 7, 12, 16, 19, 24, 28, 31][i % 9]/12), g*(1-i*.05), 1.) for i in range(n)]
def chomp(t, g=.6): [add(t+i*.055, bp(R.randn(int(.06*SR)), 500, 5200)*np.exp(-T_(.06)*60), g*(1-.25*i)) for i in range(3)]; thud(t+.02, g*.8, 130)
def tick(t, g=.12, f=2100): u = T_(.03); add(t, np.sin(2*np.pi*f*u)*np.exp(-u*190), g)
def boing(t, g=.25): u = T_(.35); add(t, np.sin(2*np.pi*(260*u+60*np.sin(2*np.pi*11*u)/11))*np.exp(-u*9), g)
def paper(t, g=.25): n = int(.32*SR); add(t, bp(R.randn(n), 1500, 7500)*np.sin(np.linspace(0, np.pi, n))**.8*(.5+.5*np.abs(np.sin(np.linspace(0, 26, n)))), g)
def buzz(t, d, g=.10): u = T_(d); add(t, np.sign(np.sin(2*np.pi*100*u))*.4*np.minimum(1, u*60)*np.minimum(1, (d-u)*60)*(np.sin(2*np.pi*13*u) > -.3), g)
def wind(a, b, g=.05): n = int((b-a)*SR); u = np.arange(n)/SR; x = bp(R.randn(n), 180, 900)*(.6+.4*np.sin(u*1.1)*np.sin(u*.37+1)); f = min(n//2, int(.8*SR)); x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f); add(a, x, g)
_c = {}
def rec(n, t, g=.3, a=0., d=None, fade=.25, rate=1.):
    """a recorded sound: name, time, volume, from second a, d seconds long"""
    if n not in _c:
        p = next((q for q in (f'{FX}/five/sfx/{n}.mp3', f'{FX}/sfx/{n}.mp3') if os.path.exists(q)), None)
        if p is None: print('no sound', n); _c[n] = np.zeros(SR, np.float32)
        else: x = load(p)[:, 0]; _c[n] = x/max(1e-3, np.sort(np.abs(x[::50]))[int(len(x)/50*.98)-1])*.35
    x = _c[n][int(a*SR):]; x = x[:int(d*SR)] if d else x; x = x.copy()
    if rate != 1: x = np.interp(np.arange(0, len(x)-1, rate), np.arange(len(x)), x).astype(np.float32)
    f = min(len(x)//2, int(fade*SR)); x[-f:] *= np.linspace(1, 0, f); k = min(len(x)//2, int(.03*SR)); x[:k] *= np.linspace(0, 1, k); add(t, np.clip(x, -1.2, 1.2), g)
def knock(t, g=.5): thud(t, g, 210); add(t, bp(R.randn(int(.05*SR)), 400, 2200)*np.exp(-T_(.05)*80), g*.5)
def growl(t, g=.12, k=0): rec('growl', t, g, [0., 1.8, 3.6, 5.2][k % 4], 1.6, .4, [1., 1.12, .9, 1.2][k % 4])
# ---- what appears on the screen
last = {}
for t, kind, s in json.load(open(os.environ.get('EV', HERE+'/ev.json'))):
    if t < 0 or t > END-1: continue
    if abs(last.get(kind, -9)-t) < .07: continue
    last[kind] = t
    if kind == 'day': whoosh(t, .5); thud(t+.10, .42, 80)
    elif kind == 'tag': pop(t+.04, .20, 520)
    elif kind == 'bubble': pop(t+.03, .24, 380)
    elif kind == 'clock': tick(t+.02, .22, 1500); tick(t+.10, .16, 1900)
    elif kind == 'burst': spark(t+.02, .055)
    elif kind == 'puff': whoosh(t+.15, .30, .35, 500, 3200); pop(t+.12, .22, 260)
    elif kind == 'note':
        u = s.upper()
        if 'CHOMP' in u: chomp(t+.05, .75)
        elif 'KNOCK' in u: knock(t+.0, .62)
        elif 'DONG' in u: pass
        elif u in ('NO', '0', 'NO CUTTING.'): thud(t+.05, .34, 105); buzz(t+.05, .22, .07)
        elif 'BOOM' in u: boom(t, 1.0); rec('bonk', t, .3)
        elif u in ('BONK!', 'OW!', 'POW!'): rec('bonk', t, .28)
        elif u in ('Z', '...', 'KNOCK.'): pass
        else: pop(t+.04, .20, 460)
# ---- the rest by hand
W_ = lambda *L: [whoosh(t, .26) for t in L]
W_(2.9, 9.0, 13.2, 17.5, 26.6, 43.7, 97.9, 109.1, 119.4, 143.5, 153.8, 155.1, 156.3, 194.0, 225.2, 255.5, 256.8, 257.8, 276.6, 303.8, 319.7, 329.5, 423.1, 455.1, 484.9, 524.3, 545.0, 548.6, 550.1, 554.7, 555.8, 571.5, 594.1, 640.0, 686.3, 747.8, 784, 845.5, 925.1, 928.7, 930.3, 966.9, 993.2, 1065.0, 1071.5, 1105.6, 1106.8, 1108.8, 1143.1)
[tick(2.95+i*.55, .20, 1700) for i in range(6)]; whoosh(11.9, .5, 1.1, 300, 5000); [tick(17.6+i*.12, .10, 1500+i*20) for i in range(20)]; spark(20.05); [tick(22.4+i*.05, .09, 1700+i*24) for i in range(28)]; thud(24.3, .4); boom(43.8, .42); rec('birds', 0, .10, 10, 11); rec('birds', 128.5, .08, 40, 15); rec('birds', 191.0, .05, 60, 3)
thud(49.5, .5, 80); [tick(67.0+i*.11, .12, 1400) for i in range(21)]; rec('fire', 72, .06, 0, 3); [rec('fire', t, .06, 0, 3) for t in (75.6, 78.5, 81.4)]; rec('shop', 84.0, .10, 0, 2); rec('door', 101.3, .16, 0, 1.6); [bell(t, 2100, .06, .9) for t in (84.2, 88.1, 93.0, 101.6)]; bell(111.4, 2600, .05); rec('birds', 114.4, .02, 90, 5); wind(114.4, 121.9, .05); [add(119.5+i*.8, bp(R.randn(int(.7*SR)), 200, 1200)*np.sin(np.linspace(0, np.pi, int(.7*SR))), .07) for i in range(3)]
buzz(122.2, .3, .08); buzz(122.7, .3, .08); growl(125.9, .20, 0); growl(133.0, .10, 1); growl(150.8, .12, 2); rec('laugh', 160.1, .30, 0, 4.2, .5); rec('giggle', 161.9, .20, 0, 2.6); rec('kids', 156.4, .08, 3, 3.6); wind(164.4, 169, .03); [pop(174.95+i*.16, .24, 300+30*i) for i in range(5)]; growl(189.4, .12, 1); growl(190.4, .10, 3)
rec('shop', 191.4, .05, 0, 2.6); rec('kids', 206.7, .10, 8, 9.6, 1.); [pop(210.9+i*.13, .10, 420+20*i) for i in range(11)]; [pop(216.6+i*.09, .10, 280+(i*37) % 90) for i in range(16)]; whoosh(219.9, .5, .9, 400, 4000); [tick(220+i*.10, .11, 1600) for i in range(44)]; rec('kids', 225.2, .09, 20, 12, 1.); rec('door', 225.3, .14, 0, 1.4); rec('squeak', 242.9, .06, 0, 1.2)
rec('alarm', 250.7, .20, 0, 5.4, .8); rec('scream', 251.6, .22, 0, 4.0, .6); boom(250.8, .6); [growl(255.6+i*.5, .16, i) for i in range(4)]; bell(260.3, 2400, .09, .5); bell(260.5, 2400, .09, .5); rec('whistle', 260.9, .07, 0, 1.4); bell(263.6, 2400, .05, .4); [growl(264.7+i*.9, .13, i) for i in range(6)]; [knock(270.9+i*.55, .30) for i in range(4)]; [knock(273.3+i*.35, .4) for i in range(5)]; rec('creak', 274.3, .14, 0, 1.); growl(275.3, .20, 2); rec('creak', 279.7, .10, 2, 2.); wind(276.6, 286, .05); [growl(286.7+i*2.6, .10, i) for i in range(6)]
[boom(t, .40) for t in (286.7, 289.75, 291.95)]; [growl(t, .10, i) for i, t in enumerate((300.2, 302.4, 315.2, 318.8, 330.8, 333))]; wind(319.7, 329, .035); [rec('fire', t, .05, 0, 3) for t in (336.4, 340.2, 343, 361.3)]; [thud(336.5+i*.42, .3, 260) for i in range(4)]; growl(370.4, .12, 0); growl(372.1, .10, 2); [tick(367.1+i*.1, .07, 1300) for i in range(32)]
[church(t, .34) for t in (383.7, 385.2, 386.6)]; [church(t, .16) for t in (388.1, 389.6, 391.1, 392.6, 394.1)]; church(395.9, .30); church(397.4, .24); whoosh(398.9, .3); [thud(397.1+i*.17, .14, 160) for i in range(28)]; rec('door', 401.9, .22, 0, 1.2); growl(402.5, .16, 1); [thud(t, .30, 70) for t in (406.7, 409.9, 410.9, 412.1, 413.3)]; wind(417.5, 440.7, .07); [add(428.8+i*.62, bp(R.randn(int(.18*SR)), 900, 4200)*np.sin(np.linspace(0, np.pi, int(.18*SR))), .10) for i in range(12)]; bell(423.3, 900, .07, .5)
wind(440.8, 452.6, .05); [tick(441+i, .13, 1100+(i % 2)*250) for i in range(12)]; [church(t, .40) for t in (452.85, 454.35, 455.85)]; rec('cheer', 454.4, .10, 0, 3.2, 1.); bell(455.9, 1500, .06); [add(t, np.sin(2*np.pi*(520*T_(.12)-900*T_(.12)**2))*np.exp(-T_(.12)*18), .28) for t in (456.9, 457.15, 460.9)]
wind(462.7, 499, .025); [tick(476.2+i*.28, .06, 700) for i in range(12)]; whoosh(497.95, .34, 1.1, 250, 1900); wind(499, 520.8, .035); whoosh(520.95, .4, .3); tick(521.05, .3, 900); [thud(524.4+i*.19, .13, 170) for i in range(26)]; growl(524.9, .16, 0); growl(526.6, .14, 2); [tick(529.6+i*.09, .09, 2300+(i*131) % 500) for i in range(28)]; bell(532.6, 1318, .09); wind(539.9, 558.9, .04); [add(548.7+i*.3, bp(R.randn(int(.2*SR)), 1800, 6000)*np.exp(-T_(.2)*14), .05) for i in range(5)]
[add(579.4+i*.42, bp(R.randn(int(.24*SR)), 2200, 7200)*np.sin(np.linspace(0, np.pi, int(.24*SR))), .09) for i in range(17)]; whoosh(587.4, .3); bell(590.9, 1046, .10); [thud(596.3+i*.31, .09, 230) for i in range(12)]; rec('door', 596.0, .14, 0, 1.4); [thud(605.2+i*.31, .09, 230) for i in range(14)]; [add(605.2+i*.62, bp(R.randn(int(.3*SR)), 1200, 3600)*np.exp(-T_(.3)*10), .03) for i in range(7)]; wind(623.3, 640, .06); boom(638.0, .3)
rec('creak', 648.2, .05, 0, .8); [tick(t, .22, 600) for t in (652.3, 653.6, 654.8)]; growl(655.5, .12, 1); add(661.2, sum(np.concatenate([np.zeros(int(i*.12*SR)), np.sin(2*np.pi*(2600+500*(i % 2))*T_(.07))*np.exp(-T_(.07)*40), np.zeros(int((3-i)*.12*SR))]) for i in range(4)), .06); add(663.9, sum(np.concatenate([np.zeros(int(i*.12*SR)), np.sin(2*np.pi*(2800+400*(i % 2))*T_(.07))*np.exp(-T_(.07)*40), np.zeros(int((3-i)*.12*SR))]) for i in range(4)), .06); [add(665.8+i*.3, np.sin(2*np.pi*(180+40*i % 3)*T_(.12))*np.exp(-T_(.12)*22), .16) for i in range(8)]; growl(668.1, .16, 3); [tick(671.1+i*.125, .10, 1400) for i in range(27)]
spark(689.6, .10); rec('cheer', 691.0, .16, 2, 2.4, .8); boom(690.95, .4); wind(693.4, 699, .05); [tick(t, .30, 500) for t in (705.35, 705.55)]; buzz(705.4, .9, .05); [bell(t, 1046*2**(k/12), .06, .7) for t, k in zip((707.25, 707.95, 708.55, 709.15, 709.75, 710.35, 710.95, 711.45), (0, 2, 4, 5, 7, 9, 11, 12))]; [tick(t, .30, 420) for t in (713.0, 713.5, 714.0, 714.5, 715.0, 715.5)]; bell(716.85, 1568, .09); bell(717.0, 2093, .06); wind(718.4, 724, .04); paper(727.4, .30); rec('door', 729.0, .20, 0, 1.6); wind(729.6, 787, .06)
[add(735.6+i*.5, bp(R.randn(int(.16*SR)), 900, 4200)*np.sin(np.linspace(0, np.pi, int(.16*SR))), .08) for i in range(6)]; [add(743.4+i*.55, bp(R.randn(int(.18*SR)), 800, 3800)*np.sin(np.linspace(0, np.pi, int(.18*SR))), .08) for i in range(8)]; [add(750.1+i*.2, bp(R.randn(int(.12*SR)), 900, 4200)*np.sin(np.linspace(0, np.pi, int(.12*SR))), .09) for i in range(9)]; [add(757.2+i*.5, bp(R.randn(int(.2*SR)), 700, 3600)*np.sin(np.linspace(0, np.pi, int(.2*SR))), .11) for i in range(6)]; boom(760.85, .75); growl(761.3, .24, 0); growl(765.6, .16, 2); paper(769.3, .22); paper(770.75, .42); bell(771.1, 1568, .09); boing(775.2, .16); rec('creak', 779.9, .10, 0, 1.2); thud(782.0, .28, 150)
rec('fire', 789.4, .05, 0, 3); [pop(795.85+i*.32, .28, 420+45*i) for i in range(5)]; [growl(799.5+i*.6, .09, i) for i in range(3)]; [thud(802.2+i*.5, .36, 230) for i in range(4)]; rec('creak', 803.4, .12, 0, 1.); whoosh(807.0, .36, .5); thud(807.4, .3, 200); [tick(814.4+i*.5, .13, 1000+(i % 2)*250) for i in range(8)]; bell(818.25, 2093, .16, 1.2); bell(818.45, 2637, .11, 1.1); rec('door', 818.3, .12, 0, 1.4); growl(820.0, .12, 1); chomp(829.9, .34); [chomp(830.3+i*.4, .16) for i in range(3)]; spark(833.3, .09); rec('cheer', 835.8, .26, 0, 5, 1.2); rec('clap', 836.1, .2); [spark(838.6+i*.34, .05, 6) for i in range(4)]; rec('door', 844.4, .2, 0, 1.); tick(845.1, .3, 500)
wind(845.5, 851, .04); wind(888.6, 899, .035); wind(912, 917, .035); [knock(t, .34) for t in (891.0,)]; rec('kids', 917.0, .07, 26, 8, 1.); chomp(925.4, .22); rec('squeak', 928.8, .04, 0, .8); [add(t, np.sin(2*np.pi*(560*T_(.11)-900*T_(.11)**2))*np.exp(-T_(.11)*20), .24) for t in (929.0, 929.25)]; bell(936.7, 2093, .12); [tick(940.9+i*.5, .10+.004*i, 1000+(i % 2)*250) for i in range(25)]; rec('door', 955.3, .16, 0, 1.6); bell(955.35, 2093, .15, 1.4); bell(955.55, 2637, .10, 1.3)
bell(968.4, 1760, .08); chomp(973.6, .30); spark(975.1, .11); rec('laugh', 987.2, .20, 10, 3.0, .8); rec('cheer', 987.9, .14, 2, 5.0, 1.5); boing(996.0, .14); rec('cheer', 997.6, .10, 8, 5.0, 1.5); growl(1005.0, .14, 2); rec('laugh', 1009.5, .14, 4, 1.8, .5); [spark(t, .06) for t in (1011.9, 1014.8, 1017.3, 1020.1)]; rec('cheer', 1011.1, .09, 6, 9.5, 2.); whoosh(1021.65, .5, .3); thud(1021.7, .4); growl(1026.6, .12, 1); spark(1038.2, .09); rec('birds', 1041.5, .07, 20, 23, 2.); growl(1049.6, .18, 0); growl(1057.2, .10, 2); wind(1065, 1071.4, .09); [add(1065.2+i*.75, bp(R.randn(int(.2*SR)), 700, 3600)*np.sin(np.linspace(0, np.pi, int(.2*SR))), .08) for i in range(8)]
[add(1077.0+i*.33, bp(R.randn(int(.2*SR)), 2200, 7200)*np.sin(np.linspace(0, np.pi, int(.2*SR))), .07) for i in range(4)]; thud(1078.95, .32, 220); rec('creak', 1080.4, .10, 0, .7); thud(1081.0, .3, 260); rec('birds', 1082.3, .07, 45, 28, 2.); [tick(1090.4+i, .10, 1000+(i % 2)*250) for i in range(8)]; bell(1098.5, 1568, .09); [add(1100.2+i*.62, bp(R.randn(int(.12*SR)), 500, 2600)*np.exp(-T_(.12)*22), .10) for i in range(18)]; paper(1114.6, .24); paper(1118.1, .34); paper(1121.9, .30); paper(1124.4, .26); chomp(1131.3, .28); spark(1138.75, .13); rec('cheer', 1139.6, .34, 0, 7.5, 2.5); rec('clap', 1139.9, .2); boom(1139.8, .4); [tick(1146.3, .3, 900)]
wind(1156, 1166.6, .02); tick(1160.0, .32, 500); [add(1162.4+i*1.5, bp(R.randn(int(1.1*SR)), 120, 700)*np.sin(np.linspace(0, np.pi, int(1.1*SR)))**2, .16) for i in range(3)]; rec('birds', 1166.6, .08, 70, 14, 2.); rec('birds', 1180, .08, 95, 9, 2.); bell(1186.8, 2093, .08)
# ---- the voice, the same loudness all the time
v = load(f'{A}/liam.mp3')[:, 0]; v = np.pad(v, (0, max(0, N-len(v))))[:N]; v = sosfilt(butter(2, 75, 'highpass', fs=SR, output='sos'), v).astype(np.float32); w = int(.4*SR); e = np.sqrt(np.maximum(ma(v**2, w), 0)+1e-9); act = e > .012; ref = np.median(e[act]); k = np.clip((ref/np.maximum(e, .02))**.45, .6, 1.9); k = ma(k, w).astype(np.float32); v = v*k; v = v/np.percentile(np.abs(v[act]), 99.5)*.62; v = np.tanh(v*1.15)/1.05
# ---- music: even it out, and lower it under the voice
m = np.zeros((N, 2), np.float32); PT = dict(p1=0, p2=191.3, p3=293.5, p4=499., p5=787.2, p6=955.)
for p, o in PT.items(): x = load(f'{HERE}/mu/{p}.mp3', 2); i = int(o*SR); x = x[:N-i]; m[i:i+len(x)] += x
w = int(3*SR); L = np.sqrt(np.maximum(ma((m**2).mean(1)[::100], w//100), 0)+1e-9); L = np.interp(np.arange(N), np.arange(len(L))*100, L); tgt = .064; m *= np.clip((tgt/np.maximum(L, .008))**.62, .35, 3.2)[:, None].astype(np.float32)
s = ma(np.abs(v[::100]) > .02, .35*SR/100); s = np.interp(np.arange(N), np.arange(len(s))*100, np.clip(s*2.2, 0, 1)); w = int(.18*SR); s = ma(s, w); m *= (1.52-.95*s)[:, None].astype(np.float32)
fd = int(1.6*SR); m[-fd:] *= np.linspace(1, 0, fd)[:, None]; x = v[:, None]+m*.95+np.tanh(fx*.9)*.80*(1-.32*s[:, None]); x = x/max(1., np.percentile(np.abs(x), 99.98)/.93); x = np.tanh(x*1.05)/np.tanh(1.05)*.95; x = x*(.86/np.abs(x).max()); wavfile.write(sys.argv[1], SR, (np.clip(x, -1, 1)*32767).astype(np.int16)); r = lambda a: 20*np.log10(np.sqrt((a**2).mean())+1e-9); print('voice', round(r(v[act]), 1), 'music', round(r(m*.95), 1), 'fx', round(r(np.tanh(fx*.9)*.8), 1), 'peak', round(float(np.abs(x).max()), 3))
# ---- where is the voice hard to hear?
o = (m*.95+np.tanh(fx*.9)*.80*(1-.32*s[:, None])).mean(1); q = int(.5*SR); n = len(v)//q; V = np.sqrt((v[:n*q].reshape(n, q)**2).mean(1)); O_ = np.sqrt((o[:n*q].reshape(n, q)**2).mean(1)+1e-9); d = 20*np.log10(V/O_+1e-9); bad = [(i*.5, round(float(d[i]), 1)) for i in range(n) if V[i] > .05 and d[i] < 5]; print('voice too low at', bad[:60], len(bad)); print('typical', np.percentile(d[V > .05], [5, 25, 50, 75]).round(1))
