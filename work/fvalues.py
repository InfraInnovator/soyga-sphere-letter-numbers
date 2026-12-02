"""Sub-problem 1: where do Reeds's 23 f-values come from?

Tests three zero/one-parameter links between f and tables printed in the Book of Soyga
itself (Kupin 2014 edition), each with a null control, plus a bounded closed-form search.
"""
import itertools, random
from soyga import ALPHA, F, V as POS

f = [F[c] for c in ALPHA]

# (A) Section 18 verse (edition pp. 195-196; Sloane 8 ff. 64v-65r): the book's letter numbers.
#     "Three numbers z and b; a and f ... H six ... G seven ... O,T,S nine ... R twelve ...
#      P fourteen ... E,N,I fifteen ... V,K,X,Y sixteen ... L,Q twenty-one ... M twenty-three
#      ... C twenty-seven ... D twenty-nine"
VERSE = dict(a=3, b=3, f=3, z=3, h=6, g=7, o=9, t=9, s=9, r=12, p=14, e=15, n=15, i=15,
             u=16, k=16, x=16, y=16, l=21, q=21, m=23, c=27, d=29)
assert sorted(VERSE) == sorted(ALPHA)
print("(A) f(W) = V(W) - k (mod 23), V = Section 18 verse values; matches per offset k:")
hits = {k: sum((VERSE[c] - k) % 23 == F[c] % 23 for c in ALPHA) for k in range(23)}
print("   ", {k: h for k, h in hits.items() if h}, "-> k=1 gives %d/23" % hits[1])
print("    rule cost: log2(23) = 4.5 bits (the offset) vs 23*log2(23) = 104 bits for the raw table")
rng = random.Random(1)
best = []
for _ in range(100000):
    g = [rng.randrange(23) for _ in range(23)]
    best.append(max(sum((VERSE[c] - k) % 23 == g[i] for i, c in enumerate(ALPHA)) for k in range(23)))
print("    null: 100k uniform random f-tables, best offset each: max %d/23, mean %.2f; analytic P(23/23) = 23^-22 = %.0e"
      % (max(best), sum(best) / len(best), 23.0 ** -22))
best = []
for _ in range(100000):
    g = f[:]; rng.shuffle(g)
    best.append(max(sum((VERSE[c] - k) % 23 == g[i] for i, c in enumerate(ALPHA)) for k in range(23)))
print("    null: 100k shuffles of the true f multiset: max %d/23, mean %.2f" % (max(best), sum(best) / len(best)))

# word sums the treatise itself states (edition footnotes 26,31,54,59,63,65-67,69-74,78-83; text p.5107)
SUMS = dict(patercreator=140, creatorrerum=165, pra=29, tro=30, eer=42, cre=54, sanguis=74, san=27,
            guis=47, ato=21, flec=66, ma=26, rre=39, colera=87, rum=51, melancolia=152, me=38, lan=39,
            co=36, li=36, atropsidarap=132)
ok = [w for w, s in SUMS.items() if sum(VERSE[c] for c in w) == s]
print("    cross-check of V against %d word-sums stated elsewhere in the treatise: %d agree" % (len(SUMS), len(ok)),
      [w for w in SUMS if w not in ok])

# (B) Section 27 preface to the tables (edition p.526-530; Sloane 8 f.100r-v): a number per letter NAME
NAMES = dict(a=("a", 3), b=("be", 18), c=("ce", 42), d=("de", 44), e=("e", 15), f=("ef", 18), g=("ge", 22),
             h=("h", 6), i=("i", 15), k=("ka", 19), l=("el", 36), m=("em", 38), n=("en", 30), o=("o", 9),
             p=("pe", 29), q=("quu", 53), r=("er", 26), s=("es", 23), t=("te", 24), u=("u", 16), x=("ex", 31))
bad = {c: (nm, v, sum(VERSE[x] for x in nm)) for c, (nm, v) in NAMES.items() if sum(VERSE[x] for x in nm) != v}
print("(B) preface number = sum of verse values over the letter's NAME: %d/%d exact; misses (name, MS, predicted):"
      % (len(NAMES) - len(bad), len(NAMES)), bad)

# (C) same preface: a 23-letter list 'in the correct order' -- compare with the top-row successor W + f(W)
LIST = "c d f i t h u n z b h l d y e n e c d m n o b".split()
succ = [ALPHA[(POS[c] - 1 + F[c]) % 23] for c in ALPHA]
miss = [(ALPHA[i], LIST[i], succ[i]) for i in range(23) if LIST[i] != succ[i]]
print("(C) preface list vs successor table a->a+f(a), b->b+f(b), ...: %d/23; misses (W, MS, predicted): %s"
      % (23 - len(miss), miss))
print("    null: P(>=22/23 by chance, uniform letters) = %.0e" % ((1 + 23 * 22) / 23.0 ** 23))

# (D) bounded closed-form search: is f (or V) a low-degree function of alphabet position?
print("(D) closed forms in alphabet position x=1..23 (mod 23):")
print("    f takes the value 15 at 4 letters (k,u,x,y) and V takes 16 at the same 4, so no polynomial of")
print("    degree <= 3 over GF(23) can equal either (a degree-d polynomial hits a value <= d times). Exhaustive:")
import array
def best_poly(target, deg):
    b = 0
    xs = range(1, 24)
    pw = [[pow(x, d, 23) for x in xs] for d in range(deg + 1)]
    for co in itertools.product(range(23), repeat=deg + 1):
        m = 0
        for i in range(23):
            if sum(c * pw[d][i] for d, c in enumerate(co)) % 23 == target[i]:
                m += 1
        if m > b: b = m
    return b
for deg in (1, 2, 3):
    real = best_poly([x % 23 for x in f], deg)
    nul = []
    for _ in range(20 if deg < 3 else 5):
        g = f[:]; rng.shuffle(g); nul.append(best_poly([x % 23 for x in g], deg))
    print("    degree %d (%d rules, %.1f bits): best fit to f = %d/23; shuffled-f controls best = %s"
          % (deg, 23 ** (deg + 1), (deg + 1) * 4.52, real, sorted(nul)))
def best_exp(target):
    b = 0
    for a in range(23):
        for g in range(1, 23):
            for c in range(23):
                b = max(b, sum((a * pow(g, x, 23) + c) % 23 == target[x - 1] for x in range(1, 24)))
    return b
nul = []
for _ in range(20):
    g = f[:]; rng.shuffle(g); nul.append(best_exp([x % 23 for x in g]))
print("    a*g^x+c (11638 rules, 13.5 bits): best fit to f = %d/23; shuffled-f controls best = %s"
      % (best_exp([x % 23 for x in f]), sorted(nul)))
