import sys, os, subprocess, wave, multiprocessing as mp
from eps import *

def frame(ep, i, t):
    E = EPISODES[ep]
    fn, d, caps, _ = E['shots'][i]
    img = np.ascontiguousarray(fn(t, d))
    cur = None
    for k,(s,text) in enumerate(caps):
        end = caps[k+1][0] if k+1 < len(caps) else d
        if s <= t < end: cur = (s,text)
    ending = (i == len(E['shots'])-1) and t > d-1.5
    if cur and not ending:
        pop(img, caption_img(cur[1]), t, -1 if i == 0 and cur[0] == 0 else cur[0], 530, 1400, .16)
    if not ending:
        blit(img, caption_img(E['title'], 52), W/2, 190)
    return img

def shot(job):
    ep, i = job
    d = EPISODES[ep]['shots'][i][1]
    out = f'seg/e{ep}_{i:02d}.mp4'
    p = subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
        '-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-threads','1',out+'.tmp.mp4'], stdin=subprocess.PIPE)
    for f in range(round(d*FPS)):
        p.stdin.write(frame(ep, i, f/FPS).tobytes())
    p.stdin.close()
    assert p.wait() == 0
    os.replace(out+'.tmp.mp4', out)
    return out

# ---------------- sound ----------------
SR = 44100
rng = np.random.default_rng(1)
def tt(d): return np.arange(int(d*SR))/SR
def lp(x, n): return np.convolve(x, np.ones(n)/n, 'same')
def sfx(name):
    if name == 'boom':
        t = tt(1.4); return (np.sin(2*np.pi*(70*t - 14*t*t))*np.exp(-t*3.2) + lp(rng.standard_normal(len(t)),60)*np.exp(-t*9)*1.6)*.75
    if name == 'whoosh':
        t = tt(.45); return lp(rng.standard_normal(len(t)),14)*np.sin(np.pi*t/.45)**2*.55
    if name == 'pop':
        t = tt(.14); return np.sin(2*np.pi*(420*t+2400*t*t))*np.exp(-t*26)*.4
    if name == 'ding':
        t = tt(.8); return (np.sin(2*np.pi*988*t)+.6*np.sin(2*np.pi*1319*t)*(t>.09))*np.exp(-t*6)*.22
    if name == 'tick':
        t = tt(.08); return np.sin(2*np.pi*1500*t)*np.exp(-t*70)*.3
    if name == 'glitch':
        t = tt(.45); step = np.repeat(rng.uniform(-1,1,len(t)//600+1),600)[:len(t)]
        return (np.sign(np.sin(2*np.pi*(300+240*step)*t))*.5 + step*.5)*.17*(np.sin(2*np.pi*22*t)>-.3)
    if name == 'heart':
        t = tt(.8); x = np.zeros(len(t))
        for s in (0,.24):
            u = np.clip(t-s,0,None); x += np.sin(2*np.pi*55*u)*np.exp(-u*16)*(t>=s)
        return x*.8
    if name == 'sting':
        t = tt(1.5); x = sum(np.sin(2*np.pi*f*t + np.sin(2*np.pi*6*t)) for f in (622,659,932))
        return x*np.minimum(t*40,1)*np.exp(-t*2.6)*.13
    if name == 'steps':
        t = tt(1.8); x = np.zeros(len(t))
        for k in range(5):
            u = np.clip(t-k*.35,0,None); x += lp(rng.standard_normal(len(t)),30)*np.exp(-u*45)*(t>=k*.35)
        return x*.9

def music(kind, d):
    t = tt(d)
    if kind == 'dark':
        x = sum(np.sin(2*np.pi*f*t)*a for f,a in ((55,.5),(55.6,.4),(82.4,.25),(110.3,.12),(233,.025)))
        x *= .75 + .25*np.sin(2*np.pi*.23*t)
        x = x*.16 + lp(rng.standard_normal(len(t)),90)*.12
    else:
        x = np.zeros(len(t)); notes = (523,659,784,659,587,698,880,698)
        for k in range(int(d/.3)+1):
            u = t - k*.3; m = u >= 0
            x[m] += np.sin(2*np.pi*notes[k%8]*u[m])*np.exp(-u[m]*9)*.09
    f = int(.15*SR); ramp = np.ones(len(t)); ramp[:f] = np.linspace(0,1,f); ramp[-f:] = np.linspace(1,0,f)
    return x*ramp

def audio(ep):
    E = EPISODES[ep]; lens = [round(s[1]*FPS)/FPS for s in E['shots']]
    total = sum(lens); x = np.zeros(int(total*SR)+SR*2)
    def add(a, at):
        i = int(at*SR); n = min(len(a), len(x)-i); x[i:i+n] += a[:n]
    m = E['music'] + [(None,total)]
    for (k,s),(_,e) in zip(m, m[1:]): add(music(k,e-s), s)
    at = 0
    for s,l in zip(E['shots'], lens):
        for when,name in s[3]: add(sfx(name), at+when)
        at += l
    x = np.tanh(x[:int(total*SR)]*1.1)*.85
    with wave.open(f'seg/e{ep}.wav','wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((x*32767).astype(np.int16).tobytes())

def finish(ep):
    audio(ep)
    with open(f'seg/e{ep}.txt','w') as f:
        for i in range(len(EPISODES[ep]['shots'])): f.write(f"file 'e{ep}_{i:02d}.mp4'\n")
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'seg/e{ep}.txt','-i',f'seg/e{ep}.wav',
        '-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',
        f'out/forgotten_player_part{ep}.mp4'], check=True)

def script(ep):
    at = 0; lines = [f'PART {ep}']
    for s in EPISODES[ep]['shots']:
        d = round(s[1]*FPS)/FPS
        for start,text in s[2]:
            lines.append(f'{int((at+start)//60)}:{(at+start)%60:04.1f}  {text.replace("*","")}')
        at += d
    lines.append(f'(video length {at:.1f} s)')
    return '\n'.join(lines)

if __name__ == '__main__':
    os.makedirs('seg', exist_ok=True); os.makedirs('out', exist_ok=True)
    if sys.argv[1] == 'still':
        # one frame per shot, contact sheet per episode
        for ep in EPISODES:
            tiles = [cv2.resize(frame(ep,i,s[1]*float(sys.argv[2])), (324,576), interpolation=cv2.INTER_AREA) for i,s in enumerate(EPISODES[ep]['shots'])]
            while len(tiles) % 5: tiles.append(np.zeros_like(tiles[0]))
            sheet = np.vstack([np.hstack(tiles[k:k+5]) for k in range(0,len(tiles),5)])
            cv2.imwrite(f'sheet{ep}.jpg', sheet[..., ::-1])
    else:
        jobs = [(e,i) for e in EPISODES for i in range(len(EPISODES[e]['shots']))]
        with mp.Pool(2) as pool:
            for o in pool.imap_unordered(shot, jobs): print(o, flush=True)
        for e in EPISODES: finish(e)
        open('out/voiceover_script.txt','w').write('\n\n'.join(script(e) for e in EPISODES)+'\n')
