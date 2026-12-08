# Update, 2026-12-07 (v1.3): what is already in print about BnF lat. 7486, and a graded comparison

Jesse Tamburino. Working note, not peer reviewed. Novelty not established for anything here.

- **Already in print (correction of emphasis in v1.2).** The contents of BnF lat. 7486 are described by David Juste: *Les Alchandreana primitifs* (2007), p. 360, and his catalogue of the BnF astrological manuscripts (2015), pp. 179-180. He identifies f. 70v as a summary of *Liber Alchandrei* 21 (the 28 parts and the name rule) and ff. 70v-74v as a summary of *Liber Alchandrei* 22 (the 28 judgments). He describes ff. 66v-67v as a sphere of life and death and compares it with BnF lat. 7351, ff. 12r-12v. So the presence of a Sphere beside Alchandreana material in that manuscript is his observation, not mine. What I add is the comparison with the Book of Soyga: Soyga's letter values against the two wheels, Soyga's judgments against those of lat. 7486, and the inference about Soyga's rule. I found no mention of Soyga in his 2007 volume (searched, not read in full) or in his 2015 catalogue.
- **Soyga's nativity series, named.** If Juste's identification is right, Soyga's 28 judgments belong to the family of *Liber Alchandrei* chapter 22, and its name-and-mother's-name rule to chapter 21. I have not collated Soyga against his edition of those chapters.
- **Graded comparison (rule registered before grading).** Two blind AI readers graded 98 pairs. Soyga's entry against the lat. 7486 judgment at the same position: 10 same, 10 related, 8 different, taking the lower of the two grades. Mismatched controls: 0 of 14 graded same or related. This replaces "a word-overlap count, not a collation" in v1.2. Limits: the readers are AI, and the lat. 7486 text is one AI transcription.
- **Still not established:** Soyga's source; whether any of this is new to specialists.

---

# Update, 2026-12-07 (v1.2): corrections to v1.1, a re-run of the Paris comparison, and manuscripts that hold Soyga's ingredients together

Jesse Tamburino. Working note, not peer reviewed. Novelty not established for anything here. Everything in section 2 was done after the v1.1 results were known and is labelled as such.

## 1. Corrections

- **Redaction 4 (18 of 23).** Chardonnens's redaction 4 is an edited composite. Its X = 16 is the editor's emendation; the manuscript behind it (Cotton Vitellius E. xviii) reads 6. The count is unchanged, but that cell is not manuscript evidence.
- **"Blind re-read by an independent model instance"** should read "by a second instance of the same AI model". It checks transcription, not judgment.
- **The shuffle control.** `P < 5e-06` is not a strict bound. What was run: 0 of 200,000 shuffles reached 19 matches (95% upper bound about 1.5e-5). A harder test, which shuffles only the letters whose values vary between Sphere tables, gives 8 of 12 for Soyga, reached once in 1,000,000 draws.
- **Latin *Arcandam*.** The work was first printed at Paris in 1542; the Latin I read is the 1553 printing.
- **Riccardiana 905.** Juste reports its name rule as counted "per alphabetum Hebraicum". I have not seen the manuscript and do not know which letter values it uses.
- **Dee.** Neither Sloane 8 nor Bodley 908 carries evidence of Dee's ownership (Roberts and Watson, additions of 2009, DM166: Sloane 8 "is Dee's book or a close copy of it"; both late sixteenth century, probably English).
- **Reeds.** The printed version (2006) has now been read as well as the 1998 preprint. Neither mentions the Sphere, *Arcandam* or the Alchandreana.
- **The code-word test** (name rule applied to 24 table code words, p = 0.25) has no power statement. Read it as "nothing seen", not "no effect".
- The agreement rates quoted as "expected by chance" for star counts and mansion names in the *Arcandam* collation (12%, 5%) were estimated once and have not been re-derived.

## 2. The Paris comparison re-run (post hoc)

In v1.1 the entries of Soyga's numbered series were paired with BnF lat. 10271 by position, and my registered verdict was "same tradition, not shown to be a closer text" (13 of 28 graded the same text; the bar was 14). That verdict stands as registered.

Afterwards I noticed that Soyga's entry 20 is near-verbatim Paris entry 21, not 20. So I registered and ran a second test, knowing this: each Soyga entry was compared with its positional Paris entry and with the two other Paris entries closest to it in vocabulary, plus 14 unrelated control pairs; two readers graded all 98 pairs without labels, and I took the lower grade wherever they differed.

