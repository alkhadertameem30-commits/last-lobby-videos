"""my script + whisper word times -> a time for every word of the script. python align.py script.txt words.json cue.json"""
import re, json, sys, difflib
def norm(w): return re.sub(r"[^a-z0-9']", '', w.lower().replace('’', "'"))
def load(script, words):
    W = json.load(open(words)); M = []
    for w, a, b in W:           # glue "1" ",000" and "5" ":46"
        if M and re.match(r'^[,:.]\d', w) and re.search(r'\d$', M[-1][0]): M[-1] = [M[-1][0]+w, M[-1][1], b]
        else: M.append([w, a, b])
    t = open(script).read(); S = []; sid = 0; pid = 0
    for par in t.split('\n\n'):
        par = re.sub(r'\[[^\]]*\]', ' ', par).strip()
        if not par: continue
        for sen in re.split(r'(?<!Mrs\.)(?<=[.!?])["”]?\s+(?=["“A-Z0-9])', par):
            for w in sen.split():
                if norm(w): S.append([w, None, None, sid, pid])
            sid += 1
        pid += 1
    a, b = [norm(x[0]) for x in S], [norm(x[0]) for x in M]; sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    for i, j, n in sm.get_matching_blocks():
        for k in range(n): S[i+k][1], S[i+k][2] = M[j+k][1], M[j+k][2]
    i = 0; N = len(S); miss = 0
    while i < N:                # words that were heard differently: share the time between the neighbours
        if S[i][1] is None:
            j = i
            while j < N and S[j][1] is None: j += 1
            p = S[i-1][2] if i else 0.; q = S[j][1] if j < N else M[-1][2]
            # use the times of the unmatched heard words if there are some
            L = [len(norm(S[k][0]))+1 for k in range(i, j)]; T = sum(L); u = p
            for k in range(i, j): v = u+(q-p)*L[k-i]/T; S[k][1], S[k][2] = round(u, 2), round(v, 2); u = v
            miss += j-i; i = j
        else: i += 1
    return S, miss
if __name__ == '__main__':
    S, miss = load(sys.argv[1], sys.argv[2]); json.dump(S, open(sys.argv[3], 'w')); print(len(S), 'words', miss, 'guessed'); cur = -1; out = []
    for w, a, b, s, p in S:
        if s != cur: out.append([a, [w]]); cur = s
        elif len(out[-1][1]) < 3: out[-1][1].append(w)
    print(' | '.join(f'{a:.1f} {" ".join(x)}' for a, x in out))
