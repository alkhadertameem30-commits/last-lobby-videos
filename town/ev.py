"""which signs, puffs, clocks appear and when -> ev.json"""
import play
from film import *
t = float(sys.argv[2]) if len(sys.argv) > 2 else 0.; e = float(sys.argv[3]) if len(sys.argv) > 3 else END; bad = 0
while t < e:
    i = max(0, __import__('bisect').bisect_right(ST, t)-1); a, fn = SH[i]; b = ST[i+1] if i+1 < len(ST) else END; f = Frame(t, t-a, b-a, ())
    try: fn(f)
    except Exception as x: bad += 1; bad < 6 and print('FAIL', t, fn.__name__, str(x)[:120])
    t += .33
json.dump(sorted(play.LOG), open(sys.argv[1], 'w')); print(len(play.LOG), 'events', bad, 'bad')
