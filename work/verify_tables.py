"""Check soyga.py against every table fragment Reeds prints in the paper."""
from soyga import table, CODEWORDS

ok = True
def check(name, cond):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name)

# sec 4.2/4.3 worked example (NISRAM)
t1 = table("NISRAM")
check("T1 row1 = ndizbdizb...", t1[0] == "n" + ("dizb" * 9)[:35])
check("T1 row2 starts isrl", t1[1].startswith("isrl"))
# sec 2: motifs in T1 rows 1-5 (Reeds's text prints 'qsrnylfdfzly'; his own sec 5.1 example and
# Kupin's Sloane 8 transcription both have 'qsrnplfdfzly' -> typo in the preprint)
for i, m in enumerate(["dizb", "lytr", "xiba", "qsrnplfdfzly", "ohqtauiducis"]):
    check(f"T1 row{i+1} tail repeats motif {m}", m in t1[i][-24:] )

# sec 2: T5 'Leo' first 17 rows as printed by Reeds
leo = """oyoyoyoyoyoyoyoyoyoyoyoyoyoyoyoyoyoy
rkfaqtyoyoyoyoyoyoyoyoyoyoyoyoyoyoyo
rxxqnkoyoyoyoyoyoyoyoyoyoyoyoyoyoyoy
azzsxbqtyoyoyoyoyoyoyoyoyoyoyoyoyoyo
sheimasddtguoyoyoyoyoyoyoyoyoyoyoyoy
eyuaoiismspkfaqtyoyoyoyoyoyoyoyoyoyo
enlxflfudzrxxqnkoyoyoyoyoyoyoyoyoyoy
sxcahqczfbtfzsxbqtyoyoyoyoyoyoyoyoyo
azepxhheurgmyknqnkoyoyoyoyoyoyoyoyoy
rlbriyzycuyddpotxbqtyoyoyoyoyoyoyoyo
ryrezabirhdiszeknqnkoyoyoyoyoyoyoyoy
ogzgfceztqalpntsxhssyoyoyoyoyoyoyoyo
opnxxsnodxqhuekknykkoyoyoyoyoyoyoyoy
rcqsfueesfsqrqgqrossyoyoyoyoyoyoyoyo
roauxmdkkxkhyhmpzqphdtgtguoyoyoyoyoy
aqxmudiamubkoqifbszktdmspkfaqtyoyoyo
sazoesrmlrnaqnzhgabmsmlpeahfsddtguoy""".split()
t5 = table("ORRASE")
# Reeds prints the *manuscript* reading, which contains (a) the original-computation error
# his Table III lists for T5 at row 15 / col 24 (letter 't'), which propagates right+down,
# and (b) isolated copying slips. Regenerate with that one error planted and compare.
from soyga import add, F
rows = []; col = ("orrase" + "esarro") * 3
for r in range(17):
    row = [col[r]]
    for c in range(1, 36):
        W = row[c-1]; N = rows[r-1][c] if r else W
        row.append("t" if (r, c) == (14, 23) else add(N, F[W]))
    rows.append("".join(row))
diff = [(r+1, c+1, leo[r][c], rows[r][c]) for r in range(17) for c in range(36) if leo[r][c] != rows[r][c]]
print("T5 Leo (with Table III error planted) vs Reeds's printed rows 1-17: %d/612 cells differ:" % len(diff), diff)
check("T5 rows 1-17: <=3 isolated (non-propagating) copy slips, error cone reproduced", len(diff) <= 3)
clean = [(r+1, c+1) for r in range(17) for c in range(36) if leo[r][c] != t5[r][c]]
check("without planting, first cone cell is exactly Table III's (15,24)", (15, 24) in clean and
      not [x for x in clean if x[0] >= 15 and x[1] >= 24 and x < (15, 24)])

# sec 5.1: SARTON ideal example, 10 rows
sarton = """scfhndizbdizbdizbdizbdizbdizbdizbdiz
aeuzprupprupprupprupprupprupprupprup
rqrlmqrcsbygxilmobygxilmobygxilmobyg
tattuhyscenxnzncrnnxnzncrnnxnzncrnnx
oiklrtgaetxndedhyedcqueredsfpndhyedc
nzmkikyqbxnditmgetmbsetbgkkxgtmgetmb
noublgeghcqalqixuliqpsdgnamuylixuliq
oymanxuyzeggrdofycmpeispcdrhdqfzycmp
tgsidczabgnxisyxolifgphusmqesahenrzr
rscmcfbcexemhzazqhoopeymrzsnipxueheh""".split()
ts = table("SARTON")
d = [(r+1, c+1) for r in range(10) for c in range(36) if sarton[r][c] != ts[r][c]]
check("SARTON ideal 10 rows x 36 identical (360 cells)", not d)
if d: print(d)

# sec 5.1: SARTON with a planted error E at (2,5) -> check our propagation matches Reeds's
sart_err = """scfhndizbdizbdizbdizbdizbdizbdizbdiz
aeuzEsrlytrlytrlytrlytrlytrlytrlytrl
rqrlbuibaxibaxibaxibaxibaxibaxibaxib
tattkmhggdokqsrnplfdfzlyqsrnplfdfzly
oiklgsqdmcrxhztxgrrpthqtauiducisohqt
nzmkykhicftfkpimftbrgoaxqruterukfkha
noubamgpqcyxbrudlqyixfcasbylbteahpxq
oymacpugysgdgzyttaalsolxkrkcekuqefzs
tgsirczinixtpnnklxqhzqhcnhpqbmtagmyk
rscmqzblkazxgtxbnmpxpfksxzrdgsdficbm""".lower().split()
from soyga import add, F
rows = []
col = ("sarton" + "notras") * 3
for r in range(10):
    row = [col[r]]
    for c in range(1, 36):
        W = row[c-1]; N = rows[r-1][c] if r else W
        row.append("e" if (r, c) == (1, 4) else add(N, F[W]))
    rows.append("".join(row))
d = [(r+1, c+1) for r in range(10) for c in range(36) if sart_err[r][c] != rows[r][c]]
check("SARTON with planted error at (2,5): 360 cells identical", not d)
if d: print(d)

# code word structure: T13..T24 are reverses of T1..T12
check("T13-24 codewords = reversed T1-12", all(CODEWORDS[12+i] == CODEWORDS[i][::-1] for i in range(12)))
# Kupin's independent transcription of Sloane 8, T1 rows 1-6 (edition p.532)
kup = """ndizbdizbdizbdizbdizbdizbdizbdizbdiz
isrlytrlytrlytrlytrlrtrlytrlytrlytrl
scucbxibaxibaxibaxibaxibaxibaxibaxib
roernmhggdolgsrnplfdfzlygsrnplfdfzly
agbtxdnxytybscuefnutohgtauiducisohgt
mppimcgsgbadzelbhsekfkhaczlaysrfge?b""".split()
d = [(r+1, c+1, kup[r][c], t1[r][c]) for r in range(6) for c in range(36) if kup[r][c] != t1[r][c]]
gq = [x for x in d if (x[2], x[3]) == ("g", "q")]
print("T1 vs Kupin Sloane-8 rows 1-6: %d/216 differ, of which %d are g-for-q readings:" % (len(d), len(gq)), [x for x in d if x not in gq])
check("T1 rows 1-6 match Kupin's Sloane 8 transcription up to g/q + <=3 slips", len(d) - len(gq) <= 3)
print("ALL PASS" if ok else "SOME FAILED")
