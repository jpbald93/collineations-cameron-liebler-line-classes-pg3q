# Collineations of Cameron–Liebler line classes of PG(3, q), with a Lean 4 arithmetic core

*Draft v1 — 2026-12-20. Rebuilt in the house format from the draft of 18 December 2026. The prior-art gate is recorded (Section 11); the potential and pencil identities, the second-moment inequality, the transversal count and the arithmetic core of the semisimple congruences are formalised in Lean 4; the certificate kit of Section 8 has been run, with the outcomes recorded in Section 10 and Table 2.*

## Abstract

We study which collineations of PG(3, q) can stabilise a Cameron–Liebler line class. The tools are a pair of integer potentials on the points and planes, a pencil identity for the second moments, and its consequence for lines on which a collineation acts regularly away from one point and one plane. For q ≥ 5 prime a non-trivial class admitting a collineation of order q has parameter x = (q² + 1)/2, unless q ≡ 1 (mod 4) and x is one of a few explicit values coming from regular unipotent elements; for q ≡ 3 (mod 4) only (q² + 1)/2 is possible. For q odd the full group of elations, and for q ≥ 5 the full group of homologies, with a given centre and axis stabilise only trivial classes. For semisimple collineations of prime order r we obtain r | x when ord_r(q) = 4 and congruences when ord_r(q) ∈ {2, 3}; fixed-point-free involutions stabilise only trivial classes. As applications we reproduce by hand the order-5, 7 and 19 restrictions on collineations of non-trivial classes in PG(3, 7) obtained earlier with a computer (for order 19 using the known non-existence of a class with x = 16 in PG(3, 7)), and restrict the collineations of a putative class with parameter 36 or 37 in PG(3, 9): it has no collineation of order 41. Separately, and clearly marked as such, we report computer searches for the remaining orders. The potential identities, the potential form of the pencil identity, the second-moment inequality, the transversal count and the arithmetic core of the semisimple congruences are formalised in Lean 4; the computer searches are labelled solver results or certified computations exactly as Section 10 records.

## 1. Introduction

### 1.1 The theorems

A Cameron–Liebler line class with parameter x in PG(3, q) is a set L of lines meeting every line spread in exactly x lines [CL82]; then |L| = x(q² + q + 1), and the characteristic vector of L lies in the row space of the point–line incidence matrix [Pe91]. Such classes were introduced in the study of collineation groups with equally many orbits on points and on lines, and Penttila [Pe91] gave several equivalent characterisations. The complement of a class with parameter x is a class with parameter q² + 1 − x, and duality maps classes to classes with the same parameter. The *trivial* classes are the empty set, the set star(P) of lines through a point, the set line(π) of lines in a plane, star(P) ∪ line(π) for P ∉ π, and their complements; their parameters are 0, 1, 2 and q² + 1, q², q² − 1, and every class with x ≤ 2 is trivial. We call x *trivial* if x ∈ {0, 1, 2, q² − 1, q², q² + 1}.

Non-trivial classes exist: Bruen and Drudge [BD99] constructed classes with x = (q² + 1)/2 for odd q, and further families have parameters (q² + 1)/2 [CP18, CP19], (q² − 1)/2 for q ≡ 5, 9 (mod 12) [FMX15, DDMR16] and (q + 1)²/3 for q ≡ 2 (mod 3) [FMRXZ21]. On the other side, there are no non-trivial classes with x ≤ q [Me10], a bound later raised to roughly q^{4/3} [Me14], and the modular equality of Gavrilyuk and Metsch [GM14], generalised to higher dimension by De Beule and Mannaert [BM22], excludes many further parameters.

Most known examples were constructed, or found by computer, as unions of orbits of a prescribed collineation group. It is therefore natural to ask which collineations can stabilise a non-trivial class at all. Write p for the characteristic. Every collineation of PG(3, q) of order p that lies in PGL(4, q) is unipotent, with Jordan type (2, 1, 1) (an elation), (2, 2), (3, 1) (if p ≥ 3) or (4) (if p ≥ 5; a regular unipotent element). Our first result settles collineations of order q for q prime.

**Theorem 1.1.** Let q ≥ 5 be prime and let L be a non-trivial Cameron–Liebler line class of PG(3, q) with parameter x, stabilised by a collineation g of order q. Then g is unipotent of type (3, 1) or (4), and

(a) if g has type (3, 1), then x = (q² + 1)/2;

(b) if g has type (4), then q ≡ 1 (mod 4), and x or q² + 1 − x equals q(q + 1 − w) for an integer 2 ≤ w ≤ q such that q(3q + 2) − (q + w)² is a square not exceeding w².

In particular, if q ≡ 3 (mod 4), then x = (q² + 1)/2.

The value (q² + 1)/2 is attained: the Bruen–Drudge classes admit PΩ−(4, q), whose unipotent elements have type (3, 1). The values in (b) are, for q ≤ 41: 10, 16 (q = 5), 52, 65, 105, 118 (q = 13), 85, 205 (q = 17), 261, 581 (q = 29), 533, 1149 (q = 41), and none for q = 37. In PG(3, 5) classes with x = 10 and 16 admitting an element of type (4) exist (the x = 10 class is in the classification of Gavrilyuk and Matkin [GM18]); computer searches (Section 8) indicate that no class with x = 52 for q = 13 or x = 85 for q = 17 admits a collineation of order q, and we do not know whether x = 65 for q = 13, or any of the values for q ≥ 29, occurs. We also show that a Sylow p-subgroup of the stabiliser of a non-trivial class has order 1, q or q², and order q² only when x = (q² + 1)/2 (Corollary 4.6); the Bruen–Drudge classes attain q².

Our second result concerns the classical groups of perspectivities. For a point C and a plane H, let E(C, H) (if C ∈ H) be the group of elations and H(C, H) (if C ∉ H) the group of homologies with centre C and axis H; they have orders q and q − 1.

**Theorem 1.2.** (a) If q is odd and E(C, H) stabilises L, then x is trivial. In particular, for q an odd prime every elation stabilises only trivial classes.

(b) If q ≥ 5 and H(C, H) stabilises L, then x is trivial.

For semisimple collineations of prime order we prove the following (Section 6).

**Theorem 1.3.** Let g ∈ PGL(4, q) have prime order r ∤ q(q − 1), let d = ord_r(q) ∈ {2, 3, 4}, and let g stabilise L.

(a) If d = 4, then r | x.

(b) If d = 3, then g fixes exactly one point P₀ and one plane H₀, and r divides the numbers of class lines through P₀ and in H₀.

(c) If d = 2 and g fixes every line of a line spread, then x ∈ {0, q² + 1}; if d = 2 and g fixes a line pointwise, then x ≡ χ(ℓ₁) + χ(ℓ₂) (mod r) for its two fixed lines ℓ₁, ℓ₂.

Moreover, for odd q every fixed-point-free involution of PGL(4, q) stabilises only classes with x ∈ {0, q² + 1}, and a biaxial homology of odd prime order stabilising L, with axes ℓ₁, ℓ₂, forces x ≡ χ(ℓ₁) + χ(ℓ₂) (mod q + 1).

Here χ is the characteristic function of L. Section 7 applies these results to PG(3, 7), where they reproduce by hand part of the list of restrictions obtained with a computer in [B7a] (the order-5, 7 and 19 exclusions and part of the order-2 and order-3 ones), and to PG(3, 9), where the existence of classes with x ∈ {36, 37} is open [B9]. The proofs rest on a potential formulation of a class (Section 2): integers k_P on points and t_π on planes with p(P, π) = k_P + t_π for every flag, where p(P, π) is the number of class lines through P in π. Besides linear relations, these satisfy a quadratic identity on every pencil of planes (Proposition 2.2(e)). When a collineation is regular on the points of a line other than P and on the planes through it other than π, the identity becomes the Diophantine equation

```text
(s_P − x)² + (n_π − x)² = q² x
```

or its complementary form (Lemma 3.2), where s_P and n_π count the class lines through P and in π. Without regularity it becomes an inequality (Proposition 3.3).

### 1.2 What is formalised and what is checked

A Lean 4 module, in a separate Lean project at a pinned toolchain, formalises the following arithmetic: the identities of Sections 2 and 3, the transversal count of Section 5, and two number-theoretic congruences recorded for Section 6 (if r is prime, r | q² + 1 and r | x(q² + q + 1), then r | x; if r is prime and r | q² + q + 1, then r ∤ q + 1; the first is used in Theorem 6.2, the second is an auxiliary fact). In an abstract finite incidence model of PG(3, q) — points, lines, planes with the standard incidence and counting axioms as fields — it proves: Lemma 2.1 (the weights, the flag formula and the line sums); Proposition 2.2(a)–(e) (the integer potentials, the line and plane sums, both second moments and the pencil identity in both forms); Lemma 3.2 (the homogeneous-line equations); both inequalities of Proposition 3.3; Lemma 5.1 (the transversal count); and the two arithmetic facts stated above. The chosen representative n̂ in the Lean model is n evaluated at an arbitrary chosen plane; changing n̂ by j(q + 1) shifts k_P by j and t_π by −j. The Lean statements are conditional on the two structures; both are inhabited (the concrete PG(3, 2) model `pg2`, its empty class `pg2Empty` and the star class `pg2Star` of a point, of `Model.lean`, Section 10.1), and no construction of the abstract model from a spread-defined class is formalised. No statement quantifying over collineations is formalised, and the equality case of Proposition 3.3 is not formalised. Every numbered result carries one of six labels in Table 3: *Lean* (kernel-checked), *certified computation* (a pseudo-Boolean refutation checked by an independent verifier), *solver result* (a computer search without an independent certificate), *checked computation* (a non-solver re-check run here with its record), *prose*, or *open*.

The computer results of Section 8 were obtained with CP-SAT; the supplementary certificate kit re-encodes the subproblems behind them as pseudo-Boolean feasibility problems in OPB format, to be refuted by RoundingSat and checked by VeriPB. Section 10 records, family by family, which instances are verified UNSAT by a checked proof, which stay solver-only, and which were not run. In addition the identities of Lemma 2.1, Proposition 2.2, Lemma 3.2 and Proposition 3.3 were re-checked by an independent program written from the definitions on the five stored classes of PG(3, 3) and PG(3, 5); all checks pass, and equality in Proposition 3.3 occurs exactly at homogeneous lines.

### 1.3 What is not claimed

We claim no classification of classes and no existence of a class at q = 9, x ∈ {36, 37}. The solver results of Section 8 are labelled as such wherever they are used: they rest on CP-SAT, without an independent certificate where Section 10 says so, and the reduction to finitely many subproblems combines the arguments of Sections 2–7 with the orbit enumerations recorded in the shipped search package (Section 8); only the infeasibility of each resulting subproblem is what the certificates check. The Lean module covers the arithmetic of the incidence model, not the geometry of collineations. Prior art is recorded in Section 11, with its coverage limits. The PG(3, 7) hand restrictions of Section 7.1 reproduce statements already proved with a computer in [B7a]; the congruence of Remark 2.3 is a weak form of the modular equality of Gavrilyuk and Metsch [GM14]; the square-sum identity behind Proposition 2.2(e), in its pattern form, is [GMP18, Proposition 2.2(d)]; the affine specialisations of the pencil identity and of the homology arguments are those of [B-aff]; no priority is claimed over any of them.

## 2. Potentials and the pencil identity

