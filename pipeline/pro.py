import numpy as np, pyworld as pw
def f0std(a, sr):
    f0,_ = pw.harvest(a.astype(np.float64), sr, f0_floor=70, f0_ceil=400, frame_period=10)
    v = f0[f0>0]; return (12*np.log2(v/np.median(v))).std() if len(v) else 0
def act(a, sr, expand=1.5, tilt=0.0, shift=0.0, swell=0.35, jitter=0.0):
    """Reshape intonation with WORLD: widen pitch movement, tilt the line up/down (semitones), swell loudness with pitch."""
    x = a.astype(np.float64); fp = 8.0
    f0, t = pw.harvest(x, sr, f0_floor=70, f0_ceil=400, frame_period=fp)
    sp = pw.cheaptrick(x, f0, t, sr); ap = pw.d4c(x, f0, t, sr)
    v = f0 > 0
    if v.sum() < 10: return a
    # smooth in log domain so the contour is not jumpy
    lf = np.log2(np.where(v, f0, np.nan)); idx = np.arange(len(lf))
    lf[~v] = np.interp(idx[~v], idx[v], lf[v]); k = 5; lfs = np.convolve(np.pad(lf,(k//2,k//2),'edge'), np.ones(k)/k, 'valid')
    med = np.median(lfs[v]); dev = lfs - med
    prog = np.linspace(0, 1, len(lfs))
    rng = np.random.default_rng(1); wob = np.convolve(rng.standard_normal(len(lfs)), np.ones(9)/9, 'same')*jitter
    new = med + dev*expand + (tilt*(prog-.5) + shift + wob)/12
    f0n = np.where(v, 2**new, 0)
    y = pw.synthesize(f0n, sp, ap, sr, fp)
    # louder on pitch peaks, softer on dips: makes stress audible
    g = 1 + swell*np.clip(dev*expand*12/4, -1, 1); g = np.interp(np.arange(len(y))/sr*1000/fp, idx, g)
    y = y*g
    y = y/ max(1e-6, np.abs(y).max()) * np.abs(a).max()
    return y.astype(np.float32)
