"""Compose an original, royalty-free ambient track (warm pad + soft piano arpeggio + bass) and save as WAV.
usage: python3 music.py out.wav seconds"""
import sys, numpy as np, wave

SR = 44100
out, DUR = sys.argv[1], float(sys.argv[2])
TR = int(sys.argv[3]) if len(sys.argv) > 3 else 0
BPM = float(sys.argv[4]) if len(sys.argv) > 4 else 76
SEED = int(sys.argv[5]) if len(sys.argv) > 5 else 7; beat = 60 / BPM; bar = beat * 4
N = int(SR * (DUR + 3))                      # extra tail for reverb, trimmed later
L = np.zeros(N); R = np.zeros(N)

def hz(m): return 440 * 2 ** ((m - 69) / 12)
# D major: D  A  Bm  G | D  A  G  D(resolve on end card)
CH = [[50, 57, 62, 66], [45, 57, 61, 64], [47, 54, 59, 62], [43, 55, 59, 62],
      [50, 57, 62, 66], [45, 57, 61, 64], [43, 55, 59, 62], [50, 57, 62, 69]]
if SEED % 2 == 0:   # alternate progression: I - vi - IV - V
    CH = [[50, 57, 62, 66], [47, 54, 59, 62], [43, 55, 59, 62], [45, 57, 61, 64]] * 2
    CH[-1] = [50, 57, 62, 69]
CH = [[n + TR for n in c] for c in CH]

def env_adsr(n, a, d, s, r):
    e = np.ones(n) * s
    A, D, Rr = int(a * SR), int(d * SR), int(r * SR)
    e[:A] = np.linspace(0, 1, A); e[A:A + D] = np.linspace(1, s, D)
    if Rr: e[-Rr:] *= np.linspace(1, 0, Rr)
    return e

def lowpass(x, cutoff):
    a = np.exp(-2 * np.pi * cutoff / SR); y = np.zeros_like(x); acc = 0.0
    # vectorised one-pole via lfilter-like recursion in chunks
    from scipy.signal import lfilter
    return lfilter([1 - a], [1, -a], x)

def add(buf, start, sig):
    i = int(start * SR); j = min(N, i + len(sig)); buf[i:j] += sig[:j - i]

t_bar = np.arange(int(bar * SR * 1.25)) / SR
nb = int(np.ceil(DUR / bar))
if nb > len(CH): CH = CH[:-1] * ((nb // (len(CH) - 1)) + 1)
CH = CH[:nb - 1] + [CH[-1] if len(CH) else [50,57,62,69]]
CH[-1] = [50 + TR, 57 + TR, 62 + TR, 69 + TR]
for b, chord in enumerate(CH):
    st = b * bar
    if st > DUR: break
    # pad: detuned soft saws, low-passed, slow attack
    pad = np.zeros_like(t_bar)
    for m in chord[1:]:
        for det in (-0.06, 0.06):
            f = hz(m + det)
            ph = (t_bar * f) % 1.0
            pad += (2 * ph - 1) * 0.5 + np.sin(2 * np.pi * f * t_bar) * 0.5
    pad = lowpass(pad, 1400) * env_adsr(len(t_bar), 0.9, 0.5, 0.85, 1.0) * 0.035
    add(L, st, pad * 1.0); add(R, st, pad * 0.92)
    # bass: root, soft sine with 2nd harmonic
    f = hz(chord[0] - 12 + 12)
    tb = t_bar[:int(bar * SR)]
    bass = (np.sin(2 * np.pi * f * tb) + 0.25 * np.sin(4 * np.pi * f * tb)) * env_adsr(len(tb), 0.03, 0.6, 0.55, 0.4) * 0.12
    add(L, st, bass); add(R, st, bass)
    # piano-ish arpeggio: 8th notes, pattern up the chord + octave
    notes = [chord[1] + 12, chord[2] + 12, chord[3] + 12, chord[2] + 12 + 12 if b % 2 else chord[3] + 24,
             chord[3] + 12, chord[2] + 12, chord[1] + 24, chord[2] + 12]
    if b == len(CH) - 1: notes = [chord[1] + 12, chord[2] + 12, chord[3] + 12, chord[3] + 24]   # gentle ending
    step = beat / 2 if b != len(CH) - 1 else beat
    for k, m in enumerate(notes):
        f = hz(m); tn = np.arange(int(2.2 * SR)) / SR
        tone = (np.sin(2 * np.pi * f * tn) + 0.35 * np.sin(4 * np.pi * f * tn) * np.exp(-tn * 3) + 0.12 * np.sin(6 * np.pi * f * tn) * np.exp(-tn * 5))
        tone *= np.exp(-tn * 2.4) * np.minimum(1, tn / 0.004)
        vel = 0.085 * (1.0 if k % 2 == 0 else 0.75)
        pan = 0.5 + 0.35 * np.sin(k * 1.3 + b)
        add(L, st + k * step, tone * vel * (1 - pan) * 2 * 0.7)
        add(R, st + k * step, tone * vel * pan * 2 * 0.7)

# airy texture: filtered noise swell
noise = np.random.default_rng(SEED).standard_normal(N)
air = lowpass(noise, 900) - lowpass(noise, 250)
swell = 0.5 + 0.5 * np.sin(2 * np.pi * np.arange(N) / SR / (bar * 2) - np.pi / 2)
L += air * swell * 0.012; R += np.roll(air, 1500) * swell * 0.012

# reverb: convolve with decaying noise impulse (stereo-decorrelated)
from scipy.signal import fftconvolve
rng = np.random.default_rng(3); ir_len = int(2.6 * SR); ti = np.arange(ir_len) / SR
irL = rng.standard_normal(ir_len) * np.exp(-ti * 2.2); irR = rng.standard_normal(ir_len) * np.exp(-ti * 2.2)
irL = lowpass(irL, 5000); irR = lowpass(irR, 5000)
irL /= np.sqrt((irL ** 2).sum()); irR /= np.sqrt((irR ** 2).sum())
wet = 0.32
L2 = L * (1 - wet) + fftconvolve(L, irL)[:N] * wet
R2 = R * (1 - wet) + fftconvolve(R, irR)[:N] * wet

n = int(DUR * SR)
st = np.vstack([L2[:n], R2[:n]])
fi, fo = int(0.8 * SR), int(1.8 * SR)
st[:, :fi] *= np.linspace(0, 1, fi); st[:, -fo:] *= np.linspace(1, 0, fo) ** 1.5
st /= np.abs(st).max() / 0.85                # peak ≈ -1.4 dBFS
pcm = (st.T * 32767).astype(np.int16)
with wave.open(out, "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
rms = np.sqrt((st ** 2).mean()); print("ok", round(DUR, 2), "s, rms dBFS", round(20 * np.log10(rms), 1))
