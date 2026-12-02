"""Book of Soyga table generator, per Reeds (1998 preprint, sec. 3-4).

Alphabet (23 letters): a..i k..u x y z, valued a=1 .. z=23.
Left column : codeword + reversed codeword, repeated to 36 rows.
Top row     : X = W + f(W)            (mod 23)
Interior    : X = N + f(W)            (mod 23)   N = cell above, W = cell to left
"""
ALPHA = "abcdefghiklmnopqrstuxyz"
assert len(ALPHA) == 23
# Reeds Table II, "Auxiliary function values" (verified against the paper text)
F = dict(zip(ALPHA, [2, 2, 3, 5, 14, 2, 6, 5, 14, 15, 20, 22, 14, 8, 13, 20, 11, 8, 8, 15, 15, 15, 2]))
V = {c: i + 1 for i, c in enumerate(ALPHA)}

# Reeds Table I
CODEWORDS = """NISRAM ROELER IOMIOT ISIAPO ORRASE OSACUE XUAUIR RAOSAC RSADUA ATROGA SDUOLO ARICAA
MARSIN RELEOR TOIMOI OPAISI ESARRO EUCASO RIUAUX CASOAR AUDASR AGORTA OLOUDS AACIRA
OSRESO NIEBOA OIAIAE ITIABA ADAMIS REUELA UISEUA MERONF ILIOSU OYNIND IASULA MOYSES""".split()
assert len(CODEWORDS) == 36


def add(letter, k):
    return ALPHA[(V[letter] - 1 + k) % 23]


def table(codeword, f=F, n=36):
    w = codeword.lower()
    col = (w + w[::-1]) * (n // (2 * len(w)) + 1)
    rows = []
    for r in range(n):
        row = [col[r]]
        for c in range(1, n):
            W = row[c - 1]
            N = rows[r - 1][c] if r else W
            row.append(add(N, f[W]))
        rows.append("".join(row))
    return rows


if __name__ == "__main__":
    import sys
    for cw in sys.argv[1:] or ["NISRAM"]:
        print(cw)
        print("\n".join(table(cw)))
