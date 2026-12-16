"""Use a real voiceover recording (e.g. ElevenLabs mp3) for one of our Shorts.
usage: python3 vimport.py <video_name> <voice.mp3> [render]
Cuts the recording into the video's lines, re-times the captions to it, updates seg/plans.pkl.
Forced word timing comes from a local recogniser (pocketsphinx) matched to the known script."""
import sys, os, re, pickle, difflib, subprocess
import numpy as np, soundfile as sf
from pocketsphinx import Decoder
import shorts, more2
VID = dict(more2.VIDEOS2)
try:
    import more4, more5, more6, more7, more8, more9
    VID.update(more4.VIDEOS4); VID.update(more5.VIDEOS5); VID.update(more6.VIDEOS6); VID.update(more7.VIDEOS7); VID.update(more8.VIDEOS8); VID.update(more9.VIDEOS9)
    KEEP = set(more4.VIDEOS4) | set(more5.VIDEOS5) | set(more6.VIDEOS6) | set(more7.VIDEOS7) | set(more8.VIDEOS8) | set(more9.VIDEOS9)
except Exception as e: print('no more4', e)
shorts.VIDEOS = VID
FPS = shorts.FPS
norm = lambda w: re.sub(r"[^a-z']", '', w.lower())

def import_voice(name, mp3, lead=.06, trail=.18, tailscale=.7):
    lines = VID[name]['lines']
    subprocess.run(['ffmpeg','-v','error','-y','-i',mp3,'-ar','16000','-ac','1','-f','s16le','voice/_t.raw'], check=True)
    d = Decoder(samprate=16000); d.start_utt(); d.process_raw(open('voice/_t.raw','rb').read(), False, True); d.end_utt()
    rec = [(re.sub(r'\(\d\)','',s.word), s.start_frame/100, s.end_frame/100) for s in d.seg()
           if not s.word.startswith(('<','[')) ]
    script = [(i, w) for i,(fn,text,tail,fx) in enumerate(lines) for w in text.split()]
    A = [norm(w) for _,w in script]; B = [norm(w) for w,_,_ in rec]
    st = [None]*len(A)
    for tag,i1,i2,j1,j2 in difflib.SequenceMatcher(None, A, B, autojunk=False).get_opcodes():
        if tag == 'equal':
            for k in range(i2-i1): st[i1+k] = (rec[j1+k][1], rec[j1+k][2])
        elif tag == 'replace':        # recogniser misheard these: spread them over the span it heard
            t0, t1 = rec[j1][1], rec[j2-1][2]; ws = [len(A[k])+1 for k in range(i1,i2)]; at = t0
            for k,wv in zip(range(i1,i2), ws):
                st[k] = (at, at+(t1-t0)*wv/sum(ws)); at = st[k][1]
    # interpolate script words the recogniser got wrong
    idx = [k for k,v in enumerate(st) if v]
    for k in range(len(st)):
        if st[k]: continue
        p = max([j for j in idx if j < k], default=None); n = min([j for j in idx if j > k], default=None)
        t0 = st[p][1] if p is not None else 0.0; t1 = st[n][0] if n is not None else rec[-1][2]
        a = p+1 if p is not None else 0; b = n if n is not None else len(st)
        m = k-a; tot = b-a; st[k] = (t0+(t1-t0)*m/tot, t0+(t1-t0)*(m+1)/tot)
    audio, sr = sf.read(mp3, dtype='float32'); audio = audio if audio.ndim == 1 else audio.mean(1)
    plan = []; os.makedirs(f'seg/{name}', exist_ok=True)
    for i,(fn,text,tail,fx) in enumerate(lines):
        ks = [k for k,(li,_) in enumerate(script) if li == i]
        t0 = max(0, st[ks[0]][0]-lead); t1 = min(len(audio)/sr, st[ks[-1]][1]+trail)
        seg = audio[int(t0*sr):int(t1*sr)]
        seg24 = np.interp(np.arange(0, len(seg)/sr, 1/24000), np.arange(len(seg))/sr, seg).astype(np.float32)
        sf.write(f'seg/{name}/v{i:02d}.wav', seg24, 24000)
        sp = len(seg24)/24000
        dur = round((sp + .06 + tail*tailscale)*FPS)/FPS
        times = [(.03 + st[k][0]-t0, norm(script[k][1]) and (script[k][1] if name in KEEP else script[k][1].strip('.,!?'))) for k in ks]
        plan.append((fn, dur, times, sp))
    plans = pickle.load(open('seg/plans.pkl','rb')); plans[name] = plan
    pickle.dump(plans, open('seg/plans.pkl','wb'))
    for f in os.listdir(f'seg/{name}'):
        if re.match(r't\d\d\.mp4$', f): os.remove(f'seg/{name}/{f}')
    print(name, 'new length', round(sum(p[1] for p in plan),1), 's;', sum(1 for k in range(len(st)) if k in idx), '/', len(st), 'words matched directly')
    for p in plan: print(p[0], round(p[1],2), [(round(t,2),w) for t,w in p[2]][:3], '...')

if __name__ == '__main__':
    import_voice(sys.argv[1], sys.argv[2])