| | same text | related | different |
|---|---|---|---|
| Paired by position | 13 | 10 | 5 |
| Best of the three candidates | 16 | 9 | 3 |
| Control pairs (14) | 0 | 0 | 14 |

- The readers agreed on 88 of 98 pairs (kappa 0.79) and never disagreed by more than one grade.
- Soyga entries 5, 12, 15 and 20 match the next Paris entry (6, 11, 16, 21). Each of those Paris entries also matches its own positional Soyga entry, so the series is not simply shifted: some Paris entries contain material that Soyga divides between two entries.
- The earlier bar would have been passed. Because the test was designed after seeing the data, and both readers are AI models of the same family, I do not change the verdict. It needs a collation by someone trained to do it.
- **Star counts.** A second, blind reading of the Paris star counts for entries 10 to 28 agrees with the first in 18 of 19. Agreement with Soyga is 10 of 11 in entries 1 to 11 and 2 of 17 in entries 12 to 28, and re-pairing the text does not repair it. I cannot explain the break.
- Juste's catalogue of the BnF astrological manuscripts (2015, pp. 193-194) dates lat. 10271 to 1476-1481, copied at Naples by Arnaud de Bruxelles. It does not mention Soyga.

## 3. New observations

**The names Soyga gives for the letter Y are Old French.** Soyga says "Y disponitur ita feus vel vi vel fis vel fui", and that its number follows the letters you write. Huon le Roi de Cambrai's thirteenth-century *Abecés par ekivoche* (ed. Långfors, vv. 377-380) says of Y: "maintes gens l'apelent fius ... de vi est ses renons"; the manuscripts also spell it "fix" and "fiex", and Långfors glosses both "fius" and "vi" as names of the letter. So Soyga is listing vernacular names of the letter, to be spelled out and summed. "Fui" I have not found. Inference only: whoever wrote Soyga's letter chart knew French letter names. This does not explain Y = 16.

**Three French manuscripts that hold Soyga's ingredients together.** I found them by searching Juste's catalogue of the BnF astrological manuscripts (2015) for books that contain both a Sphere of Life and Death and an Alchandreana text, and then read the pages on Gallica. All readings are AI readings from the images; the two letter wheels were each read twice, blind.