Throughout, L is a Cameron–Liebler line class of PG(3, q) with parameter x, χ(ℓ) = [ℓ ∈ L], s_P = |L ∩ star(P)|, n_π = |L ∩ line(π)|, and p(P, π) is the number of class lines through P in π for a flag (P, π). We write N₀ = q² + q + 1. The characteristic vector χ lies in the row space of the point–line incidence matrix [Pe91], so there are rational weights w_P with χ(ℓ) = Σ_{P ∈ ℓ} w_P for every line ℓ.

**Lemma 2.1** (*Lean*). w_P = (s_P − x)/(q(q + 1)), Σ_P w_P = x, and Σ_{P ∈ π} w_P = n_π/(q + 1) for every plane π. For a flag (P, π), p(P, π) = (s_P + n_π − x)/(q + 1), and for a line ℓ, Σ_{P ∈ ℓ} s_P = (q + 1)(x + qχ(ℓ)) = Σ_{π ⊃ ℓ} n_π.

*Proof.* Summing χ over the lines through P gives s_P = (q² + q)w_P + W with W = Σ_Q w_Q, and summing over all lines gives |L| = N₀W, so W = x. Summing over the lines of π gives n_π = (q + 1) Σ_{P ∈ π} w_P, and over the lines of π through P it gives p(P, π) = q w_P + Σ_{Q ∈ π} w_Q. The last two equalities follow from the line equation and from Σ_{π ⊃ ℓ} Σ_{Q ∈ π} w_Q = W + q Σ_{Q ∈ ℓ} w_Q. *q.e.d.*

The flag formula is Penttila's [Pe91]. Since p(P, π) is an integer, s_P + n_π ≡ x (mod q + 1) for every flag, and hence for every point P and plane π (two points lie in a common plane, and two planes meet). Fix an integer n̂ ≡ n_π (mod q + 1) and put

```text
k_P = (s_P − x + n̂)/(q + 1),   t_π = (n_π − n̂)/(q + 1),   a = x − n̂,   b = n̂.
```

These are integers; changing n̂ by q + 1 shifts k by 1 and t by −1.

**Proposition 2.2** (*Lean*). (a) p(P, π) = k_P + t_π for every flag (P, π).

(b) Σ_{P ∈ ℓ} k_P = b + qχ(ℓ) and Σ_{π ⊃ ℓ} t_π = a + qχ(ℓ) for every line ℓ.

(c) Σ_{P ∈ π} k_P = (q + 1)b + q t_π and Σ_{π : P ∈ π} t_π = (q + 1)a + q k_P.

(d) Σ_{P ∈ π} (k_P + t_π)² = n_π(n_π + q) for every plane π, and dually Σ_{π : P ∈ π} (k_P + t_π)² = s_P(s_P + q) for every point P.

(e) *(Pencil identity.)* For every line ℓ,

```text
(q + 1)(Σ_{π ⊃ l} t_π² + Σ_{P ∈ l} k_P²) = a(a + q) + b(b + q) + q(q + 1)² χ(l).
```

Equivalently, Σ_{π ⊃ ℓ} n_π² + Σ_{P ∈ ℓ} (s_P − x)² = (q + 1)³(x + qχ(ℓ)) − (q + 1)x(N₀ − x).

*Proof.* (a)–(c) are Lemma 2.1 rewritten. (d) counts ordered pairs of class lines of π by their common point, using (a); the second statement is dual. For (e), χ = χ² gives, for every plane,

```text
n_π = Σ_{m ⊂ π} (Σ_{P ∈ m} w_P)² = q Σ_{P ∈ π} w_P² + n_π²/(q + 1)²,
```

by Lemma 2.1. Summing over the q + 1 planes through ℓ, each point off ℓ is counted once and each point of ℓ is counted q + 1 times. Inserting w_P = (s_P − x)/(q(q + 1)), Σ_P w_P² = (|L| − x²)/(q² + q) (from the same computation over all lines) and Σ_{π ⊃ ℓ} n_π = (q + 1)(x + qχ(ℓ)) gives the second form; substituting n_π = b + (q + 1)t_π, s_P = a + (q + 1)k_P and using (b) gives the first. *q.e.d.*

In the pattern variables of [GMP18] — t_{ij} = p(P_i, π_j) − χ(ℓ) for the points P_i of ℓ and the planes π_j ⊃ ℓ — the second form of (e) reads Σ_{i,j} t_{ij}² = x(x + q) for ℓ ∉ L and q³ + q² + (x − 1)² + q(x − 1) for ℓ ∈ L, which is [GMP18, Proposition 2.2(d)]; by (b) the two forms are equivalent.

**Remark 2.3** (*prose*). Reducing (e) modulo q + 1 gives x(x − 1) + 2n̂(n̂ − x) ≡ 0 (mod q + 1), a weak form of the modular equality x(x − 1)/2 + n_π(n_π − x) ≡ 0 (mod q + 1) of [GM14]. For an affine class (n_H = 0 for some plane H; cf. [DMSS20]), (e) on a line of H with n̂ = 0 is the identity (q + 1) Σ_σ j_σ² = x(x + q) over the parallel classes of planes through that line used in [B-aff].

## 3. Homogeneous lines

**Definition 3.1.** Let P ∈ ℓ ⊂ π. The line ℓ is *homogeneous for (P, π)* if k is constant on the q points of ℓ other than P and t is constant on the q planes through ℓ other than π. This holds if some collineation stabilising L fixes P and π and is transitive on both sets.

**Lemma 3.2** (*Lean: the two equations; the sum-of-two-squares consequence is prose*). If ℓ is homogeneous for (P, π), then

```text
(s_P − x)² + (n_π − x)² = q² x   if l ∉ L,
(s_P − x − q)² + (n_π − x − q)² = q²(q² + 1 − x)   if l ∈ L.
```

In particular x, respectively q² + 1 − x, is a sum of two squares.

*Proof.* By Proposition 2.2(b), k takes the value κ = (b + qχ(ℓ) − k_P)/q on ℓ \ {P} and t the value τ = (a + qχ(ℓ) − t_π)/q on the planes through ℓ other than π. Substituting these and k_P = (s_P − x + n̂)/(q + 1), t_π = (n_π − n̂)/(q + 1) into the pencil identity, the difference of its two sides is 1/q times the difference of the two sides of the stated equation, and n̂ cancels (a direct expansion). The second equation is the first for the complementary class, which has parameter q² + 1 − x and counts N₀ − s_P, N₀ − n_π. Finally q²x is a sum of two squares if and only if x is, by the criterion that a positive integer is a sum of two squares exactly when every prime ≡ 3 (mod 4) occurs to an even power. *q.e.d.*

Using Σ k² ≥ (Σ k)²/q over the q points of ℓ other than P (and the same for t) in place of homogeneity gives an inequality valid for every flag.

**Proposition 3.3** (*Lean: the inequalities; the equality case is prose*). For every flag (P, π): if p(P, π) ≤ q, then (s_P − x)² + (n_π − x)² ≤ q² x; if p(P, π) ≥ 1, then (s_P − x − q)² + (n_π − x − q)² ≤ q²(q² + 1 − x). Equality holds if and only if some line through P in π outside (respectively inside) L is homogeneous for (P, π).

*Proof.* Let ℓ be a line through P in π with χ(ℓ) = 0. By Proposition 2.2(b) the q values of k on ℓ \ {P} have sum b − k_P, so their squares have sum at least (b − k_P)²/q, with equality if and only if they are equal; likewise for t on the planes through ℓ other than π. Inserting these lower bounds in the pencil identity on ℓ and simplifying as in Lemma 3.2 gives the first inequality. The second is the first for the complementary class. *q.e.d.*

**Remark 3.4** (*solver result*). Proposition 3.3 is also useful computationally. Added as constraints (one pair per flag, reified on p(P, π) ≤ q and p(P, π) ≥ 1) to an exact model of classes invariant under a given collineation, it decides cases that are otherwise out of reach: for an element of type (3, 1) in PG(3, 7) and x = 24, CP-SAT proves infeasibility in 6 s with these constraints and does not finish in 300 s without them.

When the whole pencil at a flag is fixed, the arithmetic of Lemma 3.2 is decisive.

**Lemma 3.5** (*prose*). Let q be an odd prime, let g ∈ PGL(4, q) of order q stabilise L, and let (P, π) be a flag such that

(i) g fixes every line through P in π, and every other line through P or in π lies in a ⟨g⟩-orbit of length q;

(ii) at least h of the lines through P in π are homogeneous for (P, π) via g (that is, g fixes no other point of them and no other plane through them), where h = q, or h = q − 1 and q ≥ 5.

Then either x is trivial, or x = (q² + 1)/2, p(P, π) = (q + 1)/2, {s_P, n_π} = {(q + 1)/2, q² + (q + 1)/2}, and some, but not all, of the homogeneous lines lie in L.

*Proof.* Let u = p(P, π), s = s_P, n = n_π. By (i), s ≡ n ≡ u (mod q). Complementation maps (x, s, n, u, χ) to (q² + 1 − x, N₀ − s, N₀ − n, q + 1 − u, 1 − χ) and preserves the hypotheses and the conclusion. If all homogeneous lines lie outside L, then u ≤ q + 1 − h and the first equation of Lemma 3.2 holds; if all lie in L, we pass to the complement; otherwise both equations hold. Put A = s − x, B = n − x; as s ≡ n (mod q), A − B = qD with D ∈ ℤ. When the first equation holds, A + B = (q + 1)u − x and A² + B² = q²x, so ((q + 1)u − x)² + q²D² = 2q²x and q | (q + 1)u − x. Writing x = u + qy,

```text
(u − y)² + D² = 2u + 2qy,   s, n = x + (q/2)(u − y ± D).
```

*All homogeneous lines outside L.* Here u ≤ q + 1 − h ≤ 2, and u ≤ 1 if h = q; in both cases 2u/q < 1. From s, n ≥ 0 we get ±D ≤ u + y + 2u/q, so |D| ≤ u + y, and therefore 2u + 2qy ≤ (u − y)² + (u + y)², that is, y(q − y) ≤ u² − u ≤ 2. If 1 ≤ y ≤ q − 1, then y(q − y) ≥ q − 1, which exceeds 2 for q ≥ 5, and exceeds u² − u = 0 when u ≤ 1. Hence y ≤ 0 or y ≥ q, so x ≤ 2 or x ≥ q², and x is trivial.

*Mixed.* Subtracting the two equations of Lemma 3.2 and using s + n = x + (q + 1)u gives x = u + q(q − 1)/2, so y = (q − 1)/2. With v = u − (q + 1)/2 the relation above becomes v² + D² = q², and s, n = (1/2)(N₀ + (q + 2)v ± qD). If v ≠ 0, then 0 < |v| ≤ (q − 1)/2 and q|D| = q√(q² − v²) > q² − v², so (q + 2)|v| + q|D| > q² + |v|(q + 2 − |v|) ≥ q² + q + 1; then one of s, n is negative or exceeds N₀. Hence v = 0 and D = ±q, which is the stated conclusion. *q.e.d.*

## 4. Collineations of order q, q prime

Let q = p be prime. Then PΓL(4, q) = PGL(4, q), and a collineation g of order p lifts to a unipotent matrix; put N = g − I. Its Jordan type is (2, 1, 1), (2, 2), (3, 1) or (4), and type (4) has order p only for p ≥ 5.

