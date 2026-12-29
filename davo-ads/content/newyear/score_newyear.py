# Davo New Year reel — original music + SFX (numpy synthesis, no samples).
# Timeline (s): A 0-5.0 scooter / box falls & lands, B 5.0-8.2 box rolls & stops, C 8.2-11.77 box opens (glow),
# D 11.77-17.93 mascots dance, E 17.93-21.33 logo end card.
# Quiet sleigh-bell + music-box bed during the "story", a shimmer riser into the reveal, a full 120 BPM festive
# groove while the mascots dance, chimes on the logo. usage: python3 score_newyear.py <out.wav>
import sys, wave, numpy as np
SR = 48000; DUR = 21.33; N = int(SR * DUR); L = np.zeros(N); R = np.zeros(N); rng = np.random.default_rng(31)
A, B, C, D, E = 0.0, 5.0, 8.2, 11.77, 17.93
def ts(d): return np.arange(int(d * SR)) / SR
def add(sig, t0, g=1.0, pan=0.0):
    i = int(t0 * SR); j = min(N, i + len(sig))
    if j <= i or i < 0: return
    s = sig[:j - i]; L[i:j] += s * g * (1 - pan); R[i:j] += s * g * (1 + pan)
def lp(x, a):
    y = np.empty_like(x); s = 0.0
    for i, v in enumerate(x): s += a * (v - s); y[i] = s
    return y
def hp(x, a): return x - lp(x, a)
def nf(m): return 440 * 2 ** ((m - 69) / 12)
def noise(d): return rng.standard_normal(int(d * SR))
def bell(t0, m, g=.08, pan=0.0, d=1.6):
    x = ts(d); mod = np.sin(2 * np.pi * nf(m) * 3.5 * x) * 1.6 * np.exp(-x * 4)
    add(np.sin(2 * np.pi * nf(m) * x + mod) * np.exp(-x * 2.4) * g, t0, pan=pan)
def musicbox(t0, m, g=.06, pan=0.0):
    x = ts(1.4); s = np.sin(2 * np.pi * nf(m) * x) + .4 * np.sin(2 * np.pi * nf(m) * 3.01 * x) * np.exp(-x * 7)
    add(s * np.exp(-x * 3) * np.minimum(1, x / .002) * g, t0, pan=pan)
def sleigh(t0, g=.05, pan=0.0):           # sleigh-bell shake: cluster of tiny metallic pings
    for k in range(8):
        x = ts(.06); f = 5000 + rng.random() * 4000
        add(np.sin(2 * np.pi * f * x) * np.exp(-x * 70) * g * (.5 + rng.random()), t0 + rng.random() * .05, pan=pan)
def kick(t0, g=.6):
    x = ts(.35); add(np.sin(2 * np.pi * np.cumsum(120 * np.exp(-x * 26) + 46) / SR) * np.exp(-x * 9) * g, t0)
def clap(t0, g=.2):
    for d in (0, .009, .018):
        x = ts(.14); add(hp(noise(.14), .35) * np.exp(-x * 38) * g, t0 + d, pan=.1)
def bass(t0, m, d, g=.18):
    x = ts(d); add(np.tanh(2 * np.sin(2 * np.pi * nf(m) * x)) * np.exp(-x * 3) * g, t0)
def whoosh(tp, d=.5, g=.2, pan=0.0):
    x = ts(d); a = np.linspace(.02, .35, len(x)); n = noise(d); y = np.empty_like(n); s = 0.0
    for i, v in enumerate(n): s += a[i] * (v - s); y[i] = s
    add(y * np.sin(np.pi * x / d) ** 2 * g * 2.4, tp - d * .6, pan=pan)
def thud(t0, g=.7):                         # box on snow: low body + soft crunch
    x = ts(.5); add(np.sin(2 * np.pi * np.cumsum(90 * np.exp(-x * 18) + 45) / SR) * np.exp(-x * 11) * g, t0)
    add(lp(noise(.25), .25) * np.exp(-ts(.25) * 18) * g * .5, t0)
def crunch(t0, d, g=.12):
    x = ts(d); grains = (rng.random(len(x)) < .004).astype(float); add(lp(grains * rng.standard_normal(len(x)), .5) * 6 * g, t0)
