import sys,re; from lib4 import *
import lib4
n=int(sys.argv[1]); load(n); src=open(f'film{n}.py').read()
for m in re.finditer(r"(?:since|said|cue)\((['\"])(.*?)\1(?:, (\d))?\)",src):
    try: lib4.cue(m.group(2),int(m.group(3) or 0))
    except Exception as e: print('BAD',m.group(2),m.group(3),e)
for m in re.finditer(r"\((['\"])([^'\"]*(?:'[^'\"]*)?)\1, s_\w+\)",src):
    try: lib4.cue(m.group(2))
    except Exception as e: print('BADSH',m.group(2),e)
print('ok')