### 4.1 Elations

**Theorem 4.1** (*prose*). Let q be odd, C ∈ H, and suppose that E(C, H) stabilises L. Then x is trivial.

*Proof.* Take n̂ = n_H, so t_H = 0, and put d = p(C, H) = k_C. The group fixes every point of H and every plane through C, and is regular on the q points other than C of each line ℓ through C, ℓ not in H, and on the q planes other than H through each line m ⊂ H, C ∉ m. By Proposition 2.2(b), k takes the value κ₀ + χ(ℓ) on ℓ \ {C} and t the value τ₀ + χ(m) on those planes, with κ₀ = (n̂ − d)/q and τ₀ = (x − n̂)/q integers. Let m ⊂ H with C ∉ m, and π ≠ H a plane through m. The points of π \ m correspond to the q² lines through C not in H, of which σ = s_C − d are class lines. With d_Q = p(Q, H) = k_Q for Q ∈ H and t = τ₀ + χ(m), Proposition 2.2(d) for π reads

```text
Σ_{Q ∈ m} (d_Q + t)² + q²(κ₀ + t)² + (2κ₀ + 2t + 1)σ = (n̂ + (q + 1)t)(n̂ + (q + 1)t + q),
```

and Σ_{Q ∈ m} d_Q = n_H + qχ(m); so Σ_{Q ∈ m} d_Q² depends only on χ(m). Summing over the q² lines of H not through C, of which n_H − d are class lines, and using Σ_{m ∌ C} Σ_{Q ∈ m} d_Q² = q(Σ_{Q ∈ H} d_Q² − d²) = q(n_H(n_H + q) − d²), a direct computation gives

```text
(q − 1)(u − v)² + (q + 1)((q − 1)d − q² + x)² = q²(2x² − 2(q² + 1)x + q²(q + 1)),
```

where u = n_H − d and v = σ. The right side is negative for (q + 3)/2 ≤ x ≤ q² − (q + 1)/2, since the roots of 2x² − 2(q² + 1)x + q²(q + 1) lie in ((q + 1)/2, (q + 2)/2) and in the interval symmetric to it under x ↦ q² + 1 − x. So x ≤ (q + 1)/2 or q² + 1 − x ≤ (q + 1)/2, and x is trivial by [Me10]. *q.e.d.*

For q = p every elation generates E(C, H), which gives Theorem 1.2(a).

### 4.2 Type (2, 2)

**Theorem 4.2** (*prose*). Let q be an odd prime and g unipotent of type (2, 2). Then g stabilises only trivial classes.

*Proof.* Here ℓ₀ = ker N = im N is a line, fixed pointwise. A g-invariant plane contains im N, so the fixed planes are the q + 1 planes through ℓ₀, and u ↦ Π_u = N⁻¹(u) is a bijection from the points of ℓ₀ to these planes. A g-invariant line other than ℓ₀ is ⟨v, Nv⟩ with v ∉ ℓ₀, so it passes through u = ⟨Nv⟩ and lies in Π_u; conversely every line through u in Π_u is fixed. Hence at the flag (u, Π_u) the whole pencil is fixed, every other line through u or in Π_u lies in an orbit of length q, and each of the q lines M ≠ ℓ₀ of the pencil is homogeneous via g. So Lemma 3.5 applies with h = q at every point u ∈ ℓ₀.

Suppose x is non-trivial. Then x = (q² + 1)/2 and p(u, Π_u) = (q + 1)/2 for every u ∈ ℓ₀. But by Proposition 2.2(a),(b) and the bijection u ↦ Π_u,

```text
Σ_{u ∈ l₀} p(u, Π_u) = Σ_{u ∈ l₀} k_u + Σ_{Π ⊃ l₀} t_Π = x + 2qχ(l₀),
```

so (q + 1)²/2 = (q² + 1)/2 + 2qχ(ℓ₀), that is, q = 2qχ(ℓ₀), which is impossible. *q.e.d.*

### 4.3 Type (3, 1)

**Theorem 4.3** (*prose*). Let q ≥ 5 be prime and g unipotent of type (3, 1) stabilising a non-trivial class L. Let P₀ = ker N ∩ im N and π₀ = ker N². Then x = (q² + 1)/2, p(P₀, π₀) = (q + 1)/2 and {s_{P₀}, n_{π₀}} = {(q + 1)/2, q² + (q + 1)/2}.

*Proof.* A g-invariant 2-space U is either ker N or satisfies NU = ⟨Nu⟩ ⊆ U ∩ ker N ∩ im N = P₀, so that U ⊆ N⁻¹(P₀) = π₀; both kinds pass through P₀ and lie in π₀. So the fixed lines are exactly the q + 1 lines through P₀ in π₀. The fixed points are those of ker N and the fixed planes those containing im N. A line ℓ through P₀ in π₀ other than ker N and im N therefore has P₀ as its only fixed point and ⟨ℓ, im N⟩ = π₀ as its only fixed plane, so it is homogeneous via g. Lemma 3.5 with h = q − 1 gives the result. *q.e.d.*

**Remark 4.4** (*prose*). For q = 3 the conclusion also holds, by Drudge's classification of the classes of PG(3, 3) [Dr99] (the only non-trivial parameter is 5 = (9 + 1)/2). The proof uses only that ⟨g⟩ is regular on the relevant orbits, so for any odd prime power q ≥ 5 it applies to the group U = {I + aN + (a²/2)N² : a ∈ GF(q)} (a product (I + aN + (a²/2)N²)(I + bN + (b²/2)N²) = I + (a+b)N + ((a+b)²/2)N² holds as N³ = 0), whose non-identity elements g_a satisfy g_a − I = aN(I + aN/2) and so have the invariant subspaces, kernel and image of N (and ker(g_a − I)² = ker N²), so that the same orbit counts (all non-trivial orbits of size q and the same homogeneous lines) apply: a non-trivial class stabilised by U has x = (q² + 1)/2. The arithmetic of Lemma 3.5 is unchanged for a prime power q: q² | ((q + 1)u − x)² implies q | (q + 1)u − x, and the remaining steps use only integers y, D and q ≥ 5. For q = 3: complementing if necessary so that a homogeneous line lies outside L, the first equation in the proof of Lemma 3.5 gives u ≡ x (mod 3), hence u = 2, then y = 1, D² = 9 and {s, n} = {2, 11}; this does not use the excluded branch of the lemma.

### 4.4 Type (4)

**Theorem 4.5** (*prose*). Let q ≥ 5 be prime and g unipotent of type (4) stabilising a non-trivial class L; let P₀, ℓ, π₀ be its fixed point, line and plane. Then q ≡ 1 (mod 4), and, after replacing L by its complement if necessary, ℓ ∉ L, p(P₀, π₀) = q, and x = q(q + 1 − w) for some 2 ≤ w ≤ q such that (q + w)² + D² = q(3q + 2) for an integer D with |D| ≤ w; moreover {s_{P₀}, n_{π₀}} = {(q/2)(2q + 2 − w ± D)}.

*Proof.* The lines through P₀ = ker N correspond to the points of V/P₀, and the lines in π₀ = ker N³ to the lines of π₀; on both, g acts as a single Jordan block of size 3. So ℓ = ker N² is the only fixed line through P₀ and the only fixed line in π₀, the q other lines through P₀ in π₀ form one orbit, and all other orbits on these lines have length q. Also g is regular on ℓ \ {P₀} and on the planes through ℓ other than π₀ (these correspond to the points of V/ℓ, where g acts as a block of size 2), so ℓ is homogeneous for (P₀, π₀). With c = χ(ℓ) we get s_{P₀} ≡ n_{π₀} ≡ c (mod q) and u = p(P₀, π₀) ∈ {c, c + q}. Complementation preserves all of this and replaces c by 1 − c, so let c = 0.

With A, B, D as in the proof of Lemma 3.5, q | (q + 1)u − x and u ∈ {0, q} give x = qy. If u = 0, then s_{P₀}, n_{π₀} = (q/2)(y ± D) ≥ 0 gives |D| ≤ y, while y² + D² = 2qy; y = 0 gives D = 0 and x = 0, trivial, so y > 0 and y ≥ q; then x = qy ≥ q², trivial. If u = q, then s_{P₀}, n_{π₀} = (q/2)(q + 1 + y ± D) ≤ N₀ gives y + |D| ≤ q + 1, and (q + 1 − y)² + D² = 2qy; with w = q + 1 − y this is (q + w)² + D² = q(3q + 2) with |D| ≤ w, and x is non-trivial exactly when 2 ≤ w ≤ q. Finally, gcd(q, 3q + 2) = 1; if q ≡ 3 (mod 4), the prime q divides q(3q + 2) exactly once, so q(3q + 2) is not a sum of two squares. *q.e.d.*

*Proof of Theorem 1.1.* By Theorems 4.1 and 4.2, g is not of type (2, 1, 1) or (2, 2); Theorems 4.3 and 4.5 give (a) and (b). *q.e.d.*

**Corollary 4.6** (*prose*). Let q ≥ 5 be prime, L a non-trivial class, and P a Sylow p-subgroup of its stabiliser in PGL(4, q). Then |P| ∈ {1, q, q²}. If |P| > 1, either all non-identity elements of P have type (3, 1), x = (q² + 1)/2, and they all have the same flag (P₀, π₀) and fix exactly the lines through P₀ in π₀; or |P| = q, P is generated by an element of type (4), and x is as in Theorem 4.5.

*Proof.* For q ≥ 5, (q² + 1)/2 ≡ (q + 1)/2 ≢ 0, 1 (mod q), so by Theorems 4.1–4.3 and 4.5 all non-identity elements of P have type (3, 1), or all have type (4). Every non-identity element of P has order p (it is unipotent of block size at most 4 < p, since q = p ≥ 5). If P ≠ 1 choose z ∈ Z(P) of order p; every element of P commutes with z and so preserves the subspaces ker(z − 1)^i and im(z − 1)^i.

*Type (3, 1).* P fixes P₀ = P₀(z), π₀ = π₀(z), ker(z − 1) and im(z − 1), and acts on the pencil of lines through P₀ in π₀, a projective line over GF(q), as a p-group fixing two of its points. A non-trivial p-element of PGL(2, q) fixes exactly one point, so P fixes every line of the pencil. An element h ∈ P of type (3, 1) fixes exactly the lines through P₀(h) in π₀(h), so P₀(h) = P₀ and π₀(h) = π₀, and h ≠ 1 fixes no line through P₀ outside π₀. Thus P acts semiregularly on these q² lines, and |P| divides q².

*Type (4).* P fixes the fixed point P₀ and the fixed line ℓ of z, and every h ≠ 1 in P fixes no point of ℓ other than P₀; so P is semiregular on these q points and |P| = q.

The bound is attained: the Bruen–Drudge classes admit PΩ−(4, q) ≅ PSL(2, q²), whose Sylow p-subgroups have order q². *q.e.d.*

