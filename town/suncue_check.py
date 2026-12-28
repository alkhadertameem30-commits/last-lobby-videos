"""which words in sun.py are not in the narration?"""
import re,os,sys; os.environ.setdefault('CUE','suncue.json'); from sunlib import span
s=open('sun.py').read(); bad=0
for m in re.finditer(r"(?:\bat|cue|span|S)\((?:f, )?(['\"])(.*?)\1(?:, (\d+))?",s):
    try: span(m.group(2),int(m.group(3) or 0))
    except KeyError as e: print('BAD',s.count('\n',0,m.start())+1,e); bad+=1
print('bad',bad)
