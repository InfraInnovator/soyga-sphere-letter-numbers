"""Where do the Book of Soyga's letter numbers V (Section 18 verse) come from?

Hypothesis: V is a member of the medieval 'Sphere of Life and Death' (Sphere of Pythagoras /
Apuleius) onomantic letter-number family -- the table used to sum a patient's name, add the
moon's day, and divide by 30 (or 29).

Comparison table: the Vercelli manuscript sphere as transcribed by H. E. Sigerist, "The Sphere of
Life and Death in Early Mediaeval Manuscripts", Bull. Hist. Med. 11 (1942) 292-303, p. 299
(materials/sphere/sigerist1942_djvu.txt, line ~2892).  Sigerist notes no two published manuscripts
agree on every letter, but A=3 in 9/9, F=3 in 8/9, B=3 and Z=3 in 7/9.
"""
import random
ALPHA = "abcdefghiklmnopqrstuxyz"
SOYGA = dict(a=3, b=3, c=27, d=29, e=15, f=3, g=7, h=6, i=15, k=16, l=21, m=23, n=15, o=9, p=14,
             q=21, r=12, s=9, t=9, u=16, x=16, y=16, z=3)
VERCELLI = dict(a=3, b=3, c=24, d=24, e=15, f=3, g=7, h=6, i=15, k=15, l=21, m=23, n=15, o=9, p=14,
                q=21, r=13, s=9, t=8, u=5, x=6, y=3, z=3)
exact = [c for c in ALPHA if SOYGA[c] == VERCELLI[c]]
near = [c for c in ALPHA if abs(SOYGA[c] - VERCELLI[c]) == 1]
far = [(c, SOYGA[c], VERCELLI[c]) for c in ALPHA if abs(SOYGA[c] - VERCELLI[c]) > 1]
print("exact: %d/23 %s" % (len(exact), "".join(exact)))
print("off by one: %d %s" % (len(near), "".join(near)))
print("differ (letter, Soyga, Vercelli):", far)
print("Sigerist's consensus letters A,F,B,Z = 3: Soyga has", [SOYGA[c] for c in "afbz"])
rng = random.Random(0); vals = [SOYGA[c] for c in ALPHA]; N = 1_000_000; best = 0; ge = 0; tot = 0
for _ in range(N):
    rng.shuffle(vals)
    m = sum(v == VERCELLI[c] for v, c in zip(vals, ALPHA))
    tot += m; best = max(best, m); ge += m >= len(exact)
print("control: Soyga's own 23 values shuffled across letters, %d draws: mean %.2f exact, max %d, "
      "P(>= %d) < %.0e" % (N, tot / N, best, len(exact), (ge + 1) / N))
rng = random.Random(1); ge = 0; best = 0
for _ in range(N):
    m = sum(rng.randint(3, 29) == VERCELLI[c] for c in ALPHA)
    best = max(best, m); ge += m >= len(exact)
print("control: uniform random values 3..29: max %d, P(>= %d) < %.0e" % (best, len(exact), (ge + 1) / N))
