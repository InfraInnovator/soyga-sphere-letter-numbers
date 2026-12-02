"""Soyga letter numbers vs ALL nine sphere manuscripts in Sigerist 1942, Fig. 4 (p. 302).

Fig. 4 was read by eye from the page scan (materials/sphere/sig_leaf65.jpg); '?' = Sigerist's own
query, stored as None.  Every manuscript is scored; the control takes the BEST of the nine for each
shuffle, so choosing the best-fitting manuscript is paid for.
"""
import random
ALPHA = "abcdefghiklmnopqrstuxyz"
SOYGA = [3, 3, 27, 29, 15, 3, 7, 6, 15, 16, 21, 23, 15, 9, 14, 21, 12, 9, 9, 16, 16, 16, 3]
N_ = None
MSS = {
    "Vercelli":          [3, 3, 24, 24, 15, 3, 7, 6, 15, 15, 21, 23, 15, 9, 14, 21, 13, 9, 8, 5, 6, 3, 3],
    "St Gall":           [3, 27, 15, 22, 12, 21, 15, 4, 12, 9, 6, 3, 18, 3, 18, 15, 18, 9, 11, 7, 6, 2, 1],
    "Florence":          [3, 6, 26, 25, 16, 3, 21, 18, 11, 26, 21, N_, 11, 9, 12, 9, 13, 14, 6, 7, 12, 2, 3],
    "BN 11411":          [3, 3, 22, 23, 12, 3, 7, 6, 15, 15, 21, 22, 16, 9, 24, 21, 13, 9, 8, 5, 6, 3, 3],
    "BN n.a.l. 1616":    [3, 3, 27, 26, 15, 3, 7, 3, 15, 15, 21, 23, 15, 8, 17, 21, 13, 9, 9, 6, 6, 3, 2],
    "BN 8663":           [3, 3, 26, 23, 17, 3, 21, 29, 12, 26, 21, 17, 15, 8, 12, 9, 13, 18, 6, 7, 13, 2, 3],
    "Orleans 276":       [3, 3, 22, 24, 15, 3, 7, 6, 15, 15, 25, 24, 15, 8, N_, 21, 12, 9, 9, 6, 15, 6, 3],
    "Bodley 718":        [3, 3, 28, 24, 25, 3, 7, 6, 15, 16, 21, 23, 15, 9, 14, 21, 12, 9, 9, 16, 10, 6, 3],
    "BN 1616 Wick p172": [3, 3, 15, 23, 15, 3, 7, 6, 15, 15, 20, 25, 15, 9, 14, 30, 13, 9, 8, 5, 6, 3, 3],
}
assert all(len(v) == 23 for v in MSS.values())
def sc(vals, ms): return sum(a == b for a, b in zip(vals, ms))
if __name__ == "__main__":
    for name, ms in sorted(MSS.items(), key=lambda kv: -sc(SOYGA, kv[1])):
        diff = [(ALPHA[i], SOYGA[i], ms[i]) for i in range(23) if SOYGA[i] != ms[i]]
        print("%-18s %2d/23   differs: %s" % (name, sc(SOYGA, ms), " ".join("%s:%s/%s" % d for d in diff)))
    # per-letter: is Soyga's value attested in ANY of the nine?
    un = [(ALPHA[i], SOYGA[i]) for i in range(23) if all(ms[i] != SOYGA[i] for ms in MSS.values())]
    print("Soyga values attested in none of the nine:", un)
    maj = []
    for i in range(23):
        col = [ms[i] for ms in MSS.values() if ms[i] is not None]
        maj.append(max(set(col), key=col.count))
    print("vs per-letter majority of the nine: %d/23" % sc(SOYGA, maj))
    rng = random.Random(0); v = SOYGA[:]; N = 300000; best = 0; ge = 0; top = max(sc(SOYGA, m) for m in MSS.values())
    for _ in range(N):
        rng.shuffle(v); b = max(sc(v, m) for m in MSS.values()); best = max(best, b); ge += b >= top
    print("control (Soyga values shuffled, best of nine, %d draws): max %d; P(>= %d) < %.0e" % (N, best, top, (ge + 1) / N))
    # how close are the nine to each other? (is Soyga inside the family's own spread?)
    names = list(MSS); pair = sorted(((sc([x if x is not None else -1 for x in MSS[a]], MSS[b]), a, b) for i, a in enumerate(names) for b in names[i + 1:]), reverse=True)
    print("closest pairs among the nine themselves:", pair[:4], "... median", pair[len(pair) // 2][0])
