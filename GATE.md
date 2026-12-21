---
paper: PaperCLPG3Q
gate_version: 1
claims_frozen_at: 2026-12-20T21:46:00Z
prior_art_started_at: 2026-12-20T21:47:00Z
prior_art_finished_at: 2026-12-20T22:02:00Z
formalization_started_at: null
decision: REFRAME
---

# GATE — Collineations of Cameron–Liebler line classes of PG(3, q) (draft 18 December 2026)

**Timing disclosure.** This is a **pre-formalisation** gate for everything this task writes (Lean module,
fresh checks, revised paper). The shipped draft (18 December 2026, 16 pp) is the author's own text and
predates the gate. The claim sheet below was transcribed from the draft (`draft.txt`, and the LaTeX source
`supplement_search/paper/collineations_pg3q.tex`) at 21:46Z before any query was read; no `.lean` file for
this paper existed in the workspace before that timestamp, and `formalization_started_at` is `null` at
freeze time. The gate audits the paper's own priority/novelty positions as rows (C2, C36, C37, C44).

**Scope.** Rows are per numbered statement and per computation record, one row per declaration cluster the
Lean module (or the paper's labelling) will carry, not per section.

## Claim sheet (frozen at `claims_frozen_at`)

| id | claim (hypotheses as the statement has them) | lean name (planned) | relies on |
|----|----------------------------------------------|---------------------|-----------|
| C1 | **Thm 1.1(a).** q ≥ 5 prime, L non-trivial CL class of PG(3,q) with parameter x, g of order q stabilising L, type (3,1) ⇒ x = (q²+1)/2 | arithmetic core only (`sylow` congruence) | C17, C20 |
| C2 | **Thm 1.1(b).** as C1, type (4) ⇒ q ≡ 1 (mod 4) and x or q²+1−x = q(q+1−w) with 2 ≤ w ≤ q and q(3q+2)−(q+w)² = D², \|D\| ≤ w; q ≡ 3 (mod 4) ⇒ x = (q²+1)/2 | `type4_values` (number-theory part) | C22 |
| C3 | **Thm 1.2(a).** q odd, E(C,H) stabilises L ⇒ x trivial | — | C18 |
| C4 | **Thm 1.2(b).** q ≥ 5, H(C,H) stabilises L ⇒ x trivial | — | C17, C28 |
| C5 | **Thm 1.3(a).** g ∈ PGL(4,q) prime order r ∤ q(q−1), d = ord_r(q) = 4, g stabilises L ⇒ r \| x | `semisimple_d4` (congruence part) | C31 |
| C6 | **Thm 1.3(b).** d = 3 ⇒ g fixes exactly one point P0 and one plane H0, and r divides the numbers of class lines through P0 and in H0 | `semisimple_d3` (congruence part) | C32 |
| C7 | **Thm 1.3(c).** d = 2: g fixes every line of a spread ⇒ x ∈ {0, q²+1}; g fixes a line pointwise ⇒ x ≡ χ(ℓ1)+χ(ℓ2) (mod r) | `semisimple_d2` (congruence part) | C33, C34 |
| C8 | **Thm 1.3 (end).** odd q, fixed-point-free involution ⇒ x ∈ {0,q²+1}; biaxial homology of odd prime order with axes ℓ1, ℓ2 ⇒ x ≡ χ(ℓ1)+χ(ℓ2) (mod q+1) | — | C35, C26 |
| C9 | **Lem 2.1.** w_P = (s_P−x)/(q(q+1)), Σ w_P = x, Σ_{P∈π} w_P = n_π/(q+1); flag formula p(P,π) = (s_P+n_π−x)/(q+1); Σ_{P∈ℓ} s_P = (q+1)(x+qχ(ℓ)) = Σ_{π⊃ℓ} n_π | `sP_eq`, `w_sum`, `w_plane_sum`, `flag_formula`, `line_sum_s`, `line_sum_s_eq_n` | incidence model, row-space rep. |
| C10 | **Prop 2.2(a)–(c).** k_P = (s_P−x+n̂)/(q+1), t_π = (n_π−n̂)/(q+1) integers; p(P,π) = k_P+t_π; Σ_{P∈ℓ}k_P = b+qχ(ℓ), Σ_{π⊃ℓ}t_π = a+qχ(ℓ); Σ_{P∈π}k_P = (q+1)b+qt_π, Σ_{π∋P}t_π = (q+1)a+qk_P | `k_int`, `t_int`, `pot_flag`, `pot_line_k`, `pot_line_t`, `pot_plane_k`, `pot_point_t` | C9 |
| C11 | **Prop 2.2(d).** Σ_{P∈π}(k_P+t_π)² = n_π(n_π+q); dually Σ_{π∋P}(k_P+t_π)² = s_P(s_P+q) | `moment_plane`, `moment_point` | C10, double counts |
| C12 | **Prop 2.2(e).** (q+1)Σ_{π⊃ℓ}t_π² + Σ_{P∈ℓ}k_P² = a(a+q)+b(b+q)+q(q+1)²χ(ℓ) and equivalently Σ_{π⊃ℓ}n_π² + Σ_{P∈ℓ}(s_P−x)² = (q+1)³(x+qχ(ℓ)) − (q+1)x(N0−x) | `pencil_identity`, `pencil_identity'` | C9, C10 |
| C13 | **Rem 2.3.** mod q+1: x(x−1)+2n̂(n̂−x) ≡ 0; affine class (n_H=0, n̂=0): pencil identity is (q+1)Σ j_σ² = x(x+q) | `pencil_mod`, `affine_specialisation` | C12, [GM14], [B-aff] |
| C14 | **Lem 3.2.** ℓ homogeneous for (P,π) ⇒ (s_P−x)²+(n_π−x)² = q²x if ℓ∉L and (s_P−x−q)²+(n_π−x−q)² = q²(q²+1−x) if ℓ∈L; x, resp. q²+1−x, is a sum of two squares | `homog_equation`, `homog_equation'` | C10, C12 |
| C15 | **Prop 3.3.** flag (P,π): p(P,π) ≤ q ⇒ (s_P−x)²+(n_π−x)² ≤ q²x; p(P,π) ≥ 1 ⇒ (s_P−x−q)²+(n_π−x−q)² ≤ q²(q²+1−x); equality iff a homogeneous line exists | `flag_ineq`, `flag_ineq'`, `flag_ineq_eq` | C12, C14, Cauchy–Schwarz |
| C16 | **Rem 3.4.** Prop 3.3 added to a CP-SAT model decides PG(3,7) type (3,1) x = 24 in 6 s vs not in 300 s | checked computation prose | C15 |
| C17 | **Lem 3.5.** q odd prime, g of order q, flag (P,π) with (i) all pencil lines fixed, others in orbits of length q, (ii) ≥ h homogeneous lines, h = q or (h = q−1, q ≥ 5) ⇒ x trivial or x=(q²+1)/2, p=(q+1)/2, {s,n}={(nq+1)/2, q²+(q+1)/2} | `fixed_pencil` (number-theory core) | C9, C14 |
| C18 | **Thm 4.1.** q odd, C ∈ H, E(C,H) stabilises L ⇒ x trivial | — | C17, [Me10] |
| C19 | **Thm 4.2.** q odd prime, g unipotent type (2,2) ⇒ only trivial classes | — | C17 |
| C20 | **Thm 4.3.** q ≥ 5 prime, g of type (3,1) stabilising non-trivial L: P0, π0; x=(q²+1)/2, p(P0,π0)=(q+1)/2, {s,n}={(q+1)/2, q²+(q+1)/2} | — | C17 |
| C21 | **Rem 4.4.** q = 3 conclusion ([Dr99]); for any odd prime power q ≥ 5 the group U = {I+aN+a²N²} forces x=(q²+1)/2 | — | C20, [Dr99] |
| C22 | **Thm 4.5.** q ≥ 5 prime, type (4): q ≡ 1 (mod 4), after complementation ℓ∉L, p(P0,π0)=q, x = q(q+1−w), 2 ≤ w ≤ q, (q+w)²+D² = q(3q+2), \|D\| ≤ w, {s,n} = {q(2q+2−w±D)/2} | `type4_values` (number theory) | C9, C14 |
| C23 | **Cor 4.6.** Sylow p-subgroup P of stabiliser of non-trivial class: \|P\| ∈ {1,q,q²}; if \|P\|>1 either all non-identity elements type (3,1), x=(q²+1)/2, same flag, or \|P\|=q generated by type (4) | — | C18–C22 |
| C24 | **Rem 4.7.** q = 13, x = 52 or 65 forced values; unipotent centraliser analysis; S ∩ N(⟨g⟩) = ⟨g⟩ ⋊ ⟨s⟩, ord s \| 12 | — | C22 |
| C25 | **Lem 5.1.** skew lines ℓ1, ℓ2: # class lines meeting both = x + q(χ(ℓ1)+χ(ℓ2)) | `transversal_count` | C10 |
| C26 | **Thm 5.2.** g = diag(1,1,μ,μ), μ prime order r \| q−1: (a) r odd ⇒ transversals through a set of points of one axis, x ≡ χ(ℓ1)+χ(ℓ2) (mod q+1); (b) r=2 ⇒ (q+1−2α)(q+1−2β) = (q+1)²−2x−2q(χ(ℓ1)+χ(ℓ2)) | `biaxial_odd`, `biaxial_two` | C25 |
| C27 | **Lem 5.3.** full homology H(C,H): a(Q), b(m), z(Q,m); (a)–(c) identities; q ≥ 5 ⇒ a ∈ {α0, α0+q−1}, b ∈ {β0, β0+q−1}, z, [Q∈T], [m∈S] formulas | — | C10 |
| C28 | **Thm 5.4.** q ≥ 5, H(C,H) stabilises L ⇒ x trivial | — | C27, PG(2,q) facts aside |
| C29 | **Rem 5.5.** q=3: conic and three skew lines give x=5; q=4: hyperoval and six skew lines, x=10 | — | C28 |
| C30 | **Lem 6.1.** g fixes line ℓ, prime r \| q+1 (q odd if r=2): (i) orbit lengths on ℓ divisible by r ⇒ n_π ≡ χ(ℓ), s_P ≡ x−χ(ℓ) (mod r); (ii) dual on planes ⇒ n_π ≡ x−χ(ℓ) (mod r) | — | C10 |
| C31 | **Thm 6.2.** d = ord_r(q) = 4 ⇒ r \| x and r \| q²+1−x | `semisimple_d4` | — |
| C32 | **Thm 6.3.** d = 3 ⇒ one fixed P0, H0, no fixed line; s_P0 ≡ n_H0 ≡ 0 (mod r); s_P0+n_H0 ≡ x (mod q+1); x²+n_H0(n_H0−x) ≡ 0 (mod q+1); if s_P0=N0 or n_H0=N0, removing the star/plane leaves a class with x−1 | `semisimple_d3` (congruences) | [GM14] |
| C33 | **Thm 6.4.** d = 2, r odd: (C1) I2⊕B: x ≡ χ(ℓ1)+χ(ℓ2) (mod r); (C2) B⊕B′: χ(ℓ1)=χ(ℓ2)=c, x ≡ 2c (mod r), r(q+1) \| a(a+q)+b(b+q)+q(q+1)²c; (C3) B⊕B: x ∈ {0,q²+1} | — | C30, C34 |
| C34 | **Thm 6.5.** g fixes every line of a spread S, r \| q+1 dividing all point-orbit lengths ⇒ x ∈ {0, q²+1} | — | C30 |
| C35 | **Cor 6.6.** odd q, fixed-point-free involution ⇒ x ∈ {0,q²+1} | — | C34 |
| C36 | **§7.1 PG(3,7).** hand restrictions: order 5 ⇒ x=25; order 7 ⇒ x=25; order 19 ⇒ only x=18, s=n=57 then x=16 class (nonexistent [B7c]); order 2 fpf excluded; order 3 biaxial homology excludes x=21 | — | C31, C32, C35, C26; [B7a], [B7c] |
| C37 | **§7.2 PG(3,9) + Table 1.** order 41 excluded (Thm 6.2); order 5 C3 excluded, C2 for x=36, C1 open; order 2 fpf excluded, biaxial x=36 two configs, x=37 four configs (undecided 4); order 3 E(C,H), U excluded; orders 13, 7 reduced to lists; Table 1 rows with labels | — | C5, C7, C26, C32, C33, C35; [B-aff], [B9] |
| C38 | **CR 8.1.** PG(3,9): no class x∈{36,37} with order 13; no x=37 with order 5 type (C2); no x=36 with biaxial involution | certified computation (OPB families `q9_ord13`, `q9_c2_x37`, `q9_biax_x36`) | C32, C26 |
| C39 | **CR 8.2.** PG(3,9): no class x∈{36,37} with order 7 | certified computation (`q9_ord7_x36`, `q9_ord7_x37`) | C32 |
| C40 | **CR 8.3.** PG(3,13) x=52 and PG(3,17) x=85: no order-q (type (4)) collineation | certified computation (`q13_x52`, `q17_x85_1s`, `q17_x85_2s`/`q17_x85_2s_solver`) | C22 |
| C41 | **CR 8.4.** PG(3,13) x∈{52,65}: no ⟨g,s⟩ with s ∈ T of order 3, 4, 6, 12 | certified computation (`q13_torus`) | C24 |
| C42 | **§8.3 checks.** identities on PG(3,3) x=5 and PG(3,5) x=10,12,13; algebra of 3.2/4.1/homology symbolic; conditions of 4.3/4.5 exhaustive q ≤ 53; system (i)–(iii) q=3,4,5,7; CP-SAT consistency | checked computation | C9–C15 |
| C43 | **§9 open problems.** existence of type (4) values; single order-p elements for q=p^h; homologies of smaller order; the open q=9 cases | — (open; no claim) | — |
| C44 | **Priority/novelty position.** collineations of CL line classes; potentials k,t on points and planes; pencil identity; homogeneous-line equation; flag inequality; order-q classification; semisimple congruences | — (claim about the literature) | all rows |

## Verdicts

Sources searched on 2026-12-20, 21:43–22:02Z: arXiv API (`all:"Cameron-Liebler"`, 33 records, newest
2608.11993; full text of Ihringer's survey 2411.16288v2; abstracts of 1803.10442, 1807.09118, 1707.01878),
OpenAlex (`title_and_abstract.search:Cameron-Liebler`, 68 works; `search=` queries for collineation /
automorphism / stabilizer / involution / unipotent / elation / homology / spread; 976 full-text works),
the author's own Zenodo records via OpenAlex (24810796 [B7a], 25093408/24992507 [B7c], 25171313 [B9],
24850931 [B-sym], 25171193), the local companion papers [B-aff] (PaperACLcoll v12) and [B9] (PaperAG39B),
GitHub repository search (`cameron-liebler`, 9 repos, only the author's and one GAP enumeration program),
Mathlib at the pinned toolchain (`grep -ril cameron|liebler` → 0 files), general web search. Full log in
`SCOUT.md`.

| id | verdict | locator | consequence |
|----|---------|---------|-------------|
| C1 | `NONE-FOUND` | arXiv 33 / OpenAlex 68 works; survey 2411.16288 contains no collineation restriction; the q=7 instance is [B7a] (computer, order 7 ⇒ x=25) | general claim not prior; may not claim the q=7 instance as new |
| C2 | `NONE-FOUND` | as C1; the q=7 instance (no type (4) since 7 ≡ 3 mod 4) is [B7a]; existence at q=5 x=10,16 from Gavrilyuk–Matkin 1803.10442 | general claim not prior; cite [GM18] for the q=5 existence |
| C3 | `NONE-FOUND` | no source for E(C,H) stabilising a CL line class restricting x; [B7a] excludes order p by computer at q=7 only | new; no first-ness beyond "not found in the sources searched" |
| C4 | `NONE-FOUND` | as C3; [B7a] treats an involution homology at q=7 x=24 only | new |
| C5 | `NONE-FOUND` | no source; [B-sym] Theorem B is the two-intersection *point* set analogue (author's own, different object) | new; cite [B-sym] for the method analogue |
| C6 | `NONE-FOUND` | as C5; [B9] uses order-3/13 invariant sections at q=9 but states no collineation theorem | new |
| C7 | `NONE-FOUND` | as C5; [B-aff] Theorem 4.7/Cor 4.2 are affine class analogues (author's own, different setting) | new; cite [B-aff] for the affine analogue |
| C8 | `NONE-FOUND` | as C5; [B7a] uses a sextic-form reformulation for an involution homology at q=7 x=24 | new; cite [B-sym] for fpf elements of two-intersection sets |
| C9 | `EXISTS-PARTIAL` | flag formula [Pe91] and the row-space definition [Pe91]; w_P = (s_P−x)/(q(q+1)) restates the affine [B-aff] Lemma 2.1(b)/(c) after homogenising; the joint point+plane sums are not found | may not claim the flag formula or the row-space equivalence; formalise the joint form |
| C10 | `EXISTS-PARTIAL` | (a)–(c) are C9 rewritten; the affine analogue is [B-aff] Lemma 2.1(b),(c); k-t split on flags is not stated in the sources found | formalise; no first-ness for the flag formula |
| C11 | `NONE-FOUND` | second-moment double counts of CL lines in a plane/through a point are not in [GM14] (congruence only), [DDMR20], [B-aff] (different moments) | formalise |
| C12 | `EXISTS-PARTIAL` | affine specialisation (n_H=0) is the deviation identity of [B-aff] Lemma 2.2 / the (q+1)Σj_σ² = x(x+q) identity; the projective pencil identity with both k and t is not found | formalise the projective form; cite [B-aff] for the affine specialisation |
| C13 | `EXISTS-FULL` | the congruence is a weak form of the Gavrilyuk–Metsch modular equality [GM14] (Thm 1.1; also 2110.09330 Thm 1.1); the affine identity is [B-aff] | cite [GM14] and [B-aff]; no priority claim anywhere |
| C14 | `NONE-FOUND` | the homogeneous-line equations and the sum-of-two-squares consequence are not in the sources; the technique is the classical second moment | new; formalise |
| C15 | `NONE-FOUND` | the flag inequality (s−x)²+(n−x)² ≤ q²x is not in the literature found; classical Cauchy–Schwarz method | new; formalise |
| C16 | `NONE-FOUND` | the CP-SAT run of Remark 3.4 is the author's own record (`supplement_search` logs) | checked computation; not prior art |
| C17 | `NONE-FOUND` | fixed-pencil lemma not found; affine analogue is not in [B-aff] | new |
| C18 | `NONE-FOUND` | as C3 | new |
| C19 | `NONE-FOUND` | no source; PG(3,3) classification [Dr99] covers q=3 only | new |
| C20 | `NONE-FOUND` | as C1 | new |
| C21 | `EXISTS-PARTIAL` | the q=3 assertion is the Drudge classification [Dr99]; the U-group statement is not in [GM14]/[B-aff]/sources | cite [Dr99]; may claim the U-group part only |
| C22 | `NONE-FOUND` | explicit type-(4) value list and Diophantine condition not found; q=5 x=10,16 existence [GM18] | new; cite [GM18] |
| C23 | `NONE-FOUND` | no source; Bruen–Drudge [BD99] attains q² (Sylow of PΩ−(4,q)) | new; cite [BD99] |
| C24 | `NONE-FOUND` | the q=13 forced values and the normaliser analysis are not in the sources; standard PGL(4,q) centraliser facts | new |
| C25 | `NONE-FOUND` | transversal count not found; [B-aff] has related transversal counts for affine classes but not this projective form | new |
| C26 | `EXISTS-PARTIAL` | [B-aff] Theorem 4.7(b) is the affine biaxial-homology congruence; [B7a] settles one involution-homology case at q=7 by computer; the (a)/(b) structure for PG(3,q) line classes is not found | cite the affine analogue; formalise |
| C27 | `NONE-FOUND` | the full-homology (a)(Q), b(m), z(Q,m) system is not in the sources | new |
| C28 | `NONE-FOUND` | [B7a] settles the involution homology at q=7, x=24 only; no general theorem found | new |
| C29 | `EXISTS-PARTIAL` | q=3 via [Dr99] classification (conic and three skew lines, x=5); q=4 hyperoval remark is a finite check not found in print | cite [Dr99]; label the q=4 remark checked computation |
| C30 | `NONE-FOUND` | orbit-divisibility on a fixed line is the [B-aff] Proposition 3.3 machinery in the affine setting; the projective lemma is not found | new; cite [B-aff] for the method |
| C31 | `NONE-FOUND` | no source for the d=4 divisibility for CL line classes; [B-sym] Theorem A is the point-set analogue | new |
| C32 | `NONE-FOUND` | no source; uses [GM14] as cited | new |
| C33 | `NONE-FOUND` | no source for (C1)–(C3) in the CL line class setting | new |
| C34 | `NONE-FOUND` | no source | new |
| C35 | `NONE-FOUND` | no source; [B-sym] Theorem B treats fpf elements of two-intersection sets | new |
| C36 | `EXISTS-FULL` | [B7a] (Zenodo 24810796) proves by computer: trivial stabiliser for x = 18,21,24; order 19 ⇒ trivial class; order 5 or 7 ⇒ x = 25. [B7c] (25093408) gives no x = 16. The paper's contribution is the hand proofs | cite [B7a]/[B7c] and say plainly "reproduce by hand"; no priority claim |
| C37 | `EXISTS-PARTIAL` | [B-aff] Table 1 excludes order 7 and 13 for affine x=36 and the reflection; [B9] §9/Table 2 records the order-13 mult.56 search; [B7a] for q=7 rows; the projective order-13/7 reductions and Table 1 are new | Table 1 rows inherit the citations; solver rows keep "without certificates" |
| C38 | `NONE-FOUND` | new computation; the affine cases overlap [B-aff] Table 1 | re-run here with the OPB kit; label certified or solver |
| C39 | `NONE-FOUND` | as C38 | as C38 |
| C40 | `NONE-FOUND` | new computation | as C38 |
| C41 | `NONE-FOUND` | new computation | as C38 |
| C42 | `NONE-FOUND` | checks of identities (some from [GM14], [B-aff]) and own searches | re-run the identity checks independently |
| C43 | `NONE-FOUND` | open problems; no claim | state as open |
| C44 | `EXISTS-PARTIAL` | the collineation question appears in the literature only for the author's own affine classes [B-aff] and two-intersection point sets [B-sym], and via the classical constructions ([BD99], [CP19], [FMX15], [DDMR16], [FMRXZ21] prescribe groups); no general collineation restriction for CL line classes found | may claim novelty only as "not found in the sources searched"; name [B-aff], [B-sym] and [B7a] in the prior-art section |

No row is restated as an instance claim of an `EXISTS-FULL` general theorem except C13 (cited to [GM14]) and
C36 (cited to [B7a]/[B7c]).

## Decision: `REFRAME`

The new content is the projective potential/pencil machinery (C9–C12, C14, C15, C17, C25), the order-q and
semisimple classification theorems (C1–C8, C18–C35) and the §8 computations (C38–C42). Two rows are
`EXISTS-FULL` and force the REFRAME: C13 (the mod-(q+1) congruence is a weak form of the Gavrilyuk–Metsch
modular equality [GM14]) and C36 (the PG(3,7) hand restrictions reproduce, by hand, statements already
proved with a computer in the author's [B7a]/[B7c]). Consequences fixed at the gate:

1. The paper must present C13 as the Gavrilyuk–Metsch congruence and the affine specialisation as [B-aff]'s
   identity, never as new; the revised text says so.
2. §7.1 must say plainly that the restrictions were obtained with a computer in [B7a] and are reproduced
   here by hand (it already does); the priority sentence, if any, is dropped.
3. Everywhere else the claim is "not found in the sources searched", with the overlap table naming [B-aff],
   [B-sym], [B7a], [B9], [GM14], [Pe91].
4. The affine cases of §7.2 (`n_H0 = 0` or `s_P0 = 0`) are [B-aff]'s Table 1 and must stay cited.

Formalisation and the fresh computations may start.

## Findings recorded at the gate

- **F1 (Meagher).** The task brief names "Meagher's bounds" among the literature to check. No parameter
  bound by Karen Meagher on CL line classes was found; the bounds cited and found are Metsch's ([Me10],
  [Me14]). Meagher's CL work is on sets in permutation groups (2308.08254). Recorded so the gate does not
  silently drop a named source.
- **F2 (draft labels).** The draft's Table 1 and §8 mark solver results "without certificates". The
  shipping certificate kit is untested; until this task's runs, every §8 claim stays "solver-only" in the
  labelling.
- **F3 (PG(3,7) x = 16).** §7.1 uses "a class with x = 16 does not exist in PG(3,7) [B7c]". [B7c]
  (Zenodo 25093408) Proposition 6.6 refutes x ∈ {8,9,10,13,16,17} for q = 7 by exact Farkas certificates
  (Table 4: 16 is not in the "not refuted" column), so the citation is correct as read in the shipped text.

## Gaps of this search

- zbMATH Open, MathSciNet and Google Scholar were not queryable from this host; OpenAlex and arXiv stand in
  for them. A 2025–26 journal article without an arXiv/OpenAlex record could be missed.
- Zenodo search was read through OpenAlex, which indexes the author's records.
- AFP, HOL Light, Rocq, Mizar, Metamath: no CL development known from the 2026-12-09/16 scouts; not
  re-crawled.
- GitHub code search covers public repositories; the GitHub code API needed a token, repository search was
  used instead.
- The Diophantine conditions of C2/C22 were searched by phrase, not against a number-theory index.

## Post-gate addendum (2026-12-21, from the full review of r7)

- **C12 (pencil identity).** The full review of r7 (`reviews/REVIEW_FULL_R7_ASTRA.md`, F1) pointed to
  the pattern identity of A. L. Gavrilyuk, I. Matkin, T. Penttila, *Derivation of Cameron–Liebler line
  classes*, Des. Codes Cryptogr. 86 (2018) 231–236 (arXiv:1609.03774), Proposition 2.2(d): in the pattern
  variables t_ij = p(P_i, π_j) − χ(ℓ) one has Σ t_ij² = x(x + q) (ℓ ∉ L) or q³ + q² + (x−1)² + q(x−1)
  (ℓ ∈ L); this is the square-sum form of Prop 2.2(e), equivalent to it by Prop 2.2(b). The arXiv API
  query of the gate returned only the 33 newest matching records and did not reach this older paper. C12
  therefore stays `EXISTS-PARTIAL`, and the paper now cites [GMP18] in Sections 2 and 11 and claims only
  the potential form and its applications. No other row changes.