**Remark 4.7** (*prose*). Theorem 4.5 leaves, for q = 13, the parameters 52 and 65 (and their complements). By the theorem, a class with x = 52 (respectively 65) and an element g of type (4) has, up to duality, s_{P₀} = 130 and n_{π₀} = 104 (respectively 169 and 78), and by Lemma 3.2 and Proposition 2.2(b) the values s_R for R ∈ ℓ and n_σ for σ ⊃ ℓ are then forced as well. In a basis with g = exp(N), Ne_i = e_{i+1}, the unipotent part of the centraliser of g is {I + bN + cN² + dN³}, and multiplying such an element by g^{−b} gives an elation, an element of type (2, 2), or the identity. Hence the stabiliser S of the class meets the centraliser only in ⟨g⟩, and S ∩ N(⟨g⟩) is the semidirect product of ⟨g⟩ by ⟨s⟩; the ambient normaliser is the semidirect product of C(g) with T = {diag(1, λ, λ², λ³)}, and by Schur–Zassenhaus (complement conjugacy over the cyclic torus quotient N(⟨g⟩)/C(g)) a complement ⟨s⟩ may be conjugated by an element of C(g) into T; its order divides 12. The computer searches for x ∈ {52, 65}, and for x = 85 when q = 17, are reported in Section 8 (Computational results 8.3 and 8.4).

## 5. Homologies

### 5.1 Transversals and biaxial homologies

**Lemma 5.1** (*Lean*). For skew lines ℓ₁, ℓ₂, the number of class lines meeting both is x + q(χ(ℓ₁) + χ(ℓ₂)).

*Proof.* P ↦ ⟨P, ℓ₂⟩ is a bijection from the points of ℓ₁ to the planes through ℓ₂, and a line meeting both lies in exactly one pencil (P, ⟨P, ℓ₂⟩), all of whose lines meet ℓ₂. So the count is Σ_{P ∈ ℓ₁} (k_P + t_{⟨P, ℓ₂⟩}) = (b + qχ(ℓ₁)) + (a + qχ(ℓ₂)). *q.e.d.*

**Theorem 5.2** (*prose*). Let g = diag(1, 1, µ, µ), with µ of prime order r | q − 1, stabilise L; g fixes the skew lines ℓ₁, ℓ₂ pointwise.

(a) If r is odd, the class lines meeting ℓ₁ and ℓ₂ are all transversals through a set of points of ℓ₁, or all transversals through a set of points of ℓ₂, and x ≡ χ(ℓ₁) + χ(ℓ₂) (mod q + 1).

(b) If r = 2, there are integers 0 ≤ α, β ≤ q + 1 with (q + 1 − 2α)(q + 1 − 2β) = (q + 1)² − 2x − 2q(χ(ℓ₁) + χ(ℓ₂)).

*Proof.* For P ∈ ℓ₁ and Q ∈ ℓ₂, g fixes P and Q and has orbits of length r on the other points of PQ, so Proposition 2.2(b) gives χ(PQ) ≡ k_P + k_Q − n̂ (mod r). If r ≥ 3, the difference of two rows of the 0/1 matrix (χ(PQ))_{P,Q} is constant modulo r with entries in {−1, 0, 1}, hence constant; so all rows are equal, or every row is constant. The count of Lemma 5.1 is then a multiple of q + 1. If r = 2, then χ(PQ) ≡ f(P) + f′(Q) (mod 2), and with α = |f⁻¹(1)|, β = |f′⁻¹(1)| the count is (q + 1)(α + β) − 2αβ. *q.e.d.*

### 5.2 The full homology group

Let C ∉ H and let H(C, H), cyclic of order q − 1, stabilise L. It fixes C, every point of H, every line through C, every line of H, every plane through C and H, and is regular on the q − 1 points of each line CQ (Q ∈ H) other than C, Q. Write T ⊆ H for the traces of the class lines through C, S for the class lines in H, d_Q for the number of lines of S through Q ∈ H, e_m = |T ∩ m| for a line m ⊂ H, and take n̂ = n_H, K = k_C.

**Lemma 5.3** (*prose*). For a flag (Q, m) of H, the q − 1 lines through Q in ⟨C, m⟩ other than CQ and m form one orbit; let z(Q, m) = 1 if they are class lines and 0 otherwise. Put a(Q) = d_Q − [Q ∈ T] and b(m) = e_m − [m ∈ S]. Then

(a) a(Q) + b(m) = K + (q − 1)z(Q, m) for every flag (Q, m) of H;

(b) (q − 1)(Σ_{m : Q ∈ m} z(Q, m) − [Q ∈ T]) = x − n_H + q a(Q) for every point Q of H;

(c) (q − 1)(Σ_{Q ∈ m} z(Q, m) − [m ∈ S]) = n_H − (q + 1)K + q b(m) for every line m of H.

If q ≥ 5, then a takes values in {α₀, α₀ + q − 1} and b in {β₀, β₀ + q − 1} for some integers α₀, β₀; writing a(Q) = α₀ + (q − 1)ε_Q, b(m) = β₀ + (q − 1)η_m, E = {Q : ε_Q = 1}, H₁ = {m : η_m = 1}, there are integers c₀, µ, µ′ with z(Q, m) = ε_Q + η_m − c₀ on flags, [Q ∈ T] = ε_Q + |{m ∈ H₁ : Q ∈ m}| − µ, and [m ∈ S] = η_m + |E ∩ m| − µ′.

*Proof.* (a) is Proposition 2.2(a) for the flag (Q, ⟨C, m⟩): the pencil consists of CQ, m and the orbit; k_Q = d_Q, and t_{⟨C,m⟩} = e_m − K by the flag (C, ⟨C, m⟩). (b) counts the class lines through Q and compares with s_Q = x − n_H + (q + 1)d_Q; (c) counts the class lines in ⟨C, m⟩ and compares with n_{⟨C,m⟩} = n_H + (q + 1)(e_m − K). As the incidence graph of H is connected, (a) makes a constant modulo q − 1; its range lies in [−1, q + 1], of length q + 2 < 2(q − 1) for q ≥ 5. The same holds for b. Then (a) gives z, and substituting into (b) and (c) gives the last two formulas. *q.e.d.*

**Theorem 5.4** (*prose*). If q ≥ 5 and H(C, H) stabilises L, then x is trivial.

*Proof.* Write deg(Q) = |{m ∈ H₁ : Q ∈ m}|. Counting the lines of S through Q with the formula for [m ∈ S] gives d_Q = deg(Q) + |E| + qε_Q − (q + 1)µ′, while d_Q = a(Q) + [Q ∈ T] = α₀ + qε_Q + deg(Q) − µ; so α₀ = |E| − (q + 1)µ′ + µ. Also n_H = |S| = |H₁| + (q + 1)|E| − N₀µ′, and Lemma 5.3(b) gives x = n_H − qα₀ + (q − 1)µ − (q² − 1)c₀. Together,

```text
x = |E| + |H₁| − µ − µ′ − (q² − 1)c₀.   (*)
```

What remains of Lemma 5.3 are the conditions (i) ε_Q + deg(Q) − µ ∈ {0, 1} for every point Q of H, (ii) η_m + |E ∩ m| − µ′ ∈ {0, 1} for every line m of H, and (iii) ε_Q + η_m − c₀ ∈ {0, 1} for every flag of H. Replacing E, H₁ by their complements and (c₀, µ, µ′) by (1 − c₀, q + 1 − µ, q + 1 − µ′) preserves (i)–(iii) and turns (*) into q² + 1 − x. By (iii), c₀ ∈ {−1, 0, 1, 2}, with c₀ = −1 only if E = H₁ = ∅ and c₀ = 2 only for the complementary configuration. So we may assume c₀ ∈ {−1, 0}; then (iii) says that no point of E lies on a line of H₁.

We use two facts about PG(2, q). (F1) A nonempty proper set of k points meeting every line in µ or µ + 1 points satisfies k² − (2µ(q + 1) + 1)k + µ(µ + 1)N₀ = 0, whose discriminant is 1 − 4µq(q − µ); hence µ ∈ {0, q}, and the set is a point or the complement of a point. (F2) An arc of k points meets k(q + 1) − k(k − 1)/2 lines, and dually.

If E = ∅, (i) says that every point lies on deg(Q) ∈ {µ, µ + 1} lines of H₁. If H₁ is empty (deg ≡ 0, µ ∈ {−1, 0}) or all lines (deg ≡ q + 1, µ ∈ {q, q + 1}), (*) gives x ∈ {0, 1, 2} or x ∈ {q² − 1, q², q² + 1} directly. Otherwise (F1) gives µ ∈ {0, q}, so H₁ is one line (µ = 0) or all lines but one (µ = q); (ii) then fixes µ′ and (*) gives the same six values. The case H₁ = ∅ is dual, and this covers c₀ = −1. So let E ≠ ∅ ≠ H₁ and c₀ = 0. A point of E lies on no line of H₁, so (i) gives µ ∈ {0, 1}; dually µ′ ∈ {0, 1}. If µ′ = 0, every line meets E in at most one point, so |E| = 1; if µ′ = 1, E is an arc and H₁ is the set of lines missing E. Dually, µ = 0 gives |H₁| = 1, and µ = 1 makes H₁ a set of lines, no three concurrent, covering every point outside E.

- µ = µ′ = 0: E = {P}, H₁ = {m₀} with P ∉ m₀, and x = 2.
- µ′ = 0, µ = 1: h = |H₁| lines cover the q² + q points other than P, so by (F2) h² − (2q + 3)h + 2q² + 2q = 0, whose discriminant −4q² + 4q + 9 is negative. The case µ′ = 1, µ = 0 is dual.
- µ = µ′ = 1: with k = |E| and h = |H₁|, (F2) gives k(q + 1) − k(k − 1)/2 + h = N₀ = h(q + 1) − h(h − 1)/2 + k. The difference is (k − h)(2q + 1 − k − h)/2. If k = h, then k² − (2q + 5)k + 2q² + 2q + 2 = 0, with discriminant −4q² + 12q + 17 < 0 for q ≥ 5. If k + h = 2q + 1, then h² − (2q + 1)h + 2q² − 2q = 0, with discriminant −4q² + 12q + 1 < 0 for q ≥ 4.

Hence x ∈ {0, 1, 2}, or x ∈ {q² − 1, q², q² + 1} by complementation. *q.e.d.*

