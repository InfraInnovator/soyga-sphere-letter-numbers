"""Sub-problem 2: Liber Radiorum number sequences vs. the code words.

Hypothesis H (frozen before scoring): the i-th number of paragraph p is a 1-based index
into the concatenation of the three divine names of 'book' p (the 23 triples listed at the
end of the section, in list order); the indexed letters spell the code word.

Data transcribed from Kupin's edition (materials/Book_of_Soyga_8x10.pdf, Section 28,
pp. 533-537).  'S' = Sloane 8 main text, 'B' = Bodley 908 variants given in {} by Kupin,
'T' = the reading in Kupin's English translation where it differs from his Latin.
All readings are scored; the best reading per paragraph counts -- and the null gets the
same freedom.
"""
import itertools, random

CODE = "NISRAM ROELER IOMIOT ISIAPO ORRASE OSACUE XUAUIR RAOSAC RSADUA ATROGA SDUOLO ARICAA " \
       "OSRESO NIEBOA OIAIAE ITIABA ADAMIS REUELA UISEUA MERONF ILIOSU OYNIND IASULA".split()

# each name: list of attested spellings (Sloane first, Bodley second)
TRIPLES = [
    (["Agla"], ["Primogenitus"], ["On"]),
    (["Redemptor"], ["Elii", "Ely"], ["Eloii", "Eloy"]),
    (["Iustorum"], ["Genitor"], ["Bon"]),
    (["Messias"], ["Panton"], ["Hos"]),
    (["Veritas"], ["Theon"], ["Spiritus"]),
    (["Sothey"], ["Sanctus"], ["Unus"]),
    (["Radix"], ["Virtus"], ["Leo"]),
    (["Agiios", "Agyos"], ["Paraclitus"], ["Alpha"]),
    (["Damadais"], ["Trinus"], ["Sacerdos"]),
    (["Iasim"], ["Graton"], ["Sother"]),
    (["Vitulus"], ["Sadaii", "Saday"], ["Occinomos"]),
    (["Griszon"], ["Misericors"], ["Agathay"]),
    (["Mediator"], ["Serpens"], ["Soll"]),
    (["Grisma"], ["Icthecon", "Iothecon"], ["Ionecob"]),
    (["Omnipotens"], ["Grison"], ["Vau"]),
    (["Sapientia"], ["Divinitas"], ["Borac"]),
    (["Lapis"], ["Ysus"], ["Damad"]),
    (["Solus"], ["Griisdecon"], ["Agatabaii", "Agatabay"]),
    (["Borocado"], ["Degris"], ["Gruszeide", "Gruszede"]),
    (["Teron"], ["Mirdecon"], ["Aldelf"]),
    (["Nysoar"], ["Buryl"], ["Bunedigi"]),
    (["Burnyl"], ["Soarlii", "Soarly"], ["Burburdich"]),
    (["Lael"], ["Tornas"], ["Lavaiuali"]),
]

SEQS = [  # paragraph -> {reading: indices}
    {"S": [12, 7, 16, 6, 1, 8], "B": [13, 7, 16, 7, 1, 8]},
    {"S": [9, 15, 2, 11, 4, 1], "B": [8, 14, 2, 10, 4, 1], "Bside": [9, 12, 2, 11, 4, 1]},
    {"S": [1, 14, 8, 12, 17, 4]},
    {"S": [4, 16, 3, 2, 6, 8, 12], "T": [4, 16, 4, 3, 2, 6, 7, 12], "B": [4, 15, 4, 5, 7, 11]},
    {"S": [11, 16, 16, 6, 7, 2], "B": [11, 12, 17, 16, 7, 2]},
    {"S": [2, 17, 10, 8, 16, 5], "B": [2, 17, 8, 10, 12, 5]},
    {"S": [5, 6, 10, 4, 7], "T": [5, 6, 10, 4, 8], "B": [5, 6, 2, 10, 4, 8]},
    {"S": [8, 7, 4, 5, 20, 10]},
    {"S": [10, 8, 4, 20, 13, 2], "B": [7, 8, 4, 20, 13, 2]},
    {"S": [2, 9, 7, 10, 6, 8], "B": [2, 9, 12, 10, 6, 8]},
    {"S": [8, 10, 4, 13, 5, 20]},
    {"S": [20, 12, 3, 14, 18, 22], "B": [21, 11, 3, 4, 17, 19], "T": [21, 11, 3, 14, 17, 19]},
    {"S": [7, 9, 11, 13, 15, 17], "B": [7, 8, 11, 13, 15, 17]},
    {"S": [17, 15, 11, 21, 20, 6], "B": [16, 14, 10, 20, 19, 6]},
    {"S": [6, 4, 18, 13, 18, 8]},
    {"S": [8, 7, 11, 17, 19, 2]},
    {"S": [2, 14, 11, 12, 4, 7]},
    {"S": [7, 11, 4, 11, 3, 17]},
    {"S": [17, 13, 14, 10, 17, 16], "T": [10, 13, 14, 10, 17, 16], "B": [10, 1, 7, 13, 10, 17]},
    {"S": [6, 2, 8, 12, 5, 19], "B": [6, 2, 8, 12, 10, 10, 19], "T": [6, 2, 8, 10, 10, 19]},
    {"S": [19, 11, 19, 4, 3, 8], "B": [10, 11, 17, 4, 3, 8]},
    {"S": [8, 5, 4, 20, 4, 19]},
    {"S": [19, 2, 10, 13, 18, 9], "B": [15, 2, 10, 13, 8]},
]
assert len(CODE) == len(TRIPLES) == len(SEQS) == 23


