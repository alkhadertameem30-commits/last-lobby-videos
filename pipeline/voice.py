import re, json
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
from make import EPISODES, FPS
k = Kokoro('tts/kokoro-v1.0.onnx', 'tts/voices-v1.0.bin')

def say_text(t):
    t = t.replace('*','')
    return re.sub(r'\b[A-Z]{2,}\b', lambda m: m[0].lower(), t)

def lines(ep):
    """(start, room, text)"""
    at = 0; out = []
    E = EPISODES[ep]['shots']
    for i, s in enumerate(E):
        d = round(s[1]*FPS)/FPS
        for j, (start, text) in enumerate(s[2]):
            end = s[2][j+1][0] if j+1 < len(s[2]) else d
            out.append((at+start, end-start, say_text(text)))
        at += d
    return out, at

def speak(text, speed):
    a, sr = k.create(text, voice='am_michael', speed=speed, lang='en-us')
    loud = np.flatnonzero(np.abs(a) > .01)
    return a[max(0,loud[0]-500):loud[-1]+1500], sr

if __name__ == '__main__':
    for ep in EPISODES:
        ls, total = lines(ep)
        track = None
        for n,(start, room, text) in enumerate(ls):
            nxt = ls[n+1][0] if n+1 < len(ls) else total
            limit = min(room + .15, nxt - start) - .12
            speed = 1.05
            a, sr = speak(text, speed)
            while len(a)/sr > limit and speed < 1.45:
                speed = round(speed + .05, 2); a, sr = speak(text, speed)
            if track is None: track = np.zeros(int((total+2)*sr), np.float32)
            i = int((start+.06)*sr); track[i:i+len(a)] += a
            flag = 'OVER' if len(a)/sr > limit+.02 else ''
            print(ep, f'{start:5.1f} fit {limit:.2f} len {len(a)/sr:.2f} x{speed} {flag} {text}')
        track = track[:int(total*sr)]
        sf.write(f'seg/v{ep}.wav', track/np.abs(track).max()*.95, sr)
