# SCOUT — PaperCLPG3Q

*Collineations of Cameron–Liebler line classes of PG(3, q)* (Josh Bald, draft 18 December 2026)

Scout run: **2026-12-20, 21:43Z–22:02Z**, by Genspark, for the AFM prior-art gate (Stage 0). The claim sheet
was transcribed from `draft.txt` (841 lines, pdftotext of the 16-pp draft) and checked against the LaTeX
source `supplement_search/paper/collineations_pg3q.tex` (812 lines) between 21:44Z and 21:46Z, before any
query was read. This is a **pre-formalisation** scout: the draft ships no Lean file and this task had
written none when the sheet froze.

## §0 Dated log

| # | time (UTC) | source | query / action | result |
|---|---|---|---|---|
| 1 | 21:42–21:46 | package | read `draft.txt` (16 pp), `cl-certificate-kit/README.md` (21 files), listed `projective-collineations-v0.9` (266 files); hashed the three inputs (`9fc565aa…` cert kit, `a7be3752…` draft, `7cd13779…` search zip) | 44 claim rows (C1–C44) catalogued; the certificate kit has never been run by the author |
| 2 | 21:43 | arXiv API | `all:"Cameron-Liebler"`, submittedDate desc, 100 | 33 records, newest 2608.11993 (Pauli group); survey 2411.16288v2; no paper on collineations of CL line classes |
| 3 | 21:47 | arXiv full text | 2411.16288v2 HTML: keyword counts `collineation` 1 (a reference), `automorphism` 2, `stabilizer` 6 (all about known examples' prescribed stabilisers), `unipotent` 0, `homolog` 0, `involution` 0, `Meagher` 2 (references only) | the survey has no collineation-restriction theorem |
| 4 | 21:50 | arXiv abs | 1803.10442 (Gavrilyuk–Matkin, PG(3,5) classification), 1807.09118 (Cossidente–Pavese PGL(2,q)), 1707.01878 (Cossidente–Pavese (q²+1)/2) | constructions and classification only; no collineation restriction |
| 5 | 21:52 | OpenAlex | `title_and_abstract.search:Cameron-Liebler`, 68 works, all dates | full landscape: constructions, non-existence, surveys; no collineation paper for CL line classes |
| 6 | 21:55 | OpenAlex | `search=` for `Cameron-Liebler collineation` (78), `… automorphism` (125), `… stabilizer` (82), `… involution` (49), `… unipotent` (10), `… elation` (6), `… homology` (92), `… spread involution` (20), `… Meagher` (21) | hits are construction papers, the author's own 2026 records and unrelated noise; no prior restriction theorem |
| 7 | 21:58 | OpenAlex/DOI | abstracts of 24810796 [B7a], 25093408/24992507 [B7c], 25171313 [B9], 24850931 [B-sym], 25171193 (3,6) | [B7a] already proves the §7.1 PG(3,7) statements by computer; [B7c] refutes x=16 at q=7; [B9] is the q=9 reduction; [B-sym] is the two-intersection point-set analogue |
| 8 | 21:59 | local packages | `AFM/PaperACLcoll/PAPER.md` v12 ([B-aff]) and `AFM/PaperAG39B` ([B9]) read for the overlap table | [B-aff] Lemma 2.1/2.2, Prop 3.3, Thm 4.7(b), Table 1 are the affine shadows; §7.2 affine cases cited there |
| 9 | 22:00 | Mathlib at the pinned toolchain | `grep -rilE "cameron.?liebler"` in `~/.lake/packages/mathlib/Mathlib` (Lean 4.25.0 tree) | 0 files (`cameron`: 0, `liebler`: 0) |
| 10 | 22:00 | GitHub | repository search `cameron-liebler` (9 repos), `cameron-liebler lean` (7 repos) | only the author's own repositories and one GAP enumeration program (DanPalmarin/CLsetEnumeration) |
| 11 | 22:01 | web search | `"Cameron-Liebler line classes" collineation OR stabilizer OR automorphism PG(3,q) unipotent`; `Meagher "Cameron-Liebler line classes" bound parameter` | construction/survey papers only; no collineation restriction; no Meagher parameter bound found (bounds are Metsch's [Me10],[Me14]) |
| 12 | 22:01 | earlier scouts | `AFM/PaperACLcoll/SCOUT.md` (2026-12-17), `AFM/PaperCLN11/SCOUT.md` (2026-12-16) | no CL development in AFP/HOL Light/Rocq/Mizar/atlas-lean; reused where they apply |

## §1 Verdict table

See `GATE.md` — one row per claim (C1–C44), same verdicts. Summary: **2 `EXISTS-FULL`** (C13 the
Gavrilyuk–Metsch modular congruence; C36 the PG(3,7) hand restrictions already in [B7a]/[B7c]),
**8 `EXISTS-PARTIAL`** (C9, C10, C12, C21, C26, C29, C37, C44 — the flag formula [Pe91], the affine
companions [B-aff], the Drudge classification [Dr99], the q=9 reductions [B9]), **34 `NONE-FOUND`**.

## §2 Competitor sources read in detail

- **Ihringer, arXiv 2411.16288v2**, *A Survey of Cameron–Liebler Sets and Low Degree Boolean Functions in
  Grassmann Graphs* (2024; chapter in a 2026 Springer volume). The full text was searched by keyword: the
  only "collineation" is a reference title; "stabilizer" occurs only for the prescribed groups of the known
  constructions (O−(4,q), PGL(2,q), subgroups of order q²(q+1)); no theorem restricts the collineations of
  a CL line class. The survey lists the state of the art on existence and non-existence.
- **Gavrilyuk–Metsch [GM14]** (JCTA 127 (2014) 224–242): the modular equality x² + n_π(n_π − x) ≡ 0
  (mod q+1); it is a congruence, not an equality; it is the source of C13's weak form. De Beule–Mannaert
  (2110.09330) is the affine/projective version (Thm 1.1).
- **Penttila [Pe91]** (Geom. Dedicata 37 (1991) 245–252): the row-space/equivalence characterisations and
  the flag formula p(P,π) = (s_P+n_π−x)/(q+1); source of C9's flag formula.
- **Bruen–Drudge [BD99]**, **Cossidente–Pavese [CP19]**, **Feng–Momihara–Xiang [FMX15]**,
  **De Beule–Demeyer–Metsch–Rodgers [DDMR16]**, **Feng–Momihara–Rodgers–Xiang–Zou [FMRXZ21]**:
  constructions with prescribed stabilising groups (O−(4,q), PGL(2,q), etc.); they show which groups can
  occur, never which collineations cannot.
- **The author's own [B-aff]** (`AFM/PaperACLcoll` v12, 2026-12-20): affine CL classes of AG(3,q); Lemma
  2.1 (k_P, plane types j_σ), Lemma 2.2 (deviation identity), Proposition 3.3 (orbit divisibility),
  Theorem 4.7 (homothety/biaxial homology), Corollary 4.2 (d(x) = gcd), Table 1 (twelve prime-order
  subgroups of AΓL(3,9)). The present draft's projective Lemma 2.1/Prop 2.2 specialise to it at n_H = 0;
  its §7.2 affine cases are [B-aff]'s exclusions.
- **The author's own [B7a]** (Zenodo 24810796, 2026-12-04): computer-assisted proof that in PG(3,7)
  classes with x = 18, 21, 24 have trivial stabiliser, only trivial classes admit order 19, and order 5 or
  7 forces x = 25. The draft's §7.1 reproduces these by hand from the new theorems.
- **The author's own [B7c]** (Zenodo 25093408, 2026-12-09): PG(3,7)/PG(3,8) parameter lists with Farkas
  certificates; Proposition 6.6 refutes x = 16 for q = 7, used in §7.1.
- **The author's own [B9]** (Zenodo 25171313): the q = 9 CL reduction in PG(n,9), n ≥ 4; the order-13
  mult.56 agreement and the openness of PG(3,9) x ∈ {36,37}.
- **The author's own [B-sym]** (Zenodo 24850931): collineation restrictions for two-intersection *point*
  sets in PG(3,q), q an odd square (Theorem A elements of order p/spread type/odd prime order dividing
  q²+1; Theorem B Singer-type, homologies, Baer involutions). Different object (point sets of type
  (m,m+s)), same method family; cited as the method analogue only.

## §3 Published mathematics (not formalisation)

No published paper was found that states a collineation-restriction theorem for Cameron–Liebler line
classes of PG(3,q): the literature searches above (arXiv 33 records, OpenAlex 68 works + keyword queries,
the survey full text, web search) return only constructions with prescribed groups, non-existence results
for parameters, and the modular equality. The closest published mathematics is (i) Gavrilyuk–Metsch's
modular equality, (ii) Penttila's flag formula and characterisations, (iii) the author's own affine and
point-set papers.

## §4 Gaps of this search

- zbMATH Open / MathSciNet / Google Scholar not queryable from this host; OpenAlex + arXiv used instead.
- Zenodo read through OpenAlex (indexes the author's records).
- AFP / HOL Light / Rocq / Mizar / Metamath not re-crawled today; earlier 2026 scouts found no CL
  development.
- GitHub repository search only (the code search API needs a token).
- The Diophantine conditions of Theorems 1.1(b)/4.5 were searched by phrase, not against a number-theory
  index.
- The brief names "Meagher's bounds": no Meagher parameter bound was found; the bounds are Metsch's.

## §5 What the paper may claim

- May claim, as not found in the sources searched: the projective potentials k, t and the pencil identity
  (C10–C12, C14), the flag inequality (C15), the fixed-pencil lemma (C17), the order-q and semisimple
  collineation theorems (C1–C8, C18–C35), the transversal lemma (C25), the full-homology argument (C27,
  C28), and the computations of §8 (C38–C42).
- Must cite, never claim as new: the flag formula and row-space definitions ([Pe91]), the modular equality
  ([GM14]) and its affine specialisation ([B-aff]), the affine analogues ([B-aff]), the PG(3,7) statements
  ([B7a], [B7c]), the q=9 reduction ([B9]), the Drudge classification ([Dr99]), the constructions ([BD99],
  [CP19], [FMX15], [DDMR16], [FMRXZ21]) and the two-intersection point-set analogue ([B-sym]).
- No first-ness language anywhere: "not found in the sources searched" only. §7.1 states plainly that the
  restrictions were obtained with a computer in [B7a] and are reproduced here by hand.