def norm(s):
    return s.upper().replace("V", "U").replace("J", "I")


def strings(triple):
    return sorted({norm(a + b + c) for a in triple[0] for b in triple[1] for c in triple[2]})


def lcs(a, b):
    m = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            m[i + 1][j + 1] = m[i][j] + 1 if x == y else max(m[i][j + 1], m[i + 1][j])
    return m[-1][-1]


def decode(seq, s):
    return "".join(s[n - 1] if 1 <= n <= len(s) else "?" for n in seq)


def best(p, q):
    """best score (ordered letter matches, 0..6) of paragraph p's numbers against triple q."""
    out = (-1, None, None, None)
    for s in strings(TRIPLES[q]):
        for tag, seq in SEQS[p].items():
            d = decode(seq, s)
            sc = lcs(d, CODE[p])
            if sc > out[0]:
                out = (sc, tag, s, d)
    return out


if __name__ == "__main__":
    M = [[best(p, q)[0] for q in range(23)] for p in range(23)]
    tot = 0
    print("par code    score reading decoded   names")
    for p in range(23):
        sc, tag, s, d = best(p, p)
        tot += sc
        rank = sum(M[p][q] > sc for q in range(23)) + 1
        print(f"{p+1:>3} {CODE[p]}  {sc}/6  {tag:<6}{d:<9} {s:<26} rank among 23 triples: {rank}")
    print(f"\nmatched total: {tot}/138   exact (6/6): {sum(M[p][p] == 6 for p in range(23))}/23")
    off = [M[p][q] for p in range(23) for q in range(23) if p != q]
    print(f"mismatched pairs (null): mean {sum(off)/len(off):.2f}/6, max {max(off)}, "
          f"exact 6/6: {sum(x == 6 for x in off)}/{len(off)}, >=5: {sum(x >= 5 for x in off)}")
    rng = random.Random(0)
    N = 200000; ge = 0; mx = 0; idx = list(range(23))
    for _ in range(N):
        rng.shuffle(idx)
        t = sum(M[p][idx[p]] for p in range(23))
        ge += t >= tot; mx = max(mx, t)
    print(f"permutation null (triples shuffled across paragraphs, {N} draws): "
          f"max total {mx}/138; P(total >= {tot}) <= {(ge+1)/(N+1):.1e}")

    # strict variant: Sloane reading only, Sloane spelling only, positional (no LCS slack)
    def strict(p, q):
        s = norm("".join(x[0] for x in TRIPLES[q])); seq = SEQS[p]["S"]
        return sum(1 for i, n in enumerate(seq[:6]) if 1 <= n <= len(s) and s[n - 1] == CODE[p][i])
    S = [[strict(p, q) for q in range(23)] for p in range(23)]
    d = sum(S[p][p] for p in range(23)); o = [S[p][q] for p in range(23) for q in range(23) if p != q]
    print(f"strict (Sloane numbers, Sloane spellings, positional): matched {d}/138; "
          f"mismatched mean {sum(o)/len(o):.2f}/6 (x23 = {23*sum(o)/len(o):.1f}/138)")

    # what the numbers 'ought' to be: all index sequences consistent with H
    print("\nreconstructed index choices per letter under H (first spelling that contains all letters):")
    for p in range(23):
        for s in strings(TRIPLES[p]):
            opts = [[i + 1 for i, ch in enumerate(s) if ch == c] for c in CODE[p]]
            if all(opts):
                break
        print(f"{p+1:>3} {CODE[p]} {s:<26}", " ".join("/".join(map(str, o)) if o else "--" for o in opts),
              "| MS S:", SEQS[p]["S"])

    # ---- post-hoc emendations for the 4 non-exact paragraphs (NOT part of frozen H) ----
    print("\nPOST-HOC: single-letter-deletion spellings / one numeral emendation")
    EMEND = {3: ("MESIASPANTONHOS", "B", None, "Mesias for Messias (Bodley numbers)"),
             11: ("GRISZONMISERICORSAGATAY", "S", None, "Agatay for Agathay"),
             17: ("SOLUSGRISDECONAGATABAY", "S", None, "Grisdecon for Griisdecon"),
             18: ("BOROCADODEGRISGRUSZEDE", "S", [17, 13, 14, 10, 17, 6], "last numeral xvi -> vi")}
    for p, (s, tag, seq, why) in EMEND.items():
        seq = seq or SEQS[p][tag]
        print(f"{p+1:>3} {CODE[p]} <- {decode(seq, s)}  {seq} into {s}   [{why}]")
    # null with the same freedom: any one-letter deletion of any spelling, any reading, positional exact
    def dels(s):
        return {s} | {s[:i] + s[i + 1:] for i in range(len(s))}
    def exact_with_del(p, q):
        return any(decode(seq, t) == CODE[p] for s in strings(TRIPLES[q]) for t in dels(s) for seq in SEQS[p].values())
    on = sum(exact_with_del(p, p) for p in range(23))
    offx = sum(exact_with_del(p, q) for p in range(23) for q in range(23) if p != q)
    print(f"exact decode allowing <=1 letter deletion in the names: matched {on}/23, mismatched {offx}/506")