def engine(t0, t1, g=.08):                  # scooter passing: buzzy tone with doppler and swell
    d = t1 - t0; x = ts(d); f = 95 * (1.12 - .24 * (x / d)); ph = np.cumsum(f) / SR
    s = np.sign(np.sin(2 * np.pi * ph)) * .6 + np.sin(4 * np.pi * ph) * .4
    env = np.exp(-((x / d - .45) / .28) ** 2); add(lp(s, .08) * env * g, t0, pan=-.4 + .8 * 0)
def shimmer(t0, d, g=.06):
    x = ts(d); f = 1800 + 3500 * (x / d) ** 2
    add(np.sin(2 * np.pi * np.cumsum(f) / SR) * (x / d) ** 1.5 * g, t0, pan=.3); add(hp(noise(d), .6) * (x / d) ** 2 * g * .6, t0, pan=-.3)
# ---- ambience: night wind + snow
x = ts(DUR); add(lp(noise(DUR), .01) * .05 * np.minimum(1, x / 1.0), 0)
# ---- story bed (A-C): soft music box melody + sleigh bells, 120 BPM feel
beat = .5; mel = [76, 79, 81, 79, 76, 74, 72, 74, 76, 76, 79, 84, 81, 79, 76, 74, 72, 76, 79, 84, 83, 81, 79, 76]
for k in range(int((D - .3) / beat)):
    t = .3 + k * beat; musicbox(t, mel[k % len(mel)], .045 if t < C else .03, pan=(k % 2 - .5) * .4)
    if k % 2 == 1: sleigh(t, .035, pan=.3)
engine(.0, 3.6, .1); whoosh(2.9, .45, .14)
thud(4.45, .65); crunch(4.45, .5)
whoosh(B + .05, .35, .12); crunch(B + .4, 1.4, .1); thud(B + 1.55, .45)
# ---- the reveal: flaps creak, glow shimmer, swell into the drop
crunch(C + .5, .4, .08); shimmer(C + .8, D - C - .8, .07)
for i, m in enumerate([72, 76, 79, 84, 88, 91]): bell(C + 1.3 + i * .12, m, .06, pan=(i % 2 - .5) * .5)
x = ts(1.2); add(hp(noise(1.2), .3) * (x / 1.2) ** 3 * .2, D - 1.2)
# ---- the dance: festive 120 BPM groove with a bright bell melody
prog = [[60, 64, 67], [57, 60, 64], [65, 69, 72], [67, 71, 74]]
mel2 = [79, 81, 83, 84, 83, 81, 79, 76, 77, 79, 81, 79, 77, 76, 74, 72]
k = 0
while D + k * beat / 2 < E + .2:
    t = D + k * beat / 2; ch = prog[int((t - D) // 2) % 4]
    if k % 2 == 0: kick(t, .55)
    if k % 4 == 2: clap(t, .2)
    sleigh(t + beat / 4, .05, pan=.4 if k % 2 else -.4)
    if k % 2 == 0: bass(t, ch[0] - 12, beat * .9, .16)
    if k % 2 == 0: bell(t, mel2[(k // 2) % 16], .07, pan=.2)
    k += 1
x = ts(E - D); add(sum(np.sin(2 * np.pi * nf(m) * x) for m in (60, 64, 67)) / 3 * .05 * np.minimum(1, x / .3), D)
# ---- end card: hop whoosh, logo pop chime, tagline sparkle, outro
whoosh(E + .3, .5, .16); kick(E + 1.25, .6)
for i, m in enumerate([84, 88, 91, 96]): bell(E + 1.25 + i * .07, m, .09, pan=(i % 2 - .5) * .6)
for i in range(6): sleigh(E + 1.3 + i * .12, .05, pan=(i % 2 - .5) * .6)
x = ts(DUR - E); add(sum(np.sin(2 * np.pi * nf(m) * x) for m in (72, 76, 79)) / 3 * np.exp(-x * .8) * .06 * np.minimum(1, x / .05), E + 1.25)
# ---- master
mix = np.stack([L, R], 1); fo = int(.6 * SR); mix[-fo:] *= np.linspace(1, 0, fo)[:, None]
mix = np.tanh(mix / np.abs(mix).max() * 1.2) / np.tanh(1.2) * .9
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype('<i2').tobytes())
print('ok')
