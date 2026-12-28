"""which signs, clocks and buttons appear and when -> json"""
import play, sunlib
from sun import *
t = 0.; bad = 0
while t < END-.05:
    i = max(0, bisect.bisect_right(ST, t)-1); a, fn = SH[i]; b = ST[i+1] if i+1 < len(ST) else END; f = Frame(t, t-a, b-a, ())
    try: fn(f)
    except Exception as x: bad += 1; bad < 6 and print('FAIL', t, fn.__name__, str(x)[:120])
    t += .33
json.dump(sorted(play.LOG), open(sys.argv[1], 'w')); print(len(play.LOG), 'events', bad, 'bad')