- **Paris, BnF lat. 7486** (fourteenth century, French; ark btv1b525265055). Within nine leaves it has all three:
  - ff. 66v-67v, "Canon supra rotam Pictagore": name, weekday number and moon's age, divided by 30. Its letter wheel equals Soyga's values in 13 or 14 of 23 letters, depending on the reader (no shuffle of Soyga's values in 1,000,000 exceeds 11). It has Soyga's T = 9, where the continental tables have 8.
  - f. 70v: "accipiat ... nomen suum et nomen matris sue ... et dividat per .28.", with two alphabets that are not Soyga's.
  - ff. 70v-74v: 28 judgments "Qui natus fuerit in ...", one for each lunar mansion. Test registered after six had been read and before the other 22 were transcribed: for 8 of those 22, the Soyga entry at the same position is the closest of all 28 Soyga entries (about 0.5 expected; none of 100,000 mis-pairings reaches 8). Against Paris lat. 10271 the figure is 7 of 22. So Soyga, lat. 10271 and lat. 7486 carry versions of one 28-entry series in the same order; lat. 7486 has the short form.
- **Paris, BnF lat. 7351** (fourteenth century, French; ark btv1b52000980p). f. 3r, at the head of a nativity text by signs: "Sume nomen eius et nomen matris sue per numerum huius alphabeti ... divide per .28." ff. 12r-12v, the next item: a Sphere of Pythagoras, divided by 30, whose wheel equals Soyga in 15 of 23 letters (no shuffle in 1,000,000 exceeds 10) and equals the lat. 7486 wheel in 21 of 23. Six of its eight differences from Soyga are one Roman-numeral character.
- **Paris, BnF lat. 7349** (fifteenth century, southern France; ark btv1b100358724). f. 70r: a Sphere-type table of the continental kind (9 of 23 with Soyga). ff. 87r-87v: the sign of birth from the name and the mother's name, divided by 28. Its nativity text (ff. 24v-31v) is by the twelve signs and is not Soyga's.

What this shows: the Sphere of Pythagoras of Soyga's branch, the mother's-name rule and the mansion nativities travelled together in French manuscripts of the fourteenth century. In those books the mother's name goes with division by 28 and its own alphabet, and division by 30 goes with the Sphere's alphabet and no mother's name. Soyga adds the mother's name, uses the Sphere's values and divides by 30. Inference: Soyga's rule merges the two neighbouring procedures, and its source was a compilation of this kind.

What this does not show: that any of these three is Soyga's source. The closest letter table is still Cotton Tiberius C. vi (19 of 23); neither wheel has Soyga's C = 27, D = 29 or its 16 for U, X and Y; Soyga's nativity text is far longer than lat. 7486's and gives star counts, which lat. 7486 does not. The sentence in v1.1, "I have not found a manuscript that has both", is withdrawn. Juste (2000, 2007) discusses lat. 7486 among the Alchandreana manuscripts; I have not read what he says about its Sphere, and none of this may be new to specialists.

## 4. Still not established

Novelty of either link; Soyga's exemplar; the route; any connection with Dee beyond the book itself; whether Dee owned an *Arcandam* (his printed-book catalogue, Roberts and Watson 1990, is unread). All collation grades and manuscript readings here are AI readings, not checked by a specialist; the comparison with lat. 7486's nativities is a word-overlap count, not a collation. If any of this is already in print, please tell me so I can cite it.

---

# Update, 2026-12-05 (v1.1): corrections to v1.0, and a second source for Soyga

> **Note (2026-12-07):** this is the v1.1 text of 2026-12-05, kept as published. Several statements in it are corrected or superseded in the v1.2 update above.

Jesse Tamburino. Working note, not peer reviewed. Novelty not established for anything here.

## 1. Corrections to the v1.0 note

- **Withdrawn: the explanation of Y = 16.** The claim that every spelling offered for Y contains u/v is wrong ("fis" does not), and none of the four spellings sums to 16. Y = 16 is real: in the table rows available to me, the generating rule with Y = 16 predicts 151 of 154 cells whose left neighbour is y, and with Y = 6 predicts none. It is unexplained. Soyga's own letter chart (Sloane 8, Kupin p. 294) gives Y = 6, the Sphere's value.
- **"Soyga mixes redactions 4 and 5"** describes which values it shares. It is not evidence of two sources.
- **"No surviving copy has all 23 values"** is true only of the tables I compared.
- **"Provenance result" and "Anglo-Saxon" in the title** overstate. What holds: Soyga's 23 letter numbers belong to the Sphere of Life and Death family of letter tables, closest to the type found in Cotton Tiberius C. vi and the Leofric Missal (19 of 23 exact). The same table type is in print as late as Fludd 1617, so the earliest witnesses being Anglo-Saxon does not show the route.
- "Nearest manuscript: Tiberius C. vi" rests on one shared cell (D = 29).
- The slip rule is one Roman-numeral character inserted or deleted, not one pen stroke.
- Letter values were checked against Chardonnens's open-access 2006 Leiden thesis (Table A3.3), not the 2007 book. Tiberius C. vi f. 6v has since been read from BL images: D = xxviiii confirmed; six cells rest on the edition alone.
- A parser bug (ix read as 11) in a later calibration script is fixed; no number in v1.0 changes.

## 2. New: Soyga's nativity section and its name-and-mother's-name rule belong to the Alchandreana / Arcandam family

**Claim.** (a) The lunar-mansion nativity text in Soyga (the series at the end of Section 23 through Section 25, and the numbered series printed from Bodley 908) is a version of the mansion nativities of the late Alchandreana tradition, the text printed as *Arcandam* (Latin, Paris 1542 and later; French; English tr. Warde 1562). (b) The procedure stated at the end of Soyga's Section 18 verse, "nomen matris iungas cum nomine ... dividere per triginta", is that tradition's rule: sum the letters of the person's name and the mother's name and divide by 29 or 30. The Sphere of Life and Death adds the weekday and the moon's day, not the mother's name.

**Evidence.**
- Entry-by-entry collation of Soyga's numbered series against *Arcandam* (English 1564, aligned by sign-part): 18 of 28 pairs graded the same text (same statements in the same order), 9 related, 1 different. Star counts agree in 22 of 27 (about 12% expected by chance on non-aligned pairs), mansion names are recognisably the same word in 15 of 24 (about 5%).
- Soyga's main-text series is the same content in longer Latin: 11 of 12 sampled entries match the numbered series; 9 of 12 match *Arcandam*.
- Example, end of Taurus, two stars. Soyga: "non erit albus neque niger sed formam equalem habebit ... color ... meline ... signa ... in facie ... et in femore dextra". *Arcandam* (Latin 1553): "erit aequalis formae et staturae ... coloris mellei". Belly of Scorpio, three stars. Soyga: "albus erit et trahit ad ruborem". *Arcandam*: "erit albus albedine non pura, sed mixta".
- **Manuscript relative, Paris, BnF lat. 10271, ff. 9r-52v** (15th c., on Gallica, ark btv1b52514097w; "Liber alchandrini philosophi de nativitatibus hominum secundum compositionem duodecim signorum celi", a version its own heading says was "reformed" by a Christian philosopher). It has 28 entries in zodiac order, as Soyga's numbered series does, each "[name] est [part of sign] ... et sunt stelle N sic", with separate judgments for men and women. Test registered before running, entries paired by position, Latin against Latin, headers removed: shared word-stems per pair 27.2 against 19.2 for randomly mis-paired entries (none of 10,000 mis-pairings reached it, so p is at the floor of the test, 0.0001); star counts equal in 12 of 28 (4.9 expected, p = 0.0004); a reader given 28 true and 28 scrambled pairs unlabelled, with names removed, graded the true pairs 13 same text / 7 related / 8 different and the scrambled pairs 0 / 0 / 28. My registered bar for calling it a closer relative of Soyga's text was 14 "same"; it scored 13, so by my own rule the result is **same tradition, not shown to be a closer text**. Example (belly of Scorpio), Paris: "albus erit. trahens ad rubedinem pulchri coloris. dolorem cordis patietur. fortis erit in ira"; Soyga: "albus erit et trahit ad ruborem corpus et colorem habebit formosum ... dolorem patietur, sed iram habebit fortem". This manuscript has no name rule, no letter table and no divisor.
- Rule: *Arcandam* takes the child's name with the mother's name and divides by 29, or by 30 "because there be 30 particular signs". The tenth-century Alchandreana (ed. Juste 2007) divide by 28 and have 28 mansions; Juste reports the divide-by-30 form in a fifteenth-century derivative (Florence, Riccardiana 905). Soyga's main series runs to a twenty-ninth entry.

**What this does not show.**
- Soyga did not copy the printed *Arcandam*: the Latin differs throughout, and the printed book counts only the seven Roman-numeral letters, not Soyga's 23 letter numbers. The common source is an unidentified manuscript version.
- Neither *Arcandam* nor the Alchandreana alphabets printed by Juste carry Soyga's letter numbers (best 2 of 23). The Sphere family remains the only match for those. So Soyga appears to combine a Sphere-type letter table with an Alchandreana-type rule and nativity text. I have not found a manuscript that has both.
- Ages of sickness and death agree only weakly (11 of 27 entries share a number; about 6 expected by chance).

**Limits.** The collation was read once, by an AI model, from OCR and page images; grades are judgments, not counts of identical words. Against *Arcandam*, Soyga's Latin was compared with English and French for most entries and with Latin for two. BnF lat. 10271 was read from the Gallica images in one AI transcription that has not been double-read; its scribe writes 2 and 3 alike, so some ages are uncertain. Soyga was read from Kupin's edition; neither Soyga manuscript has been seen. Kupin's edition does not mention *Arcandam*; a search of Juste 2007 finds no mention of Soyga, Dee or Bodley 908; Thorndike-Kibre has no record of the Section 18 verse. These are searches, not a literature review. If the link is already in print, please tell me so I can cite it.

**Manuscripts.** Examined: Paris, BnF lat. 10271 (above). Not yet examined (from Thorndike-Kibre and Juste): Oxford, All Souls College 81, ff. 145v-163v (1474); London, BL Harley 5402, ff. 1r-15r; Florence, Riccardiana 905, ff. 1r-37r (Juste reports the divide-by-30 rule in it). None of the three is digitised. A copy that carries both this nativity text and a Sphere-type letter table would be the thing to look for.

The collation scripts contain long extracts of Kupin's edition and are not included here; ask and I will share them.

## 3. Tests that found nothing

- The Section 18 verse was not found in any other text (HathiTrust full text, Thorndike-Kibre, Google Books, manuscripta.at, Schoenberg). Not found is not the same as original.
- Applying the name-sum rule (mod 30) to the 24 independent table code words: no departure from chance (p = 0.25).
- The three worked examples in the verse do not equal their stated sums under the verse's own values (207 vs 208; 160 vs 145; "amata ridaam" 126 vs 71). Two are one copying slip away. "Amata" alone equals 71 under Soyga's letter-name values, a single post hoc observation.
- No later or printed Sphere table examined is closer than 19 of 23.

---

# The letter numbers of the Book of Soyga and the Anglo-Saxon "Sphere of Life and Death"

> **Note (2026-12-05):** this is the v1.0 text of 2026-12-01, kept as published. Several statements in it are corrected or withdrawn in the v1.1 update above (section 1).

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
