import numpy as np, soundfile as sf, subprocess
from voice import k, lines, EPISODES
style = 0.65*k.get_voice_style('am_fenrir') + 0.35*k.get_voice_style('am_onyx')
def speak(text, speed):
    a, sr = k.create(text, voice=style, speed=speed, lang='en-us')
    loud = np.flatnonzero(np.abs(a) > .008)
    return a[max(0,loud[0]-600):loud[-1]+2400], sr
for ep in EPISODES:
    ls, total = lines(ep); track = None
    for n,(start, room, text) in enumerate(ls):
        nxt = ls[n+1][0] if n+1 < len(ls) else total
        limit = min(room+.2, nxt-start) - .1
        speed = .95
        a, sr = speak(text, speed)
        while len(a)/sr > limit and speed < 1.4:
            speed = round(speed+.05, 2); a, sr = speak(text, speed)
        print(ep, f'{start:5.1f} {len(a)/sr:.2f}/{limit:.2f} x{speed}', 'OVER' if len(a)/sr > limit+.03 else '', text)
        f = int(.012*sr); a = a.copy(); a[:f] *= np.linspace(0,1,f); a[-f:] *= np.linspace(1,0,f)
        if track is None: track = np.zeros(int((total+2)*sr), np.float32)
        i = int((start+.05)*sr); track[i:i+len(a)] += a
    sf.write(f'seg/w{ep}.wav', track[:int(total*sr)]/np.abs(track).max()*.9, sr)

    # warm voice + light room; widen the backing track; duck it under the voice
    fc = ("[2:a]aresample=48000,highpass=f=65,"
          "equalizer=f=130:t=q:w=1:g=3,equalizer=f=350:t=q:w=1.2:g=-2,equalizer=f=3500:t=q:w=1:g=2.5,"
          "deesser=i=0.3,acompressor=threshold=-20dB:ratio=3:attack=6:release=150:makeup=2.5,"
          "aecho=0.9:0.9:37|61:0.10|0.06,pan=stereo|c0=c0|c1=c0,asplit=2[v][key];"
          "[1:a]aresample=48000,pan=stereo|c0=c0|c1=c0,haas=level_in=1:level_out=1:side_gain=0.6,volume=0.55[bed];"
          "[bed][key]sidechaincompress=threshold=0.025:ratio=4:attack=12:release=350[duck];"
          "[duck][v]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]")
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'out/forgotten_player_part{ep}.mp4','-i',f'seg/e{ep}.wav','-i',f'seg/w{ep}.wav',
        '-filter_complex',fc,'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',
        f'out/forgotten_player_part{ep}_final.mp4'], check=True)
