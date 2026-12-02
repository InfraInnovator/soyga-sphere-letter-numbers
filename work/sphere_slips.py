"""Are Soyga's 5 disagreements with Bodley 718 ordinary Roman-numeral copying slips?

Slip model (frozen before scoring): numerals written additively as medieval scribes did
(iiii, viiii, no subtractive iv/ix); a 'slip' = one character inserted or deleted.
Score = letters that are exact OR one slip apart.  Control: Soyga's values shuffled across
letters, best of the nine Sigerist manuscripts, same slip allowance.
"""
import random
from sphere9 import ALPHA, SOYGA, MSS

def roman(n):
    out = ""
    for v, s in ((10, "x"), (5, "v"), (1, "i")):
        out += s * (n // v); n %= v
    return out
def one_slip(a, b):
    ra, rb = roman(a), roman(b)
    if abs(len(ra) - len(rb)) != 1: return False
    lo, hi = (ra, rb) if len(ra) < len(rb) else (rb, ra)
    return any(hi[:i] + hi[i + 1:] == lo for i in range(len(hi)))
def score(vals, ms):
    ex = sum(a == b for a, b in zip(vals, ms))
    sl = sum(b is not None and a != b and one_slip(a, b) for a, b in zip(vals, ms))
    return ex, sl

if __name__ == "__main__":
    bod = MSS["Bodley 718"]
    print("Soyga vs Bodley 718, letter by letter where they differ:")
    for i, c in enumerate(ALPHA):
        if SOYGA[i] != bod[i]:
            others = sorted({ms[i] for ms in MSS.values() if ms[i] is not None})
            print("  %s  Soyga %2d %-7s Bodley %2d %-7s one-character slip: %-5s  (values in the nine: %s)"
                  % (c, SOYGA[i], roman(SOYGA[i]), bod[i], roman(bod[i]), one_slip(SOYGA[i], bod[i]), others))
    for name, ms in sorted(MSS.items(), key=lambda kv: -sum(score(SOYGA, kv[1]))):
        ex, sl = score(SOYGA, ms); print("  %-18s exact %2d + one-slip %d = %2d/23" % (name, ex, sl, ex + sl))
    top = max(sum(score(SOYGA, m)) for m in MSS.values())
    rng = random.Random(0); v = SOYGA[:]; N = 200000; best = 0; ge = 0; tot = 0
    for _ in range(N):
        rng.shuffle(v); b = max(sum(score(v, m)) for m in MSS.values()); best = max(best, b); ge += b >= top; tot += b
    print("control (shuffled, best of nine, slips allowed, %d draws): mean %.1f, max %d; P(>= %d) < %.0e" % (N, tot / N, best, top, (ge + 1) / N))