**Remark 5.5** (*prose*). For q = 3 the last case has the solution k = 4, h = 3, a conic and its three skew lines, giving x = 5; a class of PG(3, 3) with x = 5 stabilised by H(C, H) exists (it is among the classes of Drudge's classification [Dr99]; the stored PG(3, 3), x = 5 class of the certificate kit is an example). For q = 4 a hyperoval and its six skew lines satisfy (i)–(iii) with x = 10, but there Lemma 5.3 does not give the two-value structure.

## 6. Semisimple elements of order prime to q(q − 1)

**Lemma 6.1** (*prose*). Let g stabilise L and fix a line ℓ, and let r be a prime dividing q + 1 (q odd if r = 2).

(i) If every ⟨g⟩-orbit on the points of ℓ has length divisible by r, then n_π ≡ χ(ℓ) and s_P ≡ x − χ(ℓ) (mod r) for all planes π and points P.

(ii) If every orbit on the planes through ℓ has length divisible by r, then n_π ≡ x − χ(ℓ) (mod r) for all planes π.

*Proof.* k is constant on orbits, so r | Σ_{P ∈ ℓ} k_P = n̂ + qχ(ℓ) ≡ n̂ − χ(ℓ) (mod r); and n_π ≡ n̂, s_P ≡ x − n̂ (mod r) because r | q + 1. (ii) is dual. *q.e.d.*

Let g ∈ PGL(4, q) have prime order r ∤ q(q − 1) and stabilise L, and let d = ord_r(q) ∈ {2, 3, 4}. A lift A can be chosen with A^r = I.

**Theorem 6.2** (*Lean: the congruence r | x when r | q² + 1 and r | x(q² + q + 1); prose: the rest*). If d = 4, then r | x and r | q² + 1 − x.

*Proof.* The minimal polynomial of A is irreducible of degree 4, so g fixes no line and all line orbits have length r. Hence r | |L| = x(q² + q + 1), and r ∤ q² + q + 1 because r | q² + 1. *q.e.d.*

**Theorem 6.3** (*Lean: the auxiliary fact r ∤ q + 1 when r | q² + q + 1; prose: the rest, including the flag-count congruences*). If d = 3, then g fixes exactly one point P₀ and one plane H₀, P₀ ∉ H₀, and no line. Moreover s_{P₀} ≡ n_{H₀} ≡ 0 (mod r), s_{P₀} + n_{H₀} ≡ x (mod q + 1), and x(x − 1)/2 + n_{H₀}(n_{H₀} − x) ≡ 0 (mod q + 1). If s_{P₀} = N₀ (respectively n_{H₀} = N₀), then L \ star(P₀) (respectively L \ line(H₀)) is a g-invariant class with parameter x − 1.

*Proof.* A = 1 ⊕ B with B irreducible on a 3-space W; the invariant subspaces are sums of ⟨v₀⟩ and W, so g fixes no line and all other points, lines and planes lie in orbits of length r. The orbits of lines through P₀ and in H₀ give the divisibilities; the residue relation of Section 2 and [GM14] give the rest; and a class containing a class with parameter 1 differs from it by a class. *q.e.d.*

**Theorem 6.4** (*prose*). Let d = 2 and r odd, and let A be the lift of g with A^r = I. Up to conjugacy A is one of

(C1) I₂ ⊕ B, fixing a line ℓ₁ pointwise and a skew line ℓ₂; then x ≡ χ(ℓ₁) + χ(ℓ₂) (mod r);

(C2) B ⊕ B′ with different eigenvalue pairs (r ≥ 5), fixing two skew lines ℓ₁, ℓ₂; then χ(ℓ₁) = χ(ℓ₂) = c, x ≡ 2c (mod r), and r(q + 1) | a(a + q) + b(b + q) + q(q + 1)² c;

(C3) B ⊕ B, a GF(q²)-scalar fixing every line of a regular spread; then x ∈ {0, q² + 1},

where B and B′ are companion matrices of irreducible quadratic polynomials over GF(q): since A^r = I, every eigenvalue of A is an r-th root of unity (paired as ζ, ζ^q = ζ^{−1}), the minimal polynomial of A divides x^r − 1, and det A = 1.

*Proof.* (C1) g fixes no point of ℓ₂ and no plane through ℓ₁, so Lemma 6.1(i) on ℓ₂ and (ii) on ℓ₁ give n̂ ≡ χ(ℓ₂) and x − n̂ ≡ χ(ℓ₁). (C2) Lemma 6.1(i) on both lines gives χ(ℓ₁) ≡ χ(ℓ₂), and (ii) gives x ≡ 2c; all orbits in the pencil identity on ℓ₁ have length r. (C3) follows from Theorem 6.5. *q.e.d.*

**Theorem 6.5** (*prose*). Let g stabilise L and fix every line of a line spread S, and let a prime r | q + 1 divide the length of every ⟨g⟩-orbit on points (q odd if r = 2). Then x ∈ {0, q² + 1}.

*Proof.* By Lemma 6.1(i), χ(ℓ) ≡ n̂ (mod r) for every ℓ ∈ S, so either all lines of S are in L or none is, and x = |L ∩ S| ∈ {0, q² + 1}. *q.e.d.*

**Corollary 6.6** (*prose*). For odd q, a fixed-point-free involution of PGL(4, q) stabilises only classes with x ∈ {0, q² + 1}.

*Proof.* A lift satisfies A² = λI with λ a non-square, so A is a GF(q²)-scalar; it fixes the lines of a regular spread and all its point orbits have length 2. *q.e.d.*

Theorems 6.2, 6.3, 6.4, 5.2 and Corollary 6.6 prove Theorem 1.3.

## 7. Small fields

### 7.1 q = 7

For q = 7 the non-trivial parameters not excluded by published results are 18, 21, 24, 25 up to complements, and 25 occurs [BD99]. With the help of a computer, [B7a] shows that classes with x ∈ {18, 21, 24} have trivial stabiliser, that only trivial classes admit an element of order 19, and that a non-trivial class admitting an element of order 5 or 7 has x = 25. The prime orders in PGL(4, 7) are 2, 3, 5, 7, 19. Our results give by hand:

- order 5 (ord₅(7) = 4): 5 | x by Theorem 6.2, so x = 25;
- order 7: x = 25 by Theorem 1.1, as 7 ≡ 3 (mod 4);
- order 19 (ord₁₉(7) = 3): Theorem 6.3 and the modular equality leave only x = 18 with s_{P₀} = n_{H₀} = 57; then star(P₀) ∪ line(H₀) ⊆ L, and removing it leaves a class with x = 16, which does not exist in PG(3, 7) [B7c] — so this exclusion uses the computer-assisted non-existence result of [B7c];
- order 2: fixed-point-free involutions are excluded by Corollary 6.6; order 3: biaxial homologies satisfy x ≡ χ(ℓ₁) + χ(ℓ₂) (mod 8), which excludes x = 21.

Homologies and biaxial involutions, and the remaining elements of order 3, are not decided by our methods. These statements reproduce by hand the computer-assisted results of [B7a] for the orders 5, 7, 19 and part of the order-2 and order-3 restrictions; the involution homology and the remaining order-3 (and biaxial involution) cases of [B7a] are not recovered here. No priority is claimed over them.

### 7.2 q = 9

Whether PG(3, 9) contains a class with x = 36 or 37 is open [B9]. The prime orders in PGL(4, 9) are 2, 3, 5, 7, 13, 41, and for a class L with x ∈ {36, 37} the theorems above give:

- order 41 (ord₄₁(9) = 4): excluded, since 41 ∤ 36, 37;
- order 5 (ord₅(9) = 2): type (C3) is excluded, and type (C2) for x = 36, both by Theorem 6.4; for x = 37 type (C2) is excluded by the arithmetic of Theorem 6.4 too: with c = 1, a = 1 + 5α, b = 1 + 5β, α + β = 7, the number a(a + 9) + b(b + 9) + 9·100·1 equals 1305 + 25(α² + β²) ≡ 30 (mod 50), which is not divisible by 5·10 = 50; type (C1) requires exactly one of ℓ₁, ℓ₂ in L for x = 36 and both for x = 37;
- order 2: fixed-point-free involutions are excluded. For a biaxial involution, Theorem 5.2(b) with q = 9 reads (5 − α)(5 − β) = 7 − (9/2)(χ(ℓ₁) + χ(ℓ₂)) for x = 36 and (5 − α)(5 − β) = 13/2 − (9/2)(χ(ℓ₁) + χ(ℓ₂)) for x = 37; so for x = 36 both axes are class lines and {α, β} = {3, 6} (up to complementing both sets), and for x = 37 exactly one axis is a class line and {α, β} = {3, 4} (again up to complementing both sets). In the proof of Theorem 5.2(b) the 100 transversals of the axes are all fixed and determined by the two sets; the normaliser orbit enumeration of the search package (Section 8) leaves 2 configurations of these transversals for x = 36 and 4 for x = 37;
- order 3: the elation group E(C, H) (order 9) and the group U of Remark 4.4 (order 9) are excluded, since (81 + 1)/2 = 41;
- orders 13 and 7 (ord(9) = 3): Theorem 6.3 leaves, for x = 36, (s_{P₀}, n_{H₀}) ∈ {(26, 0), (0, 26)} for order 13 and {(56, 0), (0, 56), (70, 56), (56, 70)} for order 7; for x = 37 it leaves (26, 91), (91, 26) for order 13 and (56, 21), (21, 56), (56, 91), (91, 56) for order 7, the cases with 91 = N₀ having star(P₀) or line(H₀) in L, so that removing it leaves an invariant class with x = 36 and n_{H₀} = 0 or s_{P₀} = 0. The cases with n_{H₀} = 0 or s_{P₀} = 0 are affine classes or their duals, and these were excluded in [B-aff].

The remaining cases were searched by computer; the results, which are not certified beyond what Section 10 records, are collected in Section 8. Table 1 summarises the status for q = 9.

| order | type | x = 36 | x = 37 |
|---|---|---|---|
| 41 | | excluded (Thm. 6.2) | excluded (Thm. 6.2) |
| 13 | | excluded (Thm. 6.3 + [B-aff], unpublished) | excluded (Thm. 6.3 + [B-aff], unpublished) |
| 7 | | excluded (CR 8.2 + [B-aff], unpublished)∗ | excluded (CR 8.2 + [B-aff], unpublished)∗ |
| 5 | (C3) | excluded (Thm. 6.5) | excluded (Thm. 6.5) |
| 5 | (C2) | excluded (Thm. 6.4) | excluded (Thm. 6.4) |
| 5 | (C1) | open | open |
| 3 | E(C, H), U (order 9) | excluded (Thm. 4.1; Rem. 4.4) | excluded (Thm. 4.1; Rem. 4.4) |
| 3 | single elation, (2, 2), (3, 1) | open | open |
| 2 | fixed-point-free | excluded (Cor. 6.6) | excluded (Cor. 6.6) |
| 2 | biaxial | excluded (CR 8.1)∗ | open |
| 2 | homology, Baer | open | open |

Table 1: Collineations of prime order of a putative class in PG(3, 9) with x ∈ {36, 37}. Entries marked ∗ rest on the computational results (CR) of Section 8; all of them are solver results, except that the biaxial-involution part of CR 8.1 (x = 36) is certified (Section 10, Table 2, conditional on the encoding and the orbit enumeration); the labels are those of Table 3. The row of order 3 labelled E(C, H), U (order 9) refers to those two subgroups: it does not exclude a single elation or a single element of type (3, 1) of order 3 (row "single elation, (2, 2), (3, 1)": open). The order-7 rows use, in addition to CR 8.2, the affine exclusion of [B-aff] for the cases with n_{H₀} = 0 or s_{P₀} = 0 (§7.2).

## 8. Computational results

The results in this section were obtained with a computer. Each says that certain systems of constraints have no solution. The solver used for the original searches, CP-SAT (OR-Tools 9.15), reports infeasibility but does not produce a certificate that can be checked independently. We therefore state these results separately, as computational results; none of them is used in any proof of Sections 2–6, and Table 1 (Section 7.2) marks the entries that depend on them. In each case the reduction to finitely many subproblems combines the hand argument of the earlier sections with the orbit enumerations of the shipped search package (normaliser actions, representatives and cube lists are computational records in `supplement_search/`); only the infeasibility of the resulting subproblems is checked by certificates. In particular the two verified biaxial instances certify two infeasible configurations; their exhaustiveness up to the normaliser is part of that enumeration record.

Models. For a group Γ ≤ PGL(4, q) and a parameter x, a Γ-invariant class corresponds to a 0/1 vector on the Γ-orbits of lines that satisfies, for every incident point–plane pair (P, π), Penttila's condition s_P + n_π − x = (q + 1) p(P, π). Our models add, as redundant constraints, the potentials and identities of Proposition 2.2 (n̂, k, t, the line sums, the moment identities and the pencil identity) and, where stated, the inequalities of Proposition 3.3. Large cases are split into subproblems by fixing χ on chosen Γ-orbits of lines, up to the normaliser of Γ; some subproblems are discarded before the solver is called, by exact integer checks derived from Proposition 2.2, which are described below.

Certificates. The supplementary material contains, for every subproblem behind the results below, a re-encoding as a 0/1 linear (pseudo-Boolean) feasibility problem in OPB format: Penttila's condition, with the potentials of Proposition 2.2 as 0/1 indicator variables. A proof-logging pseudo-Boolean solver (RoundingSat) can refute these instances, and the refutations can be checked by an independent checker (VeriPB). Section 10 records which families are certified and were run; all instances not certified remain solver results. The kit also generates the second-stage q = 17 families of Computational result 8.3 (the 19 448 choices of the split of cube 12 and the 136 choices that survive the pencil checks); these were not run for certificates (Section 10.3).

### 8.1 PG(3, 9)

**Computational result 8.1** (*solver result; certified in part*). In PG(3, 9), no class with x ∈ {36, 37} admits a collineation of order 13, no class with x = 37 admits a collineation of order 5 of type (C2), and no class with x = 36 admits a biaxial involution.

For order 13, the four cases left by Theorem 6.3 (Section 7) are each infeasible in 47–69 s; the two with x = 36 are affine classes and their duals, and the two with x = 37 reduce to them by removing line(H₀) or star(P₀), so all four also follow from [B-aff]. For type (C2) the whole model is infeasible in under 1 s. The order-13 and type (C2) parts of CR 8.1 are cross-checks of hand proofs: those cases are already excluded in Section 7.2 by Theorem 6.3 with [B-aff], and by Theorem 6.4 with the mod-50 arithmetic. For a biaxial involution with x = 36, Lemma 5.1 and Theorem 5.2(b) restrict the transversal configurations as above, the normaliser orbit enumeration of the search package leaves two of them, and both are infeasible in 32 s.

**Computational result 8.2** (*solver result; certified in part*). In PG(3, 9), no class with x ∈ {36, 37} admits a collineation of order 7.

After Theorem 6.3, the affine cases excluded in [B-aff] and duality, the cases left are (s_{P₀}, n_{H₀}) = (70, 56) for x = 36 and (56, 21) for x = 37. We split each by the set of ⟨g⟩-orbits of lines through P₀ and of lines in H₀ that lie in L; up to the normaliser of ⟨g⟩ this gives 9438 subproblems per case. In a subproblem χ is known on all lines through P₀ and in H₀, so s_Q (Q ∈ H₀), n_π (P₀ ∈ π), n̂, k_{P₀}, k_Q, t_π and t_{H₀} are determined. For Q ∈ H₀, the line sum and the pencil identity on P₀Q give the sum σ_Q and the sum of squares V_Q of k over the 8 points R ≠ P₀, Q of P₀Q. The flags (R, ⟨P₀, m⟩), for m through Q a line of H₀, confine each such k_R to the integers for which k_R + t_{⟨P₀,m⟩} = p(R, ⟨P₀, m⟩) lies between χ(P₀Q) and q + χ(P₀Q) for all m; dually for the planes through the lines of H₀. Requiring (σ_Q, V_Q) to be the sum and the sum of squares of 8 integers in that range, and the number of class lines through Q in ⟨P₀, m⟩ other than P₀Q and m to lie in [0, 8], eliminates 8823 subproblems for x = 36 and 8345 for x = 37 by exact arithmetic. The solver shows all the others infeasible, most within 60 s; the hardest needed the constraints of Proposition 3.3 (x = 36, up to 1543 s) or the moment identities of Proposition 2.2(c),(d) (x = 37, up to 333 s, a few only after a change of the solver's random seed).

Open cases. The other entries of Table 1 are open. For biaxial involutions with x = 37, Theorem 5.2(b) restricts the set sizes as in Section 7.2 and the normaliser orbit enumeration leaves four configurations; splitting by n̂ and by the parities of k on the axes gives 80 subproblems, of which 76 are infeasible. The other four stay undecided: split further by s at one point of an axis they give 18 pieces, of which 12 are undecided after 400–900 s each, and two of the four, run whole with lex-leader symmetry breaking, are undecided after 7012 s and 4006 s. Whole-case models for type (C1) of order 5, homology involutions and single elements of order 3 stay undecided after 900–1800 s.

### 8.2 PG(3, 13) and PG(3, 17)

**Computational result 8.3** (*solver result; certified in part*). No class with x = 52 in PG(3, 13), and no class with x = 85 in PG(3, 17), admits a collineation of order q.

By Theorems 1.1 and 4.5, such a collineation g has type (4), ℓ ∉ L after complementation, the q other lines through P₀ in π₀ lie in L, and up to duality (s_{P₀}, n_{π₀}) = (130, 104), respectively (204, 187); the case ℓ ∈ L does not arise, since q² + 1 − x (118, respectively 205) is not a multiple of q. The q² lines through P₀ outside π₀ form q orbits of ⟨g⟩, on which the normaliser of ⟨g⟩ acts as c ↦ µc + ν with µ a square. Fixing the set of class orbits among them determines χ on every line through P₀, hence p(P₀, π) and n_π for every plane π with P₀ ∈ π; where Proposition 3.3 is then tight, the pencil lines are homogeneous, and Lemma 3.2 with Proposition 2.2(b) fixes s and n on their other points and planes. For x = 52 all 13 such subproblems are infeasible within 5 s each. For x = 85, 97 of the 98 are infeasible within about 20 s each. The last is split further by the set of class orbits among the q² lines of π₀ not through P₀ (19448 choices). As in Computational result 8.2, the line sums and pencil identities on the lines through P₀ (whose planes all contain P₀) and on the lines of π₀ not through P₀ (whose points all lie in π₀) give the sum and the sum of squares of the unknown potentials on each such line; requiring them to be realisable eliminates all but 136 choices, and these are infeasible in about 12 s each. The same procedure finds the known classes with x = 10 in PG(3, 5).

**Computational result 8.4** (*solver result; certified in part*). Let g = exp(N) be of type (4) in PGL(4, 13) and T = {diag(1, λ, λ², λ³)} as in Remark 4.7. No class with x ∈ {52, 65} in PG(3, 13) admits ⟨g, s⟩ for an element s ∈ T of order 3, 4, 6 or 12; in particular none admits the stabiliser PGL(2, 13) of a twisted cubic.

Each of these eight models is infeasible within 35 s. For x = 65 with ⟨g⟩ alone the question is open: the checks used for Computational result 8.3 eliminate far fewer subproblems (507 of 1287 in orientation (169, 78), none of the 156 in (78, 169)), and the subproblems tried stay undecided after 120–150 s, also with Proposition 2.2(c),(d) added.

### 8.3 Checks

All identities of Proposition 2.2 and Lemma 3.2, and the inequality of Proposition 3.3, were checked exactly on classes of PG(3, 3) (x = 5) and PG(3, 5) (x = 10, 12, 13) and their complements; equality in Proposition 3.3 occurs exactly at homogeneous triples. These identity checks were repeated by an independent program written from the definitions on the five stored classes and two complements (Section 10.2). The remaining checks of this subsection — the symbolic algebra, the exhaustive searches for q ≤ 53, the q = 3, 4, 5, 7 system, and the CP-SAT consistency runs — are the records of the original search and were not re-run here (Section 10.4). The conditions used in the proofs of Theorems 4.3 and 4.5 were searched exhaustively for every prime q ≤ 53, with results agreeing with the theorems, and the 0/1 system (i)–(iii) in the proof of Theorem 5.4 was solved for q = 3, 4, 5, 7. Independently, CP-SAT models of classes invariant under a given element agree with every exclusion above in the cases run for q ∈ {3, 5, 7, 11} that terminated, and find classes with x = 13, 25 and 61 stabilised by an element of type (3, 1) in PG(3, 5), PG(3, 7) and PG(3, 11). In PG(3, 5), the elementary abelian group of order 25 of Siegel transformations of an elliptic quadric with a common singular point (all of type (3, 1), with a common flag) stabilises a class with x = 13 and none with x = 10 or 12, as Corollary 4.6 allows. The planar checks of Section 8.1 and the checks of Computational result 8.3 pass the trivial classes and the classes with x = 10 in PG(3, 5) admitting an element of type (4), and the models with Proposition 2.2(c),(d) added still find these classes.

## 9. Open problems

(1) Does any of the type-(4) values of Theorem 1.1(b) occur for q ≥ 13? A proof for x = 52 (q = 13) and x = 85 (q = 17), where Computational result 8.3 gives a negative answer, would already be of interest; x = 65 (q = 13) is open even computationally.

(2) For q = p^h with h ≥ 2, an element of order p is not regular on the points of a line; Lemma 3.2 only asks for constant potentials on the pencil, which need not hold, and the group argument of Remark 4.4 needs the subgroup of order q. Which single elements of order p can stabilise a non-trivial class?

(3) Homologies of prime order r < q − 1, biaxial involutions and homology involutions do stabilise non-trivial classes (for instance the Bruen–Drudge classes). Which parameters do they allow?

(4) For q = 9: type (C1) of order 5, homology involutions, biaxial involutions for x = 37, single elations and the other elements of order 3, and the Baer involution; and proofs, or certified computations, for the entries of Table 1 still marked ∗ (the biaxial involution at x = 36 is certified, Section 10).

## 10. Verification

### 10.1 Pinned revision and Lean battery

The Lean 4 development is at commit `db65001`, on Lean 4.25.0 with Mathlib v4.25.0 (`1ccd71f8`), in a
separate Lean project at a pinned toolchain. It has two files: `CLPG3Q/Potentials.lean` (1 991 lines; 70 lemmas and theorems — 64 under
`theorem`/`lemma` and 6 `@[simp]` lemmas — over two structures, `Proj3`, the finite incidence model of
PG(3, q), and `CLData`, a class with its weights and parameter, with 13 further definitions) and
`CLPG3Q/Model.lean` (137 lines: the concrete model `pg2 : Proj3 2` of PG(3, 2), 15 points, 35 lines and
15 planes as bit-mask tables with every field closed by `decide`; the empty class `pg2Empty : CLData
pg2`; the star class `pg2Star P0 : CLData pg2` of a point `P0` — the lines through `P0`, parameter
`x = 1`, weights the indicator of `P0`; and the five theorems `exists_proj3`, `exists_class`,
`pg2Star_x`, `pg2Star_line`, `exists_star_class`). The battery audits 75 statements (the 70
lemmas and theorems of `Potentials.lean` and the 5 theorems of `Model.lean`); `gate.sh` prints the number
of declarations in its REQUIRED list that it checked for standard axioms (20). `pg2Empty` and the star of
a point are the classes formalised on `pg2`; the star is a trivial class with `x = 1` and non-zero
characteristic function. Building that model exposed and repaired a defect of the incidence
field: `plane_convex`, first stated without a hypothesis `P ≠ Q`, is refutable
(`proj3_false : (S : Proj3 q) → False`, `records/proj3_vacuity.lean`), so `Proj3` was empty and every
conditional Lean statement of the earlier revisions was vacuously true; the field now carries `P ≠ Q`
(the five uses already had distinct points), and `pg2` shows the corrected structure is inhabited. The
verification battery was run on the pinned tree (report `records/battery_db65001/report.md`; layer 8:
`records/battery_db65001/summary.md` and `records/layer8_notes.md`):

| check | result |
|---|---|
| build (`lake build CLPG3Q`) | exit 0, 3 019 jobs |
| `gate.sh` | PASS (20 declarations of its REQUIRED list, standard axioms only — the REQUIRED list is separate from the 75 audited statements) |
| `tests/tamper.sh` | 6/6 planted defects rejected, tree restored |
| conclusion mutations | 149 of 153 rejected; 4 survivors, all benign: the two helper `q1ne` mutants (`((q : ℤ) + 1) ≠ 0` mutated to `≠ 1` and `+ 2`, both still true for q > 0, proofs compile) and two mutants of the new statements `pg2Star_x` and `pg2Star_line` that change the chosen point `0` to `1` (the statements remain true and their proofs compile) |
| contradiction probe | none detected (75 statements audited: 43 probed ok, 32 without hypotheses) |
| hypothesis ablation (layer 6) | 19 needed, 0 unused, 0 skipped, controls compile |
| unused-variable linter | 0 warnings (library and scratch) |
| satisfiability (layer 8) | run in full: 7 of 75 statements certified (the arithmetic lemmas `d4_dvd` and `d3_not_dvd_q1` with explicit natural-number witnesses, and the closed statements `exists_proj3`, `exists_class`, `pg2Star_x`, `pg2Star_line`, `exists_star_class`); 62 unresolved (51 hypothesis-free, 11 with hypotheses), 6 statement-invalid (harness-generated test statements, malformed for the declarations scoped by the section variable `(D : CLData S)`; not defects of the theorems). For each unresolved statement the search generates a closed existential statement — a witness for the integer parameters, or for the structure or class where one occurs (57 records cite `Inhabited (Proj3 …)`) — and proposes no witness term; unresolved is recorded, not a pass |
| bridge inventory (layer 9) | 30 notions, 7 with a defining or bridge lemma; 23 without: the 8 definitions of the abstract model named in the inventory (`Proj3`, `ptsOn`, `linesThrough`, `linesIn`, `planesThrough`, `flagLines`, `CLData`, `p`), and the 15 definitions of `Model.lean` (index types, mask tables, incidence tests, `pg2`, `pg2Empty`, `starChi`, `starW`, `pg2Star`) |

Axioms: every declaration depends only on `propext`, `Classical.choice`, `Quot.sound`; no `sorryAx`.
Layer 8 certified the two arithmetic lemmas and the five closed statements; the remaining
statements are recorded unresolved (not as a pass): the structure is now inhabited, but the witness
search produces a closed existential statement and proposes no witness term for it. The failure
reasons differ: for most statements the generated existential mentions the structure `Proj3 q`
(and its validation cites `Inhabited (Proj3 q)`), while a few (for instance `flag_ineq_core`,
`homog_core`) quantify only over integers and a hypothesis; in both cases no witness was found.
Layer 10 (definition bridges): no separate bridge module was written; the abstract model's fields are the
paper's notions. Of the 30 inventory entries 7 have a defining/bridge lemma (`s_eq`, `w_eq`, `k_spec`,
`t_spec`, `n_eq`, `pencil_identity`, `W_eq`); the other 23 are the 8 abstract-model definitions named
above and the 15 definitions of `Model.lean`. Layer 11 (anchors):
the declarations are cited with file anchors at the pinned tree, e.g. Lemma 2.1 at
`CLPG3Q/Potentials.lean:233`, the flag formula at `CLPG3Q/Potentials.lean:242`, Proposition 2.2(a) at
`CLPG3Q/Potentials.lean:714`, the pencil identity at `CLPG3Q/Potentials.lean:1425`, Proposition 3.3 at
`CLPG3Q/Potentials.lean:1536`, Lemma 5.1 at `CLPG3Q/Potentials.lean:1836`, Theorem 6.2's congruence at
`CLPG3Q/Potentials.lean:1962`. Layer 12 (review): the deposit's `REVIEW_TRIAGE.md` records the independent reviews and the disposition of every finding. Layer 13 (blind re-formalization): a 770-word extract of the prose of
Sections 2 and 3 (Lemma 2.1, Proposition 2.2, Lemma 3.2, Proposition 3.3; all Lean names removed) was given
to a model that wrote neither the proof nor a review; it returned 12 Lean statements, which type-check on
the pinned toolchain with `sorry` (12 warnings, 0 errors). All 12 have the same conclusions as the
corresponding declarations. The difference is structural: the blind structure takes k, t, n̂ as
unconstrained fields (the defining relations appear only in comments), so its statements of
Proposition 2.2(b)–(e) state the formulas the potentials must satisfy, not consequences of their
definitions; the Lean module defines k, t and proves the defining equations. The statements were
compared by inspection, not by a compiled equivalence. Limits: the blind
check covers Lemma 2.1, Proposition 2.2, Lemma 3.2 and Proposition 3.3 only, and the comparison is by
inspection, not a compiled second file; the interpretation gap is narrowed, not closed.

### 10.2 Fresh checks of the identities and of Section 7

`checks/fresh_ids.py`, written from the definitions with its own finite-field arithmetic and its own
point/line/plane enumeration (no kit module is imported), checked the five stored classes of the
certificate kit (PG(3, 3) x = 5; PG(3, 5) x = 10, 10 type (4), 12, 13) and two complements: every identity
of Lemma 2.1 and Proposition 2.2(a)–(e) holds on every flag; the pencil identity holds on every line;
Lemma 3.2 holds on every homogeneous line; both inequalities of Proposition 3.3 hold, and equality holds
exactly when a homogeneous line exists: 10 equality flags on the PG(3, 3) x = 5 class and on its complement, 96 on the PG(3, 5) x = 10 class and on the x = 10 type (4) class, 0 on x = 12, 26 on x = 13 and on its complement (matching homogeneous counts in each case; `records/fresh_ids_output.txt`). `checks/spotchecks.py` re-derives the type-(4) value lists for primes ≤ 53 (10, 16 at
q = 5; 52, 65, 105, 118 at q = 13; 85, 205 at q = 17; 261, 581 at q = 29; 533, 1149 at q = 41; none at
q = 7, 11, 19, 23, 31, 37, 43, 47, 53), the prime orders of PGL(4, 7) and PGL(4, 9), the Section 7.1
exclusions, the Section 7.2 order-41, order-5, biaxial-involution and order-13/7 case lists. The three
order-7 planar prechecks were re-run on cubes 0–149 only, for x = 36 and x = 37, and reproduce the shipped survivor
lists exactly (the elimination totals over all 9 438 are records of the original search); the q = 17 two-sided pencil precheck (one cube) reproduces 136 of 19 448 survivors with
the same prune counts (18 700 and 612).

### 10.3 Certificates

The certificate kit was run with RoundingSat and the VeriPB checker (version 2.0 proof format) on the
compute host. One format fix was needed: the kit's OPB header is the old format, while the current
RoundingSat requires `#variable= N #constraint= C #equal= E intsize= S` and counts each equality as two
inequalities; the runner rewrites the header to `#constraint= 2M` (M the number of equality lines),
verified on a small instance. Every verified instance has an OPB whose refutation was checked by VeriPB (`VERIFIED`);
instances not verified either timed out (`TIMEOUT`) or were not reached or untried, and are not certified.
The header text read by both programs is `* #variable= N #constraint= 2M #equal= 0 intsize= 64`, where M is
the number of equality lines and each equality is read as two inequalities. Table 2 gives the outcome;
per-instance sha256 of the OPB text and the outcome are in `records/cert_runs/<family>/receipt.tsv` (seven
families). For q = 17 only probes of single instances were run (`records/cert_runs/probes.log`: one
`q17_x85_1s` instance, TIMEOUT 90 s; one instance of `q17_x85_2s_solver`, UNSAT in 3 s, no certificate);
the kit's two second-stage q = 17 families — `q17_x85_2s` (the 19 448 choices of the split of cube 12)
and `q17_x85_2s_solver` (the 136 choices surviving the pencil checks) — were generated by the kit but
not run for certificates and are not rows of Table 2.

| family | claim | instances | verified UNSAT | not certified |
|---|---|---|---|---|
| `q9_biax_x36` | CR 8.1, biaxial involution x = 36 | 2 | 2 | 0 |
| `q9_ord13` | CR 8.1, order 13 | 4 | 0 | 4 (TIMEOUT 3 600 s) |
| `q9_c2_x37` | CR 8.1, order 5 type (C2), x = 37 | 1 | 0 | 1 (TIMEOUT 3 600 s) |
| `q13_x52` | CR 8.3, PG(3, 13), x = 52 | 13 | 4 | 8 TIMEOUT 180 s, 1 not reached |
| `q13_torus` | CR 8.4, PG(3, 13), torus | 8 | 3 | 5 not verified (run stopped) |
| `q9_ord7_x36` | CR 8.2, order 7, x = 36 | 9 438 (8 823 precheck-eliminated; 615 solver subproblems) | 40 | 10 timed out, 565 not run |
| `q9_ord7_x37` | CR 8.2, order 7, x = 37 | 9 438 (8 345 precheck-eliminated; 1 093 solver subproblems) | 28 | 8 timed out, 1 057 not run |
| `q17_x85_1s` | CR 8.3, PG(3, 17), x = 85 | 98 | 0 | 1 TIMEOUT 90 s, 97 untried |

Table 2: Certificate outcomes. Where a family is not fully verified, the computational result keeps the
label solver result in Table 3; the verified instances are certified refutations of their own subproblems.
The q = 17 row is the 98 one-sided instances only; the 136 second-stage instances of Computational
result 8.3 are not among them (they were not run for certificates), so that result rests on the solver
runs and on the pencil checks that reduce the 19 448 choices to the 136. A VeriPB check certifies an
encoded subproblem; it does not check that the encoding represents the geometry or that the enumerated
subproblems are exhaustive.

Accordingly: **the biaxial-involution part of Computational result 8.1 is certified** (2/2 instances:
two refutations checked by VeriPB, conditional on the encoding and on the orbit enumeration that leaves
these two configurations); the
order-13 and type-(C2) parts of 8.1, as well as Computational results 8.2, 8.3 and 8.4, remain solver
results (certified in part: the listed verified subproblems only). No claim of Section 8 is certified in
full except that one case of 8.1. A splitting experiment (a split on the first line-orbit variable of one
order-13 instance closed one half immediately; the other half stayed hard) and solver-option trials on one
order-7 instance did not change the picture: the non-immediate instances are hard for proof-logging
pseudo-Boolean search. Splitting is a sound case-split, but no split tree was completed.

### 10.4 Labels — Table 3

| result | label |
|---|---|
| Theorem 1.1(a),(b); 1.2(a),(b) | prose |
| Theorem 1.3(a) | Lean (the congruence `d4_dvd`: r divides x) + prose |
| Theorem 1.3(b) | prose (orbits); Lean auxiliary fact r ∤ q+1: `d3_not_dvd_q1` |
| Theorem 1.3(c), end | prose |
| Lemma 2.1; Proposition 2.2(a)–(e) | Lean (for classes given by the row-space characterisation [Pe91]) |
| Lemma 3.2 | Lean (the two equations); prose (sum-of-two-squares consequence) |
| Definition 3.1 | definition (inventory entry, not a claim) |
| Remark 2.3 | prose |
| Proposition 3.3 | Lean (both inequalities); prose (equality case) |
| Remark 3.4 | solver result |
| Lemma 3.5; Theorems 4.1–4.3, 4.5; Corollary 4.6; Remarks 4.4, 4.7 | prose |
| Lemma 5.1 | Lean |
| Theorem 5.2; Lemma 5.3; Theorem 5.4; Remark 5.5 | prose |
| Lemma 6.1; Theorems 6.4, 6.5; Corollary 6.6 | prose |
| Theorem 6.2 | Lean (the congruence `d4_dvd`: r divides x) + prose |
| Theorem 6.3 | prose (orbits, flag congruences); auxiliary fact r ∤ q+1: Lean `d3_not_dvd_q1`, not a statement of the theorem |
| Section 7.1 | prose (reproducing part of [B7a] by hand) |
| Section 7.2; Table 1 | prose + solver results as marked ([B-aff], CR 8.1, CR 8.2) |
| Computational result 8.1 | certified computation (biaxial part, 2/2, conditional on the encoding and the orbit enumeration); solver result (order 13, C2) |
| Computational results 8.2, 8.3, 8.4 | solver results (certified in part, Table 2) |
| Precheck eliminations of Computational results 8.2, 8.3 (8 823, 8 345; 18 700, 612) | checked computation (partial re-run: cubes 0–149, one q = 17 cube); record of the original search for the rest |
| Section 8.3 checks | checked computation (identities, re-run); record of the original search for the rest (not re-run) |
| `CLPG3Q/Model.lean`: `pg2`, `pg2Empty`, `pg2Star`; `exists_proj3`, `exists_class`, `pg2Star_x`, `pg2Star_line`, `exists_star_class` | Lean (concrete PG(3, 2) model, empty class and star class; the structures are inhabited, by an empty and by a non-empty class) |
| Section 9 open problems | open |

Table 3: Labels. What is not formalised: every statement quantifying over collineations or over an
arbitrary class of PG(3, q), the equality case of Proposition 3.3, and everything labelled solver result,
checked computation, prose or open. The Lean module is the arithmetic of an abstract incidence model, not
the geometry of PG(3, q). What was not re-run: the CP-SAT searches behind Section 8 (their logs are
shipped), the symbolic algebra checks of Section 8.3, the exhaustive searches of Theorems 4.3/4.5 beyond
the spot checks of Section 10.2.

## 11. Prior art

The prior-art gate was run on a frozen claim sheet of 44 rows before the formalisation and the fresh checks
were started. The sources searched on 20 December 2026 were: the arXiv API (`all:"Cameron-Liebler"`, 33
records, newest 2608.11993), the full text of Ihringer's survey [Ihr24] (searched by keyword: the only
"collineation" is a reference title, "stabilizer" occurs only for the prescribed groups of the known
constructions), arXiv abstracts 1803.10442, 1807.09118 and 1707.01878, OpenAlex (`Cameron-Liebler` in title
or abstract: 68 works, plus keyword searches for collineation, automorphism, stabilizer, involution,
unipotent, elation, homology and spread; no prior restriction theorem), the author's own Zenodo records [B7a], [B7c], [B9] and the manuscript [B-aff] (no persistent identifier), GitHub repository search (nine repositories, all of them the author's own
or one GAP enumeration program), Mathlib at the pinned toolchain (no occurrence of Cameron or Liebler) and a
general web search.

