"""Soyga letter numbers vs the Anglo-Saxon 'Apuleian Sphere' manuscripts.

Source: L. S. Chardonnens, Anglo-Saxon Prognostics, 900-1100: Study and Texts (Brill 2007),
Appendix 4 table 30 (p. 561, seven redactions of the small-number letter values) and the edited
texts 2/5 (London, BL Cotton Tiberius C. vi, fol. 6v) and 2/10 (Oxford, Bodley 579, fols 49v-50r).
Values keyed by eye from the page scan / edition text; where the editor emended the manuscript,
the RAW manuscript reading is used and noted.

All candidates (9 from Sigerist + 7 redactions + 2 raw manuscripts) are scored, and the control
takes the best of all of them per shuffle.
"""
import random
from sphere9 import ALPHA, SOYGA, MSS
from sphere_slips import one_slip, roman

RED = {  # Chardonnens table 30, columns 1-7 (blank = not in the table -> None)
    "red.1 (texts 1,3)":        [3,3,22,24,15,3,7,6,15,15,21,23,15,8,14,21,13,9,8,5,6,3,3],
    "red.2 (text 2)":           [3,3,22,23,15,3,7,6,15,15,21,26,15,9,14,21,13,9,8,5,6,3,3],
    "red.3 (4aI,12aI)":         [3,3,28,24,15,3,7,6,15,6,21,26,15,8,14,21,13,9,8,5,10,3,3],
    "red.4 (4aII,6aII,12aII)":  [3,3,28,24,15,3,7,6,15,15,21,23,15,9,14,21,12,9,9,6,16,6,3],
    "red.5 (5aI,10aI)":         [3,3,28,24,25,3,7,6,15,16,21,23,15,9,14,21,12,9,9,16,10,6,3],
    "red.6 (6aI)":              [3,3,22,23,15,3,7,6,15,16,None,None,None,None,None,None,None,None,None,None,6,3,3],
    "red.7 (text 7)":           [3,3,22,24,15,3,7,6,15,6,21,26,15,8,14,21,13,9,8,5,10,3,2],
}
RAW = {  # manuscript readings before editorial emendation
    "Cotton Tiberius C. vi f.6v (raw; D xxviiii)": [3,3,28,29,25,3,7,6,15,16,21,23,15,9,14,21,12,9,9,16,10,6,3],
    "Bodley 579 ff.49v-50r (A-O as edited)":       [3,3,28,24,25,3,7,6,15,16,21,23,15,9] + [None]*9,
}
ALL = dict(MSS); ALL.update(RED); ALL.update(RAW)
def ex(v, m): return sum(a == b for a, b in zip(v, m))
def exsl(v, m): return sum(b is not None and (a == b or one_slip(a, b)) for a, b in zip(v, m))
print("%-46s exact  +slip" % "candidate")
for name, m in sorted(ALL.items(), key=lambda kv: (-ex(SOYGA, kv[1]), -exsl(SOYGA, kv[1]))):
    print("%-46s %2d/23  %2d/23" % (name, ex(SOYGA, m), exsl(SOYGA, m)))
tib = RAW["Cotton Tiberius C. vi f.6v (raw; D xxviiii)"]
print("\nSoyga vs Cotton Tiberius C. vi, differences:")
for i, c in enumerate(ALPHA):
    if SOYGA[i] != tib[i]:
        att = sorted(n for n, m in {**RED, **RAW, **MSS}.items() if m[i] == SOYGA[i])
        print("  %s  Soyga %s (%d)  Tiberius %s (%d)  one-character slip: %s  Soyga's value also in: %s"
              % (c, roman(SOYGA[i]), SOYGA[i], roman(tib[i]), tib[i], one_slip(SOYGA[i], tib[i]), att[:4] or "nowhere"))
print("  plus: raw Cotton Vitellius E. xviii (text 2/6aII) reads C xxvii = Soyga's 27 (editor emends to xxviii).")
print("  shared peculiarity: D xxviiii (29) -- editor treats it as an error for xxiii; Soyga has 29.")
un = [(ALPHA[i], SOYGA[i]) for i in range(23) if all(m[i] != SOYGA[i] for m in ALL.values())
      and not (ALPHA[i] == "c")]
print("Soyga values attested in no candidate (c=27 is raw Vitellius E. xviii):", un)
top, tops = ex(SOYGA, tib), exsl(SOYGA, tib)
rng = random.Random(0); v = SOYGA[:]; N = 200000; b1 = b2 = g1 = g2 = 0
for _ in range(N):
    rng.shuffle(v)
    a = max(ex(v, m) for m in ALL.values()); b = max(exsl(v, m) for m in ALL.values())
    b1 = max(b1, a); b2 = max(b2, b); g1 += a >= top; g2 += b >= tops
print("\ncontrol: Soyga values shuffled, best of all %d candidates, %d draws: exact max %d (P(>=%d) < %.0e); "
      "exact-or-slip max %d (P(>=%d) < %.0e)" % (len(ALL), N, b1, top, (g1 + 1) / N, b2, tops, (g2 + 1) / N))
