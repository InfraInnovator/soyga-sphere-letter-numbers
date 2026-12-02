# The letter numbers of the Book of Soyga and the Anglo-Saxon "Sphere of Life and Death"

Jesse Tamburino, 2026-12-01. Working note, not peer reviewed. Status: **claim and evidence below; novelty not established.**

## Claim

The 23 letter numbers V in the Section 18 verse of the *Book of Soyga* (*Aldaraia sive Soyga vocor*, ed. Kupin) match the letter-value column of the medieval "Sphere of Life and Death" (Sphere of Apuleius / Pythagoras) onomantic table, in the form that circulated in late Anglo-Saxon England. They match it far better than other sphere traditions and far better than chance.

This is a provenance result. It does not decode anything, and it does not say what the Soyga tables are for.

## Context (prior work, credited)

- Reeds (1998) showed each of the 36 tables is generated from a code word by a recurrence X = N + f(W) mod 23, and tabulated f.
- Louv (June 2026, doi:10.5281/zenodo.20635591) showed f(W) = V(W) - 1, where V is the Section 18 letter-number verse, and left the origin of V open.
- Teker (Oct 2026) and Burford (Oct 2026) work on the Section 28 code-word derivation.
- The sphere tables: Sigerist (1942), Voigts (1986), Chardonnens (2007), Edge (2024).

I found no source that links Soyga's V to the sphere tradition. Reeds (2006), the Kupin edition, Louv's page and Burford's repository do not mention it. That is a web and text search, not a literature review.

## Result

I scored 18 candidate letter tables against Soyga's V: nine manuscripts from Sigerist 1942 Fig. 4, seven redactions from Chardonnens 2007 table 30, and two raw manuscript readings from his edition.

| candidate | exact (of 23) | exact or one-stroke numeral slip |
|---|---|---|
| London, BL Cotton Tiberius C. vi (raw reading) | 19 | 22 |
| Chardonnens redaction 4 (Tiberius C. i, Vitellius E. xviii, St John's 17) | 18 | 23 |
| Chardonnens redaction 5 / Sigerist "Bodley 718" (Leofric Missal) | 18 | 22 |
| Vercelli (best continental copy) | 15 | 20 |
| remaining candidates | 2-14 | 3-21 |

**Control.** Soyga's own 23 values shuffled across letters, best of all 18 candidates taken per draw, 200,000 draws: exact matches never exceeded 11, exact-or-slip never exceeded 15.

**Shared peculiarities.**
- Tiberius C. vi reads D = xxviiii (29), which its editor emends as a scribal error. Soyga has D = 29. No other candidate does.
- The English group has O = 9, R = 12, T = 9 (continental copies 8, 13, 8). Only redaction 5 has K = 16 and V = 16. Soyga has all five.
- 22 of Soyga's 23 values occur in English sphere manuscripts. Soyga mixes redactions 4 and 5.
- The one exception, **Y = 16**, is in none of the 21 tables I checked (always 2, 3 or 6). Soyga's own Section 27 preface gives Y no number of its own ("Y is set down as feus or vi or fis or fui, and its number will be according to the letters you put"). Every spelling offered contains u/v, whose number is 16. My inference is that the author read the exemplar's numeral "vi" as a spelling. This is inference.

**Direct manuscript readings** (the rest are from editions):
- London, Wellcome MS 21, f. 7v (12th c.): read from the library's IIIF images. It is the redaction-5 table, with D = 24.
- Oxford, Bodleian MS Bodl. 579 (Leofric Missal), fols 49v/50r: all 23 values read from full-resolution images and equal to Warren's 1883 facsimile and Sigerist's column. C is `xxvii` with one further minim raised above the line against the drawing. A line-only copyist reads 27, which is Soyga's value. That Leofric's C reads as 27 is verified. That the raised stroke is a scribal correction is my inference.

**Side observation.** The Section 27 preface lists 23 letters "recto ordine". This is the top-row successor table a -> a + f(a) for the 23 letters, and it matches 22 of 23 (sole miss g). The chance of at least 22 of 23 is about 2e-29. I did not find this noted in Louv's or Burford's write-ups.

## What is verified and what is not

- Verified: the counts and controls above (rerun with `work/reproduce.sh`), the Leofric and Wellcome readings, and a blind re-read of Sigerist Fig. 4 by an independent model instance (207 of 207 cells agree, which checks my transcription but not Sigerist's own).
- Inferred: that Soyga borrowed from the sphere tradition rather than the reverse (the sphere manuscripts are 9th-12th c., Soyga's are 16th c.); the one-stroke explanations for C, E, Y.
- Not established: Soyga's actual exemplar. No surviving copy has all 23 values.
- Not yet checked against the source: Chardonnens table 30 (p. 561) in print; Tiberius C. vi fol. 6v directly. Values for Tiberius C. vi come from Chardonnens's edition.
- Data typed from Kupin's edition (Sections 18, 27, 28) is in `work/radiorum.py` and `work/fvalues.py`. I did not consult the Soyga manuscripts.

## Reproduce

    cd work && sh reproduce.sh

Pure Python 3, no dependencies; the scripts take a few minutes in total, and `sphere_english.py` scores every candidate and runs the control. `reproduce_output.txt` is the output of the run in this repository.

## Feedback welcome

If this link has already been made in print, please tell me so I can cite it and correct the claim. Contact: via the GitHub profile.

## Licence

Code and text: CC BY 4.0. Source tables are transcribed from the cited editions (Sigerist 1942, Chardonnens 2007, Warren 1883, Kupin ed.) for verification; manuscript images are not included.
