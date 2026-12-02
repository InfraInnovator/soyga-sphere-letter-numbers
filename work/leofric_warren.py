"""Leofric Missal (Oxford, Bodl. 579) fols 49b-50a, read from the engraved facsimiles in
Warren 1883, The Leofric Missal, pp. 44-45 (archive.org theleofricmissal00unknuoft, leaves n117-n118;
materials/sphere/warren1883_p44_fol49b.jpg, warren1883_p45_fol50a.jpg).

Third reading of this witness, independent of Sigerist 1942 Fig. 4 ("Bod. 718") and of
Chardonnens 2007 redaction 5.  Read by eye from the plates on 2026-12-01.
Confirmed 2026-12-01 against the manuscript images (Digital Bodleian IIIF, materials/sphere/bodl579_*): same 23 values.
C: the plate (and the manuscript) shows `xxvii` on the line with one more minim written ABOVE the line (xxvii -> xxviii).
"""
ALPHA = "abcdefghiklmnopqrstuxyz"
SOYGA    = [3, 3, 27, 29, 15, 3, 7, 6, 15, 16, 21, 23, 15, 9, 14, 21, 12, 9, 9, 16, 16, 16, 3]
SIGERIST = [3, 3, 28, 24, 25, 3, 7, 6, 15, 16, 21, 23, 15, 9, 14, 21, 12, 9, 9, 16, 10, 6, 3]  # sphere9.py "Bodley 718"
# Warren plate, numerals as drawn (A-O on fol. 49b / p. 44, P-Z on fol. 50a / p. 45)
WARREN_ROMAN = ["iii", "iii", "xxvii+i(suprascript)", "xxiiii", "xxv", "iii", "vii", "vi", "xv", "xvi", "xxi",
                "xxiii", "xv", "ix", "xiiii", "xxi", "xii", "ix", "ix", "xvi", "x", "vi", "iii"]
WARREN_LINE = [3, 3, 27, 24, 25, 3, 7, 6, 15, 16, 21, 23, 15, 9, 14, 21, 12, 9, 9, 16, 10, 6, 3]  # on the line
WARREN_CORR = WARREN_LINE[:]; WARREN_CORR[2] = 28                                             # with the added minim
def sc(a, b): return sum(x == y for x, y in zip(a, b))
if __name__ == "__main__":
    assert len(WARREN_ROMAN) == len(WARREN_LINE) == 23
    print("Warren plate (corrected reading) vs Sigerist 'Bod. 718' column: %d/23" % sc(WARREN_CORR, SIGERIST))
    print("Warren plate (on-the-line reading) vs Sigerist:                 %d/23" % sc(WARREN_LINE, SIGERIST))
    for name, w in (("corrected (C=28)", WARREN_CORR), ("on the line (C=27)", WARREN_LINE)):
        d = " ".join("%s:%d/%d" % (ALPHA[i], SOYGA[i], w[i]) for i in range(23) if SOYGA[i] != w[i])
        print("Soyga vs Leofric, %-19s %d/23   differs (Soyga/Leofric): %s" % (name, sc(SOYGA, w), d))
