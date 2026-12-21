# STATEMENT_SHEET — PaperCLPG3Q

Every numbered result of the paper, its label, and the record behind the label. Labels: **L** = Lean
(kernel-checked), **CC** = certified computation (a RoundingSat refutation checked by VeriPB), **SR** =
solver result (CP-SAT, no independent certificate), **CK** = checked computation (a non-solver re-check
run here with its record), **P** = prose, **O** = open. Table 3 of the paper is
the short form of this sheet.

| result | label | what backs it |
|---|---|---|
| Theorem 1.1(a) | P | from Lemma 3.5 (Theorem 4.3) |
| Theorem 1.1(b) | P | from Theorem 4.5 |
| Theorem 1.2(a) | P | from Theorem 4.1 |
| Theorem 1.2(b) | P | from Theorem 5.4 |
| Theorem 1.3(a) | **L** (congruence part) + P | `CLPG3Q.d4_dvd` (r prime, r ∣ q²+1, r ∣ x(q²+q+1) ⇒ r ∣ x); the geometric part is prose |
| Theorem 1.3(b) | **P**; auxiliary arithmetic fact (Lean): `d3_not_dvd_q1` | the orbit divisibility and flag counts are prose; r ∤ q+1 when r ∣ q²+q+1 (`d3_not_dvd_q1`) is a separate auxiliary fact, not a statement of the theorem |
| Theorem 1.3(c) | P | from Theorems 6.4, 6.5 |
| Theorem 1.3 end | P | from Corollary 6.6, Theorem 5.2 |
| Lemma 2.1 | **L** | `s_eq`, `W_eq`, `w_eq`, `w_plane_sum`, `flag_formula`, `sum_s_ptsOn`, `sum_n_planesThrough` |
| Proposition 2.2(a)–(c) | **L** | `pot_flag`, `pot_line_k`, `pot_line_t`, `pot_plane_k`, `pot_point_t` |
| Proposition 2.2(d) | **L** | `moment_plane`, `moment_point` |
| Proposition 2.2(e) | **L** | `pencil_identity'`, `pencil_identity` |
| Remark 2.3 | P | reducing (e) mod q+1; [GM14] congruence cited |
| Definition 3.1 | definition | — |
| Lemma 3.2 | **L** | `homog_equation` (both cases) |
| Proposition 3.3 | **L** (the two inequalities); P (equality case) | `flag_ineq`, `flag_ineq'`; equality iff homogeneous is prose |
| Remark 3.4 | SR | CP-SAT run of the original search |
| Lemma 3.5 | P | proof in Section 3 |
| Theorem 4.1 | P | proof in Section 4.1 |
| Theorem 4.2 | P | proof in Section 4.2 |
| Theorem 4.3 | P | proof in Section 4.3 |
| Remark 4.4 | P | [Dr99] for q = 3; the U-group argument |
| Theorem 4.5 | P | proof in Section 4.4 |
| Corollary 4.6 | P | proof in Section 4.4 |
| Remark 4.7 | P | centraliser analysis; searches CR 8.3, 8.4 |
| Lemma 5.1 | **L** | `transversal_count` |
| Theorem 5.2 | P | proof in Section 5.1 |
| Lemma 5.3 | P | proof in Section 5.2 |
| Theorem 5.4 | P | proof in Section 5.2 |
| Remark 5.5 | P | the q = 3 conic example; q = 4 hyperoval |
| Lemma 6.1 | P | proof in Section 6 |
| Theorem 6.2 | **L** (congruence r ∣ x) + P | `d4_dvd`; the orbit argument is prose |
| Theorem 6.3 | **P**; auxiliary arithmetic fact (Lean): `d3_not_dvd_q1` | orbits, flag congruences and [GM14] are prose; the auxiliary fact r ∤ q+1 when r ∣ q²+q+1 is `d3_not_dvd_q1`, not a statement of the theorem |
| Theorem 6.4 | P | proof in Section 6 |
| Theorem 6.5 | P | proof in Section 6 |
| Corollary 6.6 | P | proof in Section 6 |
| Section 7.1 (PG(3,7) hand restrictions) | P, reproducing [B7a] | arithmetic checked by `checks/spotchecks.py` |
| Section 7.2 + Table 1 | P + SR (+ [B-aff] for the affine cases, the order-7 rows included) | each row labelled in Table 1; CR 8.1–8.2 are solver results except as Section 10 records |
| Computational result 8.1 | SR; CC in part (conditional on the encoding and the orbit enumeration) | `q9_biax_x36` 2/2 certified; `q9_ord13` 4/4 and `q9_c2_x37` 1/1 timed out (solver-only) |
| Computational result 8.2 | SR | `q9_ord7_x36`, `q9_ord7_x37`: partial certification only (Section 10, Table 2) |
| Computational result 8.3 | SR; CC in part | `q13_x52` and `q17_x85_1s`: outcomes in Section 10, Table 2 |
| Computational result 8.4 | SR; CC in part | `q13_torus`: outcomes in Section 10, Table 2 |
| Section 8.3 checks | **CK** for the identities and the spot checks (re-run); record of the original search otherwise (not re-run) | fresh check `checks/fresh_ids.py` on five stored classes and two complements: 0 failures; equality in Proposition 3.3 exactly at homogeneous lines; `checks/spotchecks.py`; the symbolic algebra, exhaustive searches and CP-SAT consistency runs are original-search records (Section 10.4) |
| `CLPG3Q/Model.lean` (`pg2`, `pg2Empty`, `pg2Star`; `exists_proj3`, `exists_class`, `pg2Star_x`, `pg2Star_line`, `exists_star_class`) | **L** | concrete PG(3, 2) model, empty class and star class of a point (`x = 1`); the structures `Proj3`, `CLData` are inhabited, by an empty and by a non-empty class (Section 10.1) |
| Section 9 open problems | O | — |

Not formalised: every statement quantifying over collineations or over an arbitrary class in a geometric
PG(3, q); the equality case of Proposition 3.3; everything labelled SR, CC, P or O above. The Lean module
is the arithmetic of an abstract incidence model of PG(3, q), shown inhabited by the concrete PG(3, 2)
model `pg2`, the empty class `pg2Empty` and the star class `pg2Star` of `Model.lean`.