Verdicts: 34 rows `NONE-FOUND`, 8 `EXISTS-PARTIAL`, 2 `EXISTS-FULL`. The `EXISTS-FULL` rows are (i)
Remark 2.3, whose congruence is a weak form of the Gavrilyuk–Metsch modular equality [GM14], and (ii) the
PG(3, 7) hand restrictions of Section 7.1, which reproduce by hand the computer-assisted results of [B7a]
and use the x = 16 exclusion of [B7c]; both are presented as citations in the text and no priority is
claimed. The `EXISTS-PARTIAL` rows are the flag formula and the row-space characterisation [Pe91], the
affine analogues of Lemma 2.1, the pencil identity (its square-sum form is the pattern identity of
[GMP18, Proposition 2.2(d)], which the gate's arXiv query did not reach), the biaxial-homology congruence and Table 1 in
[B-aff], the order-13 agreement with [B9], the Drudge classification of PG(3, 3) [Dr99], and the
construction papers [BD99, CP19, FMX15, DDMR16, FMRXZ21], which prescribe stabilising groups rather than
restrict them.

What the paper may claim is therefore: as far as the sources searched show, the integer potentials k, t and the potential form of the pencil identity (Proposition 2.2) — Lemma 2.1 (the weights, the flag formula and the line sums) is the known starting point [Pe91, Dr99] and is not claimed as new, and the square-sum form of Proposition 2.2(e) is, in pattern variables, the identity of [GMP18, Proposition 2.2(d)] (not claimed as new; the potential form and the uses made of it are what was not found) — the homogeneous-line equations (Lemma 3.2), the
second-moment inequality (Proposition 3.3), the fixed-pencil lemma (Lemma 3.5), the collineation theorems
of Sections 4 and 6 (Theorems 4.1–4.3, 4.5, Corollary 4.6, Theorems 6.2–6.5, Corollary 6.6), the transversal
lemma (Lemma 5.1) and the full-homology argument (Lemma 5.3, Theorem 5.4) have no counterpart in the
literature found. On a fixed line ℓ, putting c = χ(ℓ), K = Σ_{P∈ℓ} k_P and T = Σ_{π⊃ℓ} t_π, one has Σ_{P,π}(p(P,π) − c)² = (q+1)(Σ k_P² + Σ t_π²) + 2KT − 2c(q+1)(K + T) + (q+1)²c², and K, T are fixed by Proposition 2.2(b); thus a line-pattern square-sum identity over the same flags and the pencil square-sum identity determine each other algebraically. The line-pattern square-sum identity is the identity of [GMP18, Proposition 2.2(d)]; the substitution from Proposition 2.2(b),(e) is reversible, so Proposition 2.2(e) is an equivalent potential formulation of that identity, with its own proof. We claim no priority over the identity, and no priority beyond the not-found statement for the applications (Lemma 3.2, Proposition 3.3) made of it.

Coverage limits: zbMATH, MathSciNet and Google Scholar were not queried; OpenAlex and arXiv stood in for
them, so a journal article without an arXiv or OpenAlex record could be missed. The arXiv API query
returned the 33 newest matching records only; an older record can be missed (the pattern identity of
[GMP18] was added after the gate and was not in its search record). Earlier scouts found no
Cameron–Liebler development in the AFP, HOL Light, Rocq, Mizar or Metamath libraries; they were not
re-crawled. GitHub code search was limited to public repositories and repository search to names. The
Diophantine conditions of Theorems 1.1(b) and 4.5 were searched by phrase only.

## 12. Acknowledgements and use of AI

A large-language-model AI assistant was used to write the Lean proofs and the Python
checking scripts, to run the prior-art searches, the numerical checks and the verification
battery, and to draft this paper. The research idea, the choice of problem and the
direction of the work were the author's, and the assistant worked under the author's
direction throughout. The author reviewed the paper, checked each numbered statement
against its informal counterpart by hand, and takes responsibility for all content. Every
formalised statement is checked by the Lean kernel; where a numbered result has no Lean
formalisation, the paper says so in its verification section.

## References

- J. Bald, *Cameron–Liebler line classes in PG(3, 7) at x = 18, 21, 24*, Zenodo, 2026, doi:10.5281/zenodo.24810796. [B7a]
- J. Bald, *Cameron–Liebler line classes of PG(n, 7) and PG(n, 8): exact certificates and a Lean 4 arithmetic core*, Zenodo, 2026, doi:10.5281/zenodo.25093408. [B7c]
- J. Bald, *Affine two-intersection sets and the q = 9 Cameron–Liebler classes in PG(n, 9), n ≥ 4: a machine-checked reduction*, Zenodo, 2026, doi:10.5281/zenodo.25171313. [B9]
- J. Bald, *Collineations of affine Cameron–Liebler line classes*, manuscript, 2026; no persistent identifier (cited for the affine exclusions of orders 7 and 13). [B-aff]
- J. D'haeseleer, J. Mannaert, L. Storme, A. Švob, *Cameron–Liebler line classes in AG(3, q)*, Finite Fields Appl. 67 (2020) 101706. [DMSS20]
- K. Drudge, *On a conjecture of Cameron and Liebler*, European J. Combin. 20 (1999) 263–269. [Dr99]
- A. A. Bruen, K. Drudge, *The construction of Cameron–Liebler line classes in PG(3, q)*, Finite Fields Appl. 5 (1999) 35–45. [BD99]
- P. J. Cameron, R. A. Liebler, *Tactical decompositions and orbits of projective groups*, Linear Algebra Appl. 46 (1982) 91–102. [CL82]
- A. Cossidente, F. Pavese, *Cameron–Liebler line classes of PG(3, q) admitting PGL(2, q)*, J. Combin. Theory Ser. A (2019); arXiv:1807.09118. [CP19]
- A. Cossidente, F. Pavese, *New Cameron–Liebler line classes with parameter (q² + 1)/2*, J. Algebraic Combin. (2018); arXiv:1707.01878. [CP18]
- J. De Beule, J. Demeyer, K. Metsch, M. Rodgers, *A new family of tight sets in Q⁺(5, q)*, Des. Codes Cryptogr. 78 (2016) 655–678. [DDMR16]
- T. Feng, K. Momihara, Q. Xiang, *Cameron–Liebler line classes with parameter x = (q² − 1)/2*, J. Combin. Theory Ser. A 133 (2015) 307–338. [FMX15]
- T. Feng, K. Momihara, M. Rodgers, Q. Xiang, H. Zou, *Cameron–Liebler line classes with parameter x = (q + 1)²/3*, Adv. Math. 385 (2021). [FMRXZ21]
- A. L. Gavrilyuk, I. Matkin, *Cameron–Liebler line classes in PG(3, 5)*, J. Combin. Des. 26 (2018); arXiv:1803.10442. [GM18]
- A. L. Gavrilyuk, I. Matkin, T. Penttila, *Derivation of Cameron–Liebler line classes*, Des. Codes Cryptogr. 86 (2018) 231–236; arXiv:1609.03774. [GMP18]
- A. L. Gavrilyuk, K. Metsch, *A modular equality for Cameron–Liebler line classes*, J. Combin. Theory Ser. A 127 (2014) 224–242. [GM14]
- F. Ihringer, *A survey of Cameron–Liebler sets and low degree Boolean functions in Grassmann graphs*, arXiv:2411.16288. [Ihr24]
- K. Metsch, *The non-existence of Cameron–Liebler line classes with parameter 2 < x ≤ q*, Bull. Lond. Math. Soc. 42 (2010) 991–996. [Me10]
- K. Metsch, *An improved bound on the existence of Cameron–Liebler line classes*, J. Combin. Theory Ser. A 121 (2014) 89–93. [Me14]
- T. Penttila, *Cameron–Liebler line classes in PG(3, q)*, Geom. Dedicata 37 (1991) 245–252. [Pe91]
- J. De Beule, J. Mannaert, *A modular equality for Cameron–Liebler line classes in projective and affine spaces of odd dimension*, Finite Fields Appl. (2022); arXiv:2110.09330. [BM22]
