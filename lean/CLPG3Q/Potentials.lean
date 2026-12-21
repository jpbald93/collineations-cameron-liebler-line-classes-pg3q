import Mathlib.Tactic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Card

/-!
# Potentials on a projective 3-space of order q

Abstract finite incidence model of PG(3,q) (points, lines, planes, incidence and counting axioms) and the
potential identities of Section 2 of the paper:
  * Lemma 2.1: the weights w_P, the flag formula and the line sums;
  * Proposition 2.2 (a)-(e): the integer potentials k_P, t_π and the pencil identity.

The model carries the standard projective-space incidence axioms as fields; nothing about a concrete
coordinate model of PG(3,q) is proved here.
-/

namespace CLPG3Q

open Finset

/-- A finite projective 3-space of order `q > 0` with its incidence and counting axioms. -/
structure Proj3 (q : ℕ) where
  hq : 0 < q
  Pt : Type
  Line : Type
  Plane : Type
  planeExists : Nonempty Plane
  ptFintype : Fintype Pt
  lineFintype : Fintype Line
  planeFintype : Fintype Plane
  ptDecEq : DecidableEq Pt
  lineDecEq : DecidableEq Line
  planeDecEq : DecidableEq Plane
  onLine : Pt → Line → Prop
  inPlane : Line → Plane → Prop
  ptInPlane : Pt → Plane → Prop
  onLineDec : DecidableRel onLine
  inPlaneDec : DecidableRel inPlane
  ptInPlaneDec : DecidableRel ptInPlane
  n_ptsOnLine : ∀ l, (univ.filter (fun P => onLine P l)).card = q + 1
  n_linesThrough : ∀ P, (univ.filter (fun l => onLine P l)).card = q * q + q + 1
  n_linesIn : ∀ h, (univ.filter (fun l => inPlane l h)).card = q * q + q + 1
  n_ptsInPlane : ∀ h, (univ.filter (fun P => ptInPlane P h)).card = q * q + q + 1
  n_planesThrough : ∀ l, (univ.filter (fun h => inPlane l h)).card = q + 1
  n_planesOf : ∀ P, (univ.filter (fun h => ptInPlane P h)).card = q * q + q + 1
  line_le_plane : ∀ l h P, inPlane l h → onLine P l → ptInPlane P h
  line_meets_plane : ∀ l h, ∃ P, onLine P l ∧ ptInPlane P h
  plane_convex : ∀ h l P Q, P ≠ Q → ptInPlane P h → ptInPlane Q h → onLine P l → onLine Q l → inPlane l h
  unique_line : ∀ P Q, P ≠ Q → ∃! l, onLine P l ∧ onLine Q l
  unique_plane : ∀ l P, ¬ onLine P l → ∃! h, inPlane l h ∧ ptInPlane P h
  planes_meet : ∀ h h', h ≠ h' → ∃! l, inPlane l h ∧ inPlane l h'
  lines_in_plane_meet : ∀ l m h, inPlane l h → inPlane m h → l ≠ m → ∃! P, onLine P l ∧ onLine P m
  lines_through_pt_meet : ∀ P l m, onLine P l → onLine P m → l ≠ m →
      ∀ Q, onLine Q l → onLine Q m → Q = P
  linesInPlaneThroughPt : ∀ h P, ptInPlane P h →
      (univ.filter (fun l => inPlane l h ∧ onLine P l)).card = q + 1

attribute [instance] Proj3.ptFintype Proj3.lineFintype Proj3.planeFintype
attribute [instance] Proj3.ptDecEq Proj3.lineDecEq Proj3.planeDecEq
attribute [instance] Proj3.onLineDec Proj3.inPlaneDec Proj3.ptInPlaneDec

namespace Proj3

variable {q : ℕ} (S : Proj3 q)

/-- The points of a line. -/
def ptsOn (l : S.Line) : Finset S.Pt := univ.filter (fun P => S.onLine P l)
/-- The lines through a point. -/
def linesThrough (P : S.Pt) : Finset S.Line := univ.filter (fun l => S.onLine P l)
/-- The lines in a plane. -/
def linesIn (h : S.Plane) : Finset S.Line := univ.filter (fun l => S.inPlane l h)
/-- The points of a plane. -/
def ptsIn (h : S.Plane) : Finset S.Pt := univ.filter (fun P => S.ptInPlane P h)
/-- The planes through a line. -/
def planesThrough (l : S.Line) : Finset S.Plane := univ.filter (fun h => S.inPlane l h)
/-- The lines through a point in a plane (the pencil of the flag). -/
def flagLines (P : S.Pt) (h : S.Plane) : Finset S.Line :=
  univ.filter (fun l => S.onLine P l ∧ S.inPlane l h)

@[simp] lemma mem_ptsOn {l : S.Line} {P : S.Pt} : P ∈ S.ptsOn l ↔ S.onLine P l := by
  simp [ptsOn]
@[simp] lemma mem_linesThrough {P : S.Pt} {l : S.Line} : l ∈ S.linesThrough P ↔ S.onLine P l := by
  simp [linesThrough]
@[simp] lemma mem_linesIn {l : S.Line} {h : S.Plane} : l ∈ S.linesIn h ↔ S.inPlane l h := by
  simp [linesIn]
@[simp] lemma mem_ptsIn {h : S.Plane} {P : S.Pt} : P ∈ S.ptsIn h ↔ S.ptInPlane P h := by
  simp [ptsIn]
@[simp] lemma mem_planesThrough {l : S.Line} {h : S.Plane} : h ∈ S.planesThrough l ↔ S.inPlane l h := by
  simp [planesThrough]
@[simp] lemma mem_flagLines {P : S.Pt} {h : S.Plane} {l : S.Line} :
    l ∈ S.flagLines P h ↔ S.onLine P l ∧ S.inPlane l h := by
  simp [flagLines]

lemma card_ptsOn (l : S.Line) : (S.ptsOn l).card = q + 1 := S.n_ptsOnLine l
lemma card_linesThrough (P : S.Pt) : (S.linesThrough P).card = q * q + q + 1 := S.n_linesThrough P
lemma card_linesIn (h : S.Plane) : (S.linesIn h).card = q * q + q + 1 := S.n_linesIn h
lemma card_ptsIn (h : S.Plane) : (S.ptsIn h).card = q * q + q + 1 := S.n_ptsInPlane h
lemma card_planesThrough (l : S.Line) : (S.planesThrough l).card = q + 1 := S.n_planesThrough l
lemma card_planesOf (P : S.Pt) :
    (univ.filter (fun h : S.Plane => S.ptInPlane P h)).card = q * q + q + 1 := S.n_planesOf P
lemma card_flagLines {h : S.Plane} {P : S.Pt} (hP : S.ptInPlane P h) :
    (S.flagLines P h).card = q + 1 := by
  simpa [flagLines, and_comm] using S.linesInPlaneThroughPt h P hP
lemma card_flagLines' (h : S.Plane) (P : S.Pt) (hP : S.ptInPlane P h) :
    (S.flagLines P h).card = q + 1 := card_flagLines (S := S) hP

/-- The number of lines through `P` containing `Q`, as a cardinality. -/
lemma card_lines_through_both (P Q : S.Pt) :
    ((S.linesThrough P).filter (fun l => S.onLine Q l)).card =
      if Q = P then q * q + q + 1 else 1 := by
  by_cases hQ : Q = P
  · subst hQ
    have hf : (S.linesThrough Q).filter (fun l => S.onLine Q l) = S.linesThrough Q := by
      ext m; simp
    rw [hf, if_pos rfl, S.card_linesThrough]
  · rw [if_neg hQ]
    obtain ⟨m0, hm0, huniq⟩ := S.unique_line P Q (Ne.symm hQ)
    have hf : (S.linesThrough P).filter (fun l => S.onLine Q l) = {m0} := by
      ext m
      simp only [Finset.mem_filter, mem_linesThrough, Finset.mem_singleton]
      constructor
      · rintro ⟨h1, h2⟩
        exact huniq m ⟨h1, h2⟩
      · intro hm; subst hm; exact hm0
    rw [hf, Finset.card_singleton]

/-- Swap the double sum over the lines of a set and their points. -/
lemma sum_lines_pts (A : Finset S.Line) (f : S.Pt → ℚ) :
    (∑ l ∈ A, ∑ Q ∈ S.ptsOn l, f Q) = ∑ Q, ((A.filter (fun l => S.onLine Q l)).card : ℚ) * f Q := by
  have h1 : ∀ l ∈ A, (∑ Q ∈ S.ptsOn l, f Q) = ∑ Q : S.Pt, if S.onLine Q l then f Q else 0 := by
    intro l _
    have : (∑ Q ∈ S.ptsOn l, f Q) = ∑ Q ∈ (univ : Finset S.Pt), (if S.onLine Q l then f Q else 0) := by
      rw [ptsOn, Finset.sum_filter]
    simpa using this
  rw [Finset.sum_congr rfl h1]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl ?_
  intro Q _
  have h2 : (∑ l ∈ A, if S.onLine Q l then f Q else 0) =
      ∑ l ∈ A.filter (fun l => S.onLine Q l), f Q := by
    rw [Finset.sum_filter]
  rw [h2, Finset.sum_const, nsmul_eq_mul]

/-- The integer counts of the class: lines through a point, in a plane, through a point in a plane. -/
structure CLData (S : Proj3 q) where
  chi : S.Line → ℤ
  x : ℤ
  w : S.Pt → ℚ
  chi01 : ∀ l, chi l = 0 ∨ chi l = 1
  rowspace : ∀ l, (chi l : ℚ) = ∑ P ∈ S.ptsOn l, w P
  size : (∑ l, chi l) = x * ((q : ℤ) ^ 2 + q + 1)

namespace CLData

variable {S} (D : CLData S)

/-- `s_P`: the number of class lines through `P`. -/
def s (P : S.Pt) : ℤ := ∑ l ∈ S.linesThrough P, D.chi l
/-- `n_π`: the number of class lines in `π`. -/
def n (h : S.Plane) : ℤ := ∑ l ∈ S.linesIn h, D.chi l
/-- `p(P,π)`: the number of class lines through `P` in `π`. -/
def p (P : S.Pt) (h : S.Plane) : ℤ := ∑ l ∈ S.flagLines P h, D.chi l
/-- `W = Σ_P w_P`. -/
def W : ℚ := ∑ P, D.w P

lemma sum_chi_cast_linesThrough (P : S.Pt) :
    ((D.s P : ℚ)) = ∑ m ∈ S.linesThrough P, ∑ Q ∈ S.ptsOn m, D.w Q := by
  simp only [s, Int.cast_sum]
  refine Finset.sum_congr rfl ?_
  intro m _
  exact D.rowspace m

/-- The double count `s_P = q(q+1) w_P + W`. -/
lemma s_eq (P : S.Pt) : (D.s P : ℚ) = (q : ℚ) * (q + 1) * D.w P + D.W := by
  rw [D.sum_chi_cast_linesThrough]
  rw [S.sum_lines_pts]
  have hcard : ∀ Q : S.Pt, (((S.linesThrough P).filter (fun m => S.onLine Q m)).card : ℚ) * D.w Q
      = (if Q = P then ((q : ℚ) * q + q + 1) else 1) * D.w Q := by
    intro Q
    rw [S.card_lines_through_both P Q]
    split_ifs <;> simp
  rw [Finset.sum_congr rfl (fun Q _ => hcard Q)]
  -- split off Q = P
  have hsplit := Finset.add_sum_erase (univ : Finset S.Pt)
    (fun Q => (if Q = P then ((q : ℚ) * q + q + 1) else 1) * D.w Q) (Finset.mem_univ P)
  rw [← hsplit]
  dsimp only
  rw [if_pos rfl]
  have hrest : (∑ Q ∈ (univ : Finset S.Pt).erase P,
      (if Q = P then ((q : ℚ) * q + q + 1) else 1) * D.w Q) =
      ∑ Q ∈ (univ : Finset S.Pt).erase P, D.w Q := by
    refine Finset.sum_congr rfl ?_
    intro Q hQ
    rw [if_neg (Finset.mem_erase.mp hQ).1, one_mul]
  rw [hrest]
  have herase : (∑ Q ∈ (univ : Finset S.Pt).erase P, D.w Q) = D.W - D.w P := by
    have h2 := Finset.add_sum_erase (univ : Finset S.Pt) D.w (Finset.mem_univ P)
    have hW : D.W = D.w P + ∑ Q ∈ (univ : Finset S.Pt).erase P, D.w Q := h2.symm
    rw [hW]; ring
  rw [herase]
  ring

/-- `W = x`. -/
lemma W_eq : D.W = (D.x : ℚ) := by
  have h1 : (∑ l, (D.chi l : ℚ)) = ∑ l : S.Line, ∑ P ∈ S.ptsOn l, D.w P := by
    refine Finset.sum_congr rfl (fun l _ => D.rowspace l)
  have h2 : (∑ l : S.Line, ∑ P ∈ S.ptsOn l, D.w P) =
      ∑ P : S.Pt, (((S.linesThrough P).card : ℚ)) * D.w P := by
    have h := S.sum_lines_pts (univ : Finset S.Line) (fun P => D.w P)
    have hl : ∀ P : S.Pt, ((univ : Finset S.Line).filter (fun l => S.onLine P l)) = S.linesThrough P :=
      fun _ => rfl
    simpa [hl] using h
  have h3 : (∑ P : S.Pt, (((S.linesThrough P).card : ℚ)) * D.w P) =
      ((q : ℚ) * q + q + 1) * D.W := by
    have hc : ∀ P : S.Pt, (((S.linesThrough P).card : ℚ)) = (q : ℚ) * q + q + 1 := by
      intro P; rw [S.card_linesThrough]; push_cast; ring
    simp_rw [hc]
    rw [show D.W = ∑ P, D.w P from rfl, Finset.mul_sum]
  have hsize : (∑ l, (D.chi l : ℚ)) = (D.x : ℚ) * ((q : ℚ) * q + q + 1) := by
    have hz := congrArg (fun z : ℤ => (z : ℚ)) D.size
    push_cast at hz
    ring_nf at hz ⊢
    exact hz
  have hN : ((q : ℚ) * q + q + 1) ≠ 0 := by
    have hq : (0 : ℚ) < q := by exact_mod_cast S.hq
    positivity
  have heq : ((q : ℚ) * q + q + 1) * D.W = (D.x : ℚ) * ((q : ℚ) * q + q + 1) := by
    rw [← h3, ← h2, ← h1, hsize]
  rw [mul_comm (D.x : ℚ) ((q : ℚ) * q + q + 1)] at heq
  exact mul_left_cancel₀ hN heq

/-- `w_P = (s_P - x)/(q(q+1))`. -/
lemma w_eq (P : S.Pt) : D.w P = ((D.s P : ℚ) - D.x) / ((q : ℚ) * (q + 1)) := by
  have hs := D.s_eq P
  rw [D.W_eq] at hs
  have hq : (0 : ℚ) < q := by exact_mod_cast S.hq
  have hden : (q : ℚ) * (q + 1) ≠ 0 := by positivity
  field_simp [hden]
  linarith

/-- `p(P,π) = (s_P + n_π - x)/(q+1)` for a flag. -/
lemma flag_formula {P : S.Pt} {h : S.Plane} (hP : S.ptInPlane P h) :
    (q + 1 : ℚ) * D.p P h = (D.s P : ℚ) + (D.n h : ℚ) - D.x := by
  -- p(P,h) = q w_P + sum_{Q in h} w_Q
  have hp : (D.p P h : ℚ) = (q : ℚ) * D.w P + ∑ Q ∈ S.ptsIn h, D.w Q := by
    have hmain : (D.p P h : ℚ) = ∑ l ∈ S.flagLines P h, ∑ Q ∈ S.ptsOn l, D.w Q := by
      simp only [p, Int.cast_sum]
      refine Finset.sum_congr rfl ?_
      intro l _
      exact D.rowspace l
    rw [hmain]
    rw [S.sum_lines_pts]
    -- count lines of the pencil through Q
    have hcard : ∀ Q : S.Pt,
        ((((S.flagLines P h).filter (fun l => S.onLine Q l)).card : ℚ)) * D.w Q =
          (if Q = P then (q : ℚ) + 1 else if S.ptInPlane Q h then 1 else 0) * D.w Q := by
      intro Q
      by_cases hQP : Q = P
      · subst hQP
        have hf : (S.flagLines Q h).filter (fun l => S.onLine Q l) = S.flagLines Q h := by
          ext m; simp only [Finset.mem_filter, mem_flagLines]; tauto
        rw [hf, if_pos rfl, S.card_flagLines' h Q hP]; push_cast; ring
      · rw [if_neg hQP]
        by_cases hQh : S.ptInPlane Q h
        · rw [if_pos hQh]
          obtain ⟨m0, hm0, huniq⟩ := S.unique_line P Q (Ne.symm hQP)
          have hm0in : S.inPlane m0 h := S.plane_convex h m0 P Q (Ne.symm hQP) hP hQh hm0.1 hm0.2
          have hf : ((S.flagLines P h).filter (fun l => S.onLine Q l)) = {m0} := by
            ext m
            simp only [Finset.mem_filter, mem_flagLines, Finset.mem_singleton]
            constructor
            · rintro ⟨⟨h1, _⟩, h2⟩
              exact huniq m ⟨h1, h2⟩
            · intro hm; subst hm; exact ⟨⟨hm0.1, hm0in⟩, hm0.2⟩
          rw [hf, Finset.card_singleton]; simp
        · rw [if_neg hQh]
          have hf : ((S.flagLines P h).filter (fun l => S.onLine Q l)) = ∅ := by
            ext m
            simp only [Finset.mem_filter, mem_flagLines, Finset.notMem_empty, iff_false, not_and]
            intro hm hmQ
            exact hQh (S.line_le_plane m h Q hm.2 hmQ)
          rw [hf, Finset.card_empty]; simp
    rw [Finset.sum_congr rfl (fun Q _ => hcard Q)]
    have hsplit := Finset.add_sum_erase (univ : Finset S.Pt)
      (fun Q => (if Q = P then (q : ℚ) + 1 else if S.ptInPlane Q h then 1 else 0) * D.w Q)
      (Finset.mem_univ P)
    rw [← hsplit]
    dsimp only
    rw [if_pos rfl]
    have hrest : (∑ Q ∈ (univ : Finset S.Pt).erase P,
        (if Q = P then (q : ℚ) + 1 else if S.ptInPlane Q h then 1 else 0) * D.w Q) =
        ∑ Q ∈ S.ptsIn h, D.w Q - D.w P := by
      have hA : (∑ Q ∈ (univ : Finset S.Pt).erase P,
          (if Q = P then (q : ℚ) + 1 else if S.ptInPlane Q h then 1 else 0) * D.w Q) =
          ∑ Q ∈ (univ : Finset S.Pt).erase P, if S.ptInPlane Q h then D.w Q else 0 := by
        refine Finset.sum_congr rfl ?_
        intro Q hQ
        rw [if_neg (Finset.mem_erase.mp hQ).1]
        split_ifs <;> simp
      rw [hA]
      have hB : (∑ Q ∈ (univ : Finset S.Pt).erase P, if S.ptInPlane Q h then D.w Q else 0) =
          ∑ Q ∈ ((univ : Finset S.Pt).erase P).filter (fun Q => S.ptInPlane Q h), D.w Q := by
        rw [Finset.sum_filter]
      rw [hB]
      have hmemP : P ∈ ((univ : Finset S.Pt).filter (fun Q => S.ptInPlane Q h)) := by
        simp [hP]
      have hset : ((univ : Finset S.Pt).erase P).filter (fun Q => S.ptInPlane Q h) =
          (S.ptsIn h).erase P := by
        ext Q
        simp only [Finset.mem_filter, Finset.mem_erase, Finset.mem_univ, and_true, true_and, ptsIn]
      rw [hset]
      have hfin := Finset.add_sum_erase (S.ptsIn h) D.w hmemP
      linarith
    rw [hrest]
    ring
  -- n_π = (q+1) Σ_{Q∈π} w_Q
  have hn : (D.n h : ℚ) = (q + 1 : ℚ) * ∑ Q ∈ S.ptsIn h, D.w Q := by
    have hmain : (D.n h : ℚ) = ∑ l ∈ S.linesIn h, ∑ Q ∈ S.ptsOn l, D.w Q := by
      simp only [n, Int.cast_sum]
      refine Finset.sum_congr rfl ?_
      intro l _
      exact D.rowspace l
    rw [hmain, S.sum_lines_pts]
    have hcard : ∀ Q : S.Pt,
        ((((S.linesIn h).filter (fun l => S.onLine Q l)).card : ℚ)) * D.w Q =
          (if S.ptInPlane Q h then (q : ℚ) + 1 else 0) * D.w Q := by
      intro Q
      by_cases hQh : S.ptInPlane Q h
      · rw [if_pos hQh]
        have hf : (S.linesIn h).filter (fun l => S.onLine Q l) =
            univ.filter (fun l => S.inPlane l h ∧ S.onLine Q l) := by
          ext l; simp [and_comm]
        rw [hf, S.linesInPlaneThroughPt h Q hQh]; push_cast; ring
      · rw [if_neg hQh]
        have hf : (S.linesIn h).filter (fun l => S.onLine Q l) = ∅ := by
          ext l
          simp only [Finset.mem_filter, mem_linesIn, Finset.notMem_empty, iff_false, not_and]
          intro hl hQl
          exact hQh (S.line_le_plane l h Q hl hQl)
        rw [hf, Finset.card_empty]; simp
    rw [Finset.sum_congr rfl (fun Q _ => hcard Q)]
    have h1 : (∑ Q : S.Pt, (if S.ptInPlane Q h then (q : ℚ) + 1 else 0) * D.w Q) =
        (q + 1 : ℚ) * ∑ Q ∈ S.ptsIn h, D.w Q := by
      have h2 : (∑ Q : S.Pt, (if S.ptInPlane Q h then (q : ℚ) + 1 else 0) * D.w Q) =
          ∑ Q ∈ S.ptsIn h, ((q : ℚ) + 1) * D.w Q := by
        have hstep : (∑ Q : S.Pt, (if S.ptInPlane Q h then (q : ℚ) + 1 else 0) * D.w Q) =
            ∑ Q : S.Pt, if S.ptInPlane Q h then ((q : ℚ) + 1) * D.w Q else 0 := by
          refine Finset.sum_congr rfl ?_
          intro Q _
          split_ifs <;> ring
        rw [hstep, ← Finset.sum_filter (s := (univ : Finset S.Pt)) (p := fun Q => S.ptInPlane Q h)
          (f := fun Q => ((q : ℚ) + 1) * D.w Q)]
        rfl
      rw [h2]
      have h3 : (∑ Q ∈ S.ptsIn h, ((q : ℚ) + 1) * D.w Q) =
          ((q : ℚ) + 1) * ∑ Q ∈ S.ptsIn h, D.w Q := by
        rw [Finset.mul_sum]
      rw [h3]
    rw [h1]
  rw [hp, hn, D.w_eq P]
  have hq : (0 : ℚ) < q := by exact_mod_cast S.hq
  have hq1 : ((q : ℚ) + 1) ≠ 0 := by positivity
  have hq0 : (q : ℚ) ≠ 0 := by positivity
  field_simp
  ring

/-- Lemma 2.1: `Σ_{P∈ℓ} s_P = (q+1)(x + q χ(ℓ))`. -/
lemma sum_s_ptsOn (l : S.Line) :
    (∑ P ∈ S.ptsOn l, (D.s P : ℚ)) = (q + 1) * ((D.x : ℚ) + q * D.chi l) := by
  have hrow : ∀ P ∈ S.ptsOn l, (D.s P : ℚ) = (q : ℚ) * (q + 1) * D.w P + D.x := by
    intro P _
    have hs := D.s_eq P
    rw [D.W_eq] at hs
    exact hs
  rw [Finset.sum_congr rfl hrow]
  rw [Finset.sum_add_distrib]
  have h1 : (∑ P ∈ S.ptsOn l, (q : ℚ) * (q + 1) * D.w P) =
      (q : ℚ) * (q + 1) * ∑ P ∈ S.ptsOn l, D.w P := by
    rw [Finset.mul_sum]
  rw [h1]
  have hchi : (∑ P ∈ S.ptsOn l, D.w P) = (D.chi l : ℚ) := (D.rowspace l).symm
  rw [hchi]
  have hcardl : ((S.ptsOn l).card : ℚ) = (q : ℚ) + 1 := by rw [S.card_ptsOn]; push_cast; ring
  rw [Finset.sum_const, nsmul_eq_mul, hcardl]
  ring

end CLData

end Proj3

end CLPG3Q

namespace CLPG3Q.Proj3

lemma q1ne {q : ℕ} (S : Proj3 q) : ((q : ℤ) + 1) ≠ 0 := by
  have hq : 0 < (q : ℤ) := by exact_mod_cast S.hq
  omega

end CLPG3Q.Proj3

namespace CLPG3Q.Proj3.CLData

open Finset

variable {q : ℕ} {S : Proj3 q} (D : CLData S)

/-- `n_π = (q+1) Σ_{P∈π} w_P`. -/
lemma n_eq (h : S.Plane) : (D.n h : ℚ) = (q + 1 : ℚ) * ∑ Q ∈ S.ptsIn h, D.w Q := by
  have hmain : (D.n h : ℚ) = ∑ l ∈ S.linesIn h, ∑ Q ∈ S.ptsOn l, D.w Q := by
    simp only [n, Int.cast_sum]
    refine Finset.sum_congr rfl ?_
    intro l _
    exact D.rowspace l
  rw [hmain, S.sum_lines_pts]
  have hcard : ∀ Q : S.Pt,
      ((((S.linesIn h).filter (fun l => S.onLine Q l)).card : ℚ)) * D.w Q =
        (if S.ptInPlane Q h then (q : ℚ) + 1 else 0) * D.w Q := by
    intro Q
    by_cases hQh : S.ptInPlane Q h
    · rw [if_pos hQh]
      have hf : (S.linesIn h).filter (fun l => S.onLine Q l) =
          univ.filter (fun l => S.inPlane l h ∧ S.onLine Q l) := by
        ext l; simp [and_comm]
      rw [hf, S.linesInPlaneThroughPt h Q hQh]; push_cast; ring
    · rw [if_neg hQh]
      have hf : (S.linesIn h).filter (fun l => S.onLine Q l) = ∅ := by
        ext l
        simp only [Finset.mem_filter, mem_linesIn, Finset.notMem_empty, iff_false, not_and]
        intro hl hQl
        exact hQh (S.line_le_plane l h Q hl hQl)
      rw [hf, Finset.card_empty]; simp
  rw [Finset.sum_congr rfl (fun Q _ => hcard Q)]
  have hstep : (∑ Q : S.Pt, (if S.ptInPlane Q h then (q : ℚ) + 1 else 0) * D.w Q) =
      ∑ Q : S.Pt, if S.ptInPlane Q h then ((q : ℚ) + 1) * D.w Q else 0 := by
    refine Finset.sum_congr rfl ?_
    intro Q _
    split_ifs <;> ring
  rw [hstep, ← Finset.sum_filter (s := (univ : Finset S.Pt)) (p := fun Q => S.ptInPlane Q h)
    (f := fun Q => ((q : ℚ) + 1) * D.w Q)]
  rw [Finset.mul_sum]
  simp only [Proj3.ptsIn]

/-- `Σ_{P∈π} w_P = n_π/(q+1)`. -/
lemma w_plane_sum (h : S.Plane) :
    (∑ P ∈ S.ptsIn h, D.w P) = (D.n h : ℚ) / (q + 1) := by
  have hq : (0 : ℚ) < q := by exact_mod_cast S.hq
  have hq1 : ((q : ℚ) + 1) ≠ 0 := by positivity
  have h := D.n_eq h
  field_simp
  linarith

/-- `Σ_{P∈π} s_P = q n_π + N_0 x`. -/
lemma sum_s_ptsIn (h : S.Plane) :
    (∑ P ∈ S.ptsIn h, (D.s P : ℚ)) = (q : ℚ) * D.n h + ((q : ℚ) ^ 2 + q + 1) * D.x := by
  have hrow : ∀ P ∈ S.ptsIn h, (D.s P : ℚ) = (q : ℚ) * (q + 1) * D.w P + D.x := by
    intro P _
    have := D.s_eq P
    rw [D.W_eq] at this
    exact this
  rw [Finset.sum_congr rfl hrow]
  rw [Finset.sum_add_distrib]
  have h1 : (∑ P ∈ S.ptsIn h, (q : ℚ) * (q + 1) * D.w P) =
      (q : ℚ) * (q + 1) * ∑ P ∈ S.ptsIn h, D.w P := by
    rw [Finset.mul_sum]
  rw [h1, D.w_plane_sum]
  have hcard : ((S.ptsIn h).card : ℚ) = (q : ℚ) ^ 2 + q + 1 := by
    rw [S.card_ptsIn]; push_cast; ring
  rw [Finset.sum_const, nsmul_eq_mul, hcard]
  have hq : (q : ℚ) * (q + 1) ≠ 0 := by
    have : (0 : ℚ) < q := by exact_mod_cast S.hq
    positivity
  field_simp

/-- The number of planes containing two distinct points is `q+1`. -/
lemma card_planes_both (P Q : S.Pt) (hPQ : P ≠ Q) :
    (univ.filter (fun h : S.Plane => S.ptInPlane P h ∧ S.ptInPlane Q h)).card = q + 1 := by
  obtain ⟨l0, hl0, huniq⟩ := S.unique_line P Q hPQ
  have hset : (univ.filter (fun h : S.Plane => S.ptInPlane P h ∧ S.ptInPlane Q h)).card =
      (S.planesThrough l0).card := by
    congr 1
    ext h
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, mem_planesThrough]
    constructor
    · rintro ⟨h1, h2⟩
      exact S.plane_convex h l0 P Q hPQ h1 h2 hl0.1 hl0.2
    · intro hh
      exact ⟨S.line_le_plane l0 h P hh hl0.1, S.line_le_plane l0 h Q hh hl0.2⟩
  rw [hset, S.card_planesThrough]

/-- `Σ_{π∋P} n_π = q s_P + N_0 x` (as a conditional sum). -/
lemma sum_n_planesOf (P : S.Pt) :
    (∑ h : S.Plane, if S.ptInPlane P h then (D.n h : ℚ) else 0) =
      (q : ℚ) * D.s P + ((q : ℚ) ^ 2 + q + 1) * D.x := by
  have hstep : (∑ h : S.Plane, if S.ptInPlane P h then (D.n h : ℚ) else 0) =
      ∑ h ∈ univ.filter (fun h : S.Plane => S.ptInPlane P h), (D.n h : ℚ) := by
    rw [Finset.sum_filter]
  rw [hstep]
  simp_rw [D.n_eq]
  -- swap: sum over planes h through P, then over Q in h
  have hswap : (∑ h ∈ univ.filter (fun h : S.Plane => S.ptInPlane P h),
        (q + 1 : ℚ) * ∑ Q ∈ S.ptsIn h, D.w Q) =
      (q + 1 : ℚ) * ∑ Q : S.Pt,
        ((univ.filter (fun h : S.Plane => S.ptInPlane P h ∧ S.ptInPlane Q h)).card : ℚ) * D.w Q := by
    rw [Finset.mul_sum]
    have hA : ∀ h ∈ univ.filter (fun h : S.Plane => S.ptInPlane P h),
        (q + 1 : ℚ) * ∑ Q ∈ S.ptsIn h, D.w Q =
          ∑ Q : S.Pt, if S.ptInPlane Q h then ((q : ℚ) + 1) * D.w Q else 0 := by
      intro h _
      rw [Finset.mul_sum]
      have h2 : (∑ Q ∈ S.ptsIn h, ((q : ℚ) + 1) * D.w Q) =
          ∑ Q : S.Pt, if S.ptInPlane Q h then ((q : ℚ) + 1) * D.w Q else 0 := by
        rw [← Finset.sum_filter]
        rfl
      exact h2
    rw [Finset.sum_congr rfl hA]
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl ?_
    intro Q _
    have h3 : (∑ h ∈ univ.filter (fun h : S.Plane => S.ptInPlane P h),
        (if S.ptInPlane Q h then ((q : ℚ) + 1) * D.w Q else 0)) =
        ∑ h ∈ univ.filter (fun h : S.Plane => S.ptInPlane P h ∧ S.ptInPlane Q h),
          ((q : ℚ) + 1) * D.w Q := by
      have hL : (∑ h ∈ univ.filter (fun h : S.Plane => S.ptInPlane P h),
            (if S.ptInPlane Q h then ((q : ℚ) + 1) * D.w Q else 0)) =
          ∑ h ∈ (univ : Finset S.Plane),
            (if S.ptInPlane P h then (if S.ptInPlane Q h then ((q : ℚ) + 1) * D.w Q else 0) else 0) := by
        rw [Finset.sum_filter]
      have hstep2 : (∑ h ∈ (univ : Finset S.Plane),
            (if S.ptInPlane P h then (if S.ptInPlane Q h then ((q : ℚ) + 1) * D.w Q else 0) else 0)) =
          ∑ h ∈ (univ : Finset S.Plane),
            if S.ptInPlane P h ∧ S.ptInPlane Q h then ((q : ℚ) + 1) * D.w Q else 0 := by
        refine Finset.sum_congr rfl ?_
        intro h _
        by_cases h1 : S.ptInPlane P h <;> by_cases h2 : S.ptInPlane Q h <;> simp [h1, h2]
      rw [hL, hstep2, ← Finset.sum_filter (s := (univ : Finset S.Plane))
        (p := fun h => S.ptInPlane P h ∧ S.ptInPlane Q h)
        (f := fun h => ((q : ℚ) + 1) * D.w Q)]
    rw [h3, Finset.sum_const, nsmul_eq_mul]
    push_cast
    ring
  rw [hswap]
  -- evaluate the card: Q = P gives N0, Q ≠ P gives q+1
  have hcard : ∀ Q : S.Pt,
      ((univ.filter (fun h : S.Plane => S.ptInPlane P h ∧ S.ptInPlane Q h)).card : ℚ) =
        if Q = P then ((q : ℚ) ^ 2 + q + 1) else (q : ℚ) + 1 := by
    intro Q
    by_cases hQP : Q = P
    · subst hQP
      rw [if_pos rfl]
      have hset : univ.filter (fun h : S.Plane => S.ptInPlane Q h ∧ S.ptInPlane Q h) =
          univ.filter (fun h : S.Plane => S.ptInPlane Q h) := by
        ext h; simp
      rw [hset, S.card_planesOf]; push_cast; ring
    · rw [if_neg hQP]
      rw [card_planes_both (S := S) P Q (Ne.symm hQP)]; push_cast; ring
  rw [Finset.sum_congr rfl (fun Q _ => by rw [hcard Q])]
  -- sum: N0 w_P + (q+1) Σ_{Q≠P} w_Q
  have hsplit := Finset.add_sum_erase (univ : Finset S.Pt)
    (fun Q : S.Pt => (if Q = P then ((q : ℚ) ^ 2 + q + 1) else (q : ℚ) + 1) * D.w Q)
    (Finset.mem_univ P)
  rw [← hsplit]
  dsimp only
  rw [if_pos rfl]
  have hrest : (∑ Q ∈ (univ : Finset S.Pt).erase P,
      (if Q = P then ((q : ℚ) ^ 2 + q + 1) else (q : ℚ) + 1) * D.w Q) =
      ((q : ℚ) + 1) * ∑ Q ∈ (univ : Finset S.Pt).erase P, D.w Q := by
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl ?_
    intro Q hQ
    rw [if_neg (Finset.mem_erase.mp hQ).1]
  rw [hrest]
  have herase : (∑ Q ∈ (univ : Finset S.Pt).erase P, D.w Q) = D.W - D.w P := by
    have h2 := Finset.add_sum_erase (univ : Finset S.Pt) D.w (Finset.mem_univ P)
    have hW : D.W = D.w P + ∑ Q ∈ (univ : Finset S.Pt).erase P, D.w Q := h2.symm
    rw [hW]; ring
  rw [herase, D.W_eq]
  -- s_P = q(q+1) w_P + x
  have hs := D.s_eq P
  rw [D.W_eq] at hs
  have hq : (0 : ℚ) < q := by exact_mod_cast S.hq
  have hq1 : ((q : ℚ) + 1) ≠ 0 := by positivity
  field_simp
  rw [hs]
  ring

/-- `Σ_{π⊃ℓ} n_π = (q+1)(x + q χ(ℓ))`. -/
lemma sum_n_planesThrough (l : S.Line) :
    (∑ h ∈ S.planesThrough l, (D.n h : ℚ)) = (q + 1 : ℚ) * (D.x + q * D.chi l) := by
  have hmain : (∑ h ∈ S.planesThrough l, (D.n h : ℚ)) =
      ∑ h ∈ S.planesThrough l, (q + 1 : ℚ) * ∑ P ∈ S.ptsIn h, D.w P := by
    refine Finset.sum_congr rfl ?_
    intro h _; exact D.n_eq h
  rw [hmain]
  -- swap: sum over h through l, then over P; count planes containing l and P
  have hswap : (∑ h ∈ S.planesThrough l, (q + 1 : ℚ) * ∑ P ∈ S.ptsIn h, D.w P) =
      (q + 1 : ℚ) * ∑ P : S.Pt,
        (((S.planesThrough l).filter (fun h => S.ptInPlane P h)).card : ℚ) * D.w P := by
    rw [Finset.mul_sum]
    have hA : ∀ h ∈ S.planesThrough l, (q + 1 : ℚ) * ∑ P ∈ S.ptsIn h, D.w P =
        ∑ P : S.Pt, if S.ptInPlane P h then ((q : ℚ) + 1) * D.w P else 0 := by
      intro h _
      rw [Finset.mul_sum]
      have h2 : (∑ P ∈ S.ptsIn h, ((q : ℚ) + 1) * D.w P) =
          ∑ P : S.Pt, if S.ptInPlane P h then ((q : ℚ) + 1) * D.w P else 0 := by
        rw [← Finset.sum_filter]; rfl
      exact h2
    rw [Finset.sum_congr rfl hA]
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl ?_
    intro P _
    have h3 : (∑ h ∈ S.planesThrough l,
        (if S.ptInPlane P h then ((q : ℚ) + 1) * D.w P else 0)) =
        ∑ h ∈ (S.planesThrough l).filter (fun h => S.ptInPlane P h), ((q : ℚ) + 1) * D.w P := by
      rw [Finset.sum_filter]
    rw [h3, Finset.sum_const, nsmul_eq_mul]
    push_cast
    ring
  rw [hswap]
  have hcard : ∀ P : S.Pt,
      (((S.planesThrough l).filter (fun h => S.ptInPlane P h)).card : ℚ) =
        if S.onLine P l then (q : ℚ) + 1 else 1 := by
    intro P
    by_cases hP : S.onLine P l
    · rw [if_pos hP]
      have hf : (S.planesThrough l).filter (fun h => S.ptInPlane P h) = S.planesThrough l := by
        ext h
        simp only [Finset.mem_filter, mem_planesThrough, and_iff_left_iff_imp]
        intro hl
        exact S.line_le_plane l h P hl hP
      rw [hf, S.card_planesThrough]; push_cast; ring
    · rw [if_neg hP]
      obtain ⟨h0, hh0, huniq⟩ := S.unique_plane l P hP
      have hf : (S.planesThrough l).filter (fun h => S.ptInPlane P h) = {h0} := by
        ext h
        simp only [Finset.mem_filter, mem_planesThrough, Finset.mem_singleton]
        constructor
        · rintro ⟨h1, h2⟩; exact huniq h ⟨h1, h2⟩
        · intro hh; subst hh; exact hh0
      rw [hf, Finset.card_singleton]; simp
  rw [Finset.sum_congr rfl (fun P _ => by rw [hcard P])]
  have hsum : (∑ P : S.Pt, (if S.onLine P l then ((q : ℚ) + 1) else 1) * D.w P) =
      D.W + (q : ℚ) * D.chi l := by
    have hstep : ∀ P : S.Pt, (if S.onLine P l then ((q : ℚ) + 1) else 1) * D.w P =
        D.w P + (q : ℚ) * (if S.onLine P l then D.w P else 0) := by
      intro P; by_cases hP : S.onLine P l <;> simp [hP] <;> ring
    rw [Finset.sum_congr rfl (fun P _ => hstep P)]
    rw [Finset.sum_add_distrib, ← Finset.mul_sum]
    congr 1
    have : (∑ P : S.Pt, if S.onLine P l then D.w P else 0) =
        ∑ P ∈ S.ptsOn l, D.w P := by
      rw [← Finset.sum_filter]; rfl
    rw [this, D.rowspace l]
  rw [hsum, D.W_eq]

/-- `(q+1) ∣ s_P + n_π - x` for every flag. -/
lemma dvd_of_flag {P : S.Pt} {h : S.Plane} (hP : S.ptInPlane P h) :
    (q + 1 : ℤ) ∣ D.s P + D.n h - D.x := by
  have hf := D.flag_formula hP
  have h2 : ((D.s P + D.n h - D.x : ℤ) : ℚ) = (((q + 1 : ℤ) * D.p P h : ℤ) : ℚ) := by
    push_cast
    rw [hf]
  refine ⟨D.p P h, ?_⟩
  exact Int.cast_injective h2

/-- `n_π ≡ n_π' (mod q+1)`. -/
lemma n_dvd_sub (h h' : S.Plane) : (q + 1 : ℤ) ∣ D.n h - D.n h' := by
  by_cases hh : h = h'
  · subst hh; simp
  · obtain ⟨l, hl, huniq⟩ := S.planes_meet h h' hh
    have hpos : 0 < (S.ptsOn l).card := by
      rw [S.card_ptsOn]; have := S.hq; omega
    obtain ⟨P, hP⟩ := Finset.card_pos.mp hpos
    have hPh : S.ptInPlane P h := S.line_le_plane l h P hl.1 (S.mem_ptsOn.mp hP)
    have hPh' : S.ptInPlane P h' := S.line_le_plane l h' P hl.2 (S.mem_ptsOn.mp hP)
    have h1 := D.dvd_of_flag hPh
    have h2 := D.dvd_of_flag hPh'
    have h3 : D.s P + D.n h - D.x - (D.s P + D.n h' - D.x) = D.n h - D.n h' := by ring
    rw [← h3]
    exact dvd_sub h1 h2

/-- `n̂`, a fixed integer congruent to all `n_π` modulo `q+1`. -/
noncomputable def nh : ℤ := D.n S.planeExists.some

lemma dvd_n_sub_nh (h : S.Plane) : (q + 1 : ℤ) ∣ D.n h - D.nh :=
  D.n_dvd_sub h _

lemma dvd_s_add_nh (P : S.Pt) : (q + 1 : ℤ) ∣ D.s P - D.x + D.nh := by
  have hpos : 0 < (univ.filter (fun h : S.Plane => S.ptInPlane P h)).card := by
    rw [S.card_planesOf]; have := S.hq; omega
  obtain ⟨h0, hh0⟩ := Finset.card_pos.mp hpos
  have hP0 : S.ptInPlane P h0 := (Finset.mem_filter.mp hh0).2
  have h1 := D.dvd_of_flag hP0
  have h2 := D.dvd_n_sub_nh h0
  have h3 : D.s P + D.n h0 - D.x - (D.n h0 - D.nh) = D.s P - D.x + D.nh := by ring
  rw [← h3]
  exact dvd_sub h1 h2

/-- `k_P = (s_P - x + n̂)/(q+1)`. -/
noncomputable def k (P : S.Pt) : ℤ := (D.s P - D.x + D.nh) / (q + 1 : ℤ)
/-- `t_π = (n_π - n̂)/(q+1)`. -/
noncomputable def t (h : S.Plane) : ℤ := (D.n h - D.nh) / (q + 1 : ℤ)

lemma k_spec (P : S.Pt) : (q + 1 : ℤ) * D.k P = D.s P - D.x + D.nh := by
  unfold k
  rw [mul_comm]
  exact Int.ediv_mul_cancel (D.dvd_s_add_nh P)

lemma t_spec (h : S.Plane) : (q + 1 : ℤ) * D.t h = D.n h - D.nh := by
  unfold t
  rw [mul_comm]
  exact Int.ediv_mul_cancel (D.dvd_n_sub_nh h)

/-- Proposition 2.2(a): `p(P,π) = k_P + t_π` for every flag. -/
lemma pot_flag {P : S.Pt} {h : S.Plane} (hP : S.ptInPlane P h) :
    D.k P + D.t h = D.p P h := by
  have hf := D.flag_formula hP
  have hcast : ((D.s P + D.n h - D.x : ℤ) : ℚ) = (((q + 1 : ℤ) * D.p P h : ℤ) : ℚ) := by
    push_cast; rw [hf]
  have hZ : D.s P + D.n h - D.x = ((q : ℤ) + 1) * D.p P h := Int.cast_injective hcast
  have hne : ((q : ℤ) + 1) ≠ 0 := q1ne S
  apply mul_left_cancel₀ hne
  calc ((q : ℤ) + 1) * (D.k P + D.t h) = ((q : ℤ) + 1) * D.k P + ((q : ℤ) + 1) * D.t h := by ring
    _ = (D.s P - D.x + D.nh) + (D.n h - D.nh) := by rw [D.k_spec, D.t_spec]
    _ = D.s P + D.n h - D.x := by ring
    _ = ((q : ℤ) + 1) * D.p P h := hZ

/-- Proposition 2.2(b), first part: `Σ_{P∈ℓ} k_P = n̂ + q χ(ℓ)`. -/
lemma pot_line_k (l : S.Line) :
    (∑ P ∈ S.ptsOn l, D.k P) = D.nh + (q : ℤ) * D.chi l := by
  have hne : ((q : ℤ) + 1) ≠ 0 := q1ne S
  apply mul_left_cancel₀ hne
  rw [Finset.mul_sum]
  have h1 : (∑ P ∈ S.ptsOn l, ((q : ℤ) + 1) * D.k P) =
      ∑ P ∈ S.ptsOn l, (D.s P - D.x + D.nh) := by
    refine Finset.sum_congr rfl ?_
    intro P _; rw [D.k_spec]
  rw [h1]
  have hsum : (∑ P ∈ S.ptsOn l, (D.s P - D.x + D.nh)) =
      (∑ P ∈ S.ptsOn l, D.s P) - (q + 1 : ℤ) * D.x + (q + 1 : ℤ) * D.nh := by
    have hcard : ((S.ptsOn l).card : ℤ) = (q : ℤ) + 1 := by rw [S.card_ptsOn]; push_cast; ring
    rw [Finset.sum_add_distrib, Finset.sum_sub_distrib]
    have a : (∑ P ∈ S.ptsOn l, D.x) = ((q : ℤ) + 1) * D.x := by
      rw [Finset.sum_const, nsmul_eq_mul, hcard]
    have b : (∑ P ∈ S.ptsOn l, D.nh) = ((q : ℤ) + 1) * D.nh := by
      rw [Finset.sum_const, nsmul_eq_mul, hcard]
    rw [a, b]
  have hsZ : (∑ P ∈ S.ptsOn l, D.s P) = ((q : ℤ) + 1) * (D.x + (q : ℤ) * D.chi l) := by
    apply Int.cast_injective (α := ℚ)
    push_cast
    rw [D.sum_s_ptsOn]
  rw [hsum, hsZ]
  have hκ : ((q : ℤ) + 1) * ((q : ℤ) + 1) * D.x = ((q : ℤ) + 1) * ((q : ℤ) + 1) * D.x := rfl
  ring

/-- Proposition 2.2(b), second part: `Σ_{π⊃ℓ} t_π = (x - n̂) + q χ(ℓ)`. -/
lemma pot_line_t (l : S.Line) :
    (∑ h ∈ S.planesThrough l, D.t h) = (D.x - D.nh) + (q : ℤ) * D.chi l := by
  have hne : ((q : ℤ) + 1) ≠ 0 := q1ne S
  apply mul_left_cancel₀ hne
  rw [Finset.mul_sum]
  have h1 : (∑ h ∈ S.planesThrough l, ((q : ℤ) + 1) * D.t h) =
      ∑ h ∈ S.planesThrough l, (D.n h - D.nh) := by
    refine Finset.sum_congr rfl ?_
    intro h _; rw [D.t_spec]
  rw [h1, Finset.sum_sub_distrib]
  have hcard : ((S.planesThrough l).card : ℤ) = (q : ℤ) + 1 := by
    rw [S.card_planesThrough]; push_cast; ring
  have b : (∑ h ∈ S.planesThrough l, D.nh) = ((q : ℤ) + 1) * D.nh := by
    rw [Finset.sum_const, nsmul_eq_mul, hcard]
  have hnZ : (∑ h ∈ S.planesThrough l, D.n h) = ((q : ℤ) + 1) * (D.x + (q : ℤ) * D.chi l) := by
    apply Int.cast_injective (α := ℚ)
    push_cast
    rw [D.sum_n_planesThrough]
  rw [b, hnZ]
  ring

/-- Proposition 2.2(c), first part: `Σ_{P∈π} k_P = (q+1) n̂ + q t_π`. -/
lemma pot_plane_k (h : S.Plane) :
    (∑ P ∈ S.ptsIn h, D.k P) = ((q : ℤ) + 1) * D.nh + (q : ℤ) * D.t h := by
  have hne : ((q : ℤ) + 1) ≠ 0 := q1ne S
  apply mul_left_cancel₀ hne
  rw [Finset.mul_sum]
  have h1 : (∑ P ∈ S.ptsIn h, ((q : ℤ) + 1) * D.k P) =
      ∑ P ∈ S.ptsIn h, (D.s P - D.x + D.nh) := by
    refine Finset.sum_congr rfl ?_
    intro P _; rw [D.k_spec]
  rw [h1, Finset.sum_add_distrib, Finset.sum_sub_distrib]
  have hcard : ((S.ptsIn h).card : ℤ) = (q : ℤ) * q + q + 1 := by
    rw [S.card_ptsIn]; push_cast; ring
  have a : (∑ P ∈ S.ptsIn h, D.x) = ((q : ℤ) * q + q + 1) * D.x := by
    rw [Finset.sum_const, nsmul_eq_mul, hcard]
  have b : (∑ P ∈ S.ptsIn h, D.nh) = ((q : ℤ) * q + q + 1) * D.nh := by
    rw [Finset.sum_const, nsmul_eq_mul, hcard]
  have hsZ : (∑ P ∈ S.ptsIn h, D.s P) = (q : ℤ) * D.n h + ((q : ℤ) * q + q + 1) * D.x := by
    apply Int.cast_injective (α := ℚ)
    push_cast
    rw [D.sum_s_ptsIn]
    ring
  rw [a, b, hsZ]
  have ht := D.t_spec h
  -- replace (q+1) t_h by n_h - nh
  rw [mul_add, ← mul_assoc, ← mul_assoc]
  nlinarith [ht]

/-- Proposition 2.2(c), second part: `Σ_{π∋P} t_π = (q+1)(x - n̂) + q k_P`. -/
lemma pot_point_t (P : S.Pt) :
    (∑ h : S.Plane, if S.ptInPlane P h then D.t h else 0) =
      ((q : ℤ) + 1) * (D.x - D.nh) + (q : ℤ) * D.k P := by
  have hne : ((q : ℤ) + 1) ≠ 0 := by
    exact q1ne S
  apply mul_left_cancel₀ hne
  have hstep : (∑ h : S.Plane, ((q : ℤ) + 1) * (if S.ptInPlane P h then D.t h else 0)) =
      ∑ h : S.Plane, if S.ptInPlane P h then ((q : ℤ) + 1) * D.t h else 0 := by
    refine Finset.sum_congr rfl ?_
    intro h _; split_ifs <;> ring
  rw [Finset.mul_sum, hstep]
  have hstep2 : (∑ h : S.Plane, if S.ptInPlane P h then ((q : ℤ) + 1) * D.t h else 0) =
      ∑ h : S.Plane, if S.ptInPlane P h then (D.n h - D.nh) else 0 := by
    refine Finset.sum_congr rfl ?_
    intro h _
    by_cases hh : S.ptInPlane P h <;> simp [hh, D.t_spec]
  rw [hstep2]
  have hsplit : (∑ h : S.Plane, if S.ptInPlane P h then (D.n h - D.nh) else 0) =
      (∑ h : S.Plane, if S.ptInPlane P h then D.n h else 0) -
        ∑ h : S.Plane, if S.ptInPlane P h then D.nh else 0 := by
    rw [← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl ?_
    intro h _
    by_cases hh : S.ptInPlane P h <;> simp [hh]
  rw [hsplit]
  have hcard : (∑ h : S.Plane, if S.ptInPlane P h then (D.nh : ℤ) else 0) =
      ((q : ℤ) * q + q + 1) * D.nh := by
    have h1 : (∑ h : S.Plane, if S.ptInPlane P h then (D.nh : ℤ) else 0) =
        ∑ h ∈ univ.filter (fun h : S.Plane => S.ptInPlane P h), D.nh := by
      rw [Finset.sum_filter]
    rw [h1, Finset.sum_const, nsmul_eq_mul]
    have hc : (((univ.filter (fun h : S.Plane => S.ptInPlane P h)).card : ℕ) : ℤ) =
        (q : ℤ) * q + q + 1 := by
      rw [S.card_planesOf]; push_cast; ring
    rw [hc]
  have hnZ : (∑ h : S.Plane, if S.ptInPlane P h then D.n h else 0) =
      (q : ℤ) * D.s P + ((q : ℤ) * q + q + 1) * D.x := by
    apply Int.cast_injective (α := ℚ)
    have hq := D.sum_n_planesOf P
    push_cast at hq ⊢
    ring_nf at hq ⊢
    exact hq
  rw [hcard, hnZ]
  have hk := D.k_spec P
  nlinarith [hk]

open Finset

/-- Swap the double sum over planes in a set and their points. -/
lemma sum_planes_pts (A : Finset S.Plane) (f : S.Pt → ℚ) :
    (∑ h ∈ A, ∑ P ∈ S.ptsIn h, f P) = ∑ P, ((A.filter (fun h => S.ptInPlane P h)).card : ℚ) * f P := by
  have h1 : ∀ h ∈ A, (∑ P ∈ S.ptsIn h, f P) = ∑ P : S.Pt, if S.ptInPlane P h then f P else 0 := by
    intro h _
    have : (∑ P ∈ S.ptsIn h, f P) = ∑ P ∈ (univ : Finset S.Pt), (if S.ptInPlane P h then f P else 0) := by
      rw [ptsIn, Finset.sum_filter]
    simpa using this
  rw [Finset.sum_congr rfl h1]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl ?_
  intro P _
  have h2 : (∑ h ∈ A, if S.ptInPlane P h then f P else 0) =
      ∑ h ∈ A.filter (fun h => S.ptInPlane P h), f P := by
    rw [Finset.sum_filter]
  rw [h2, Finset.sum_const, nsmul_eq_mul]

/-- Swap the double sum over the flags of a plane, fixing the point. -/
lemma sum_swap_flags (h : S.Plane) (g : S.Pt → S.Line → ℤ) :
    (∑ P ∈ S.ptsIn h, ∑ l ∈ S.flagLines P h, g P l)
      = ∑ l ∈ S.linesIn h, ∑ P ∈ S.ptsOn l, g P l := by
  have hL : (∑ P ∈ S.ptsIn h, ∑ l : S.Line, if S.onLine P l ∧ S.inPlane l h then g P l else 0)
      = (∑ P ∈ S.ptsIn h, ∑ l ∈ S.flagLines P h, g P l) := by
    refine Finset.sum_congr rfl ?_
    intro P _
    rw [← Finset.sum_filter (s := (univ : Finset S.Line))
      (p := fun l => S.onLine P l ∧ S.inPlane l h) (f := fun l => g P l)]
    rfl
  rw [← hL]
  rw [Finset.sum_comm]
  have hinner : ∀ l : S.Line,
      (∑ P ∈ S.ptsIn h, if S.onLine P l ∧ S.inPlane l h then g P l else 0)
      = if S.inPlane l h then ∑ P ∈ S.ptsOn l, g P l else 0 := by
    intro l
    by_cases hl : S.inPlane l h
    · simp only [hl, and_true]
      rw [← Finset.sum_filter (s := S.ptsIn h) (p := fun P => S.onLine P l) (f := fun P => g P l)]
      congr 1
      ext P; simp only [Finset.mem_filter, mem_ptsIn, mem_ptsOn]
      constructor
      · rintro ⟨_, hP⟩; exact hP
      · intro hP; exact ⟨S.line_le_plane l h P hl hP, hP⟩
    · simp [hl]
  rw [Finset.sum_congr rfl (fun l _ => hinner l)]
  have hfin : (∑ l : S.Line, (if S.inPlane l h then ∑ P ∈ S.ptsOn l, g P l else 0))
      = ∑ l ∈ S.linesIn h, ∑ P ∈ S.ptsOn l, g P l := by
    rw [← Finset.sum_filter (s := (univ : Finset S.Line))
      (p := fun l => S.inPlane l h) (f := fun l => ∑ P ∈ S.ptsOn l, g P l)]
    rfl
  rw [hfin]

/-- `Σ_{P∈ℓ} p(P,π) = q χ(ℓ) + n_π` for a line `ℓ` in a plane `π`. -/
lemma sum_ptsOn_p {h : S.Plane} {l : S.Line} (hl : S.inPlane l h) :
    (∑ P ∈ S.ptsOn l, D.p P h) = (q : ℤ) * D.chi l + D.n h := by
  have hswap := sum_swap_flags (S := S) h (fun P m => if P ∈ S.ptsOn l then D.chi m else 0)
  have hleft : (∑ P ∈ S.ptsIn h, ∑ m ∈ S.flagLines P h, (if P ∈ S.ptsOn l then D.chi m else 0))
      = ∑ P ∈ S.ptsOn l, D.p P h := by
    have hsub : ∀ P ∈ S.ptsOn l, P ∈ S.ptsIn h := by
      intro P hP
      exact (S.mem_ptsIn).mpr (S.line_le_plane l h P hl (S.mem_ptsOn.mp hP))
    have hA : (∑ P ∈ S.ptsIn h, ∑ m ∈ S.flagLines P h, (if P ∈ S.ptsOn l then D.chi m else 0))
        = ∑ P ∈ S.ptsIn h, if P ∈ S.ptsOn l then D.p P h else 0 := by
      refine Finset.sum_congr rfl ?_
      intro P _
      by_cases hP : P ∈ S.ptsOn l
      · simp only [hP, if_true]; rfl
      · simp only [hP, if_false]; simp
    rw [hA, ← Finset.sum_filter (s := S.ptsIn h) (p := fun P => P ∈ S.ptsOn l) (f := fun P => D.p P h)]
    congr 1
    ext P; simp only [Finset.mem_filter]
    constructor
    · rintro ⟨_, hP⟩; exact hP
    · intro hP; exact ⟨hsub P hP, hP⟩
  have hright : (∑ m ∈ S.linesIn h, ∑ P ∈ S.ptsOn m, (if P ∈ S.ptsOn l then D.chi m else 0))
      = (q : ℤ) * D.chi l + D.n h := by
    have hcard : ∀ m ∈ S.linesIn h,
        (∑ P ∈ S.ptsOn m, (if P ∈ S.ptsOn l then D.chi m else 0))
          = (if m = l then ((q : ℤ) + 1) * D.chi m else D.chi m) := by
      intro m hm
      have hmh : S.inPlane m h := (S.mem_linesIn).mp hm
      by_cases hml : m = l
      · subst hml
        have hset : (S.ptsOn m).filter (fun P => P ∈ S.ptsOn m) = S.ptsOn m := by
          ext P; simp
        have h1 : (∑ P ∈ S.ptsOn m, (if P ∈ S.ptsOn m then D.chi m else 0))
            = ((S.ptsOn m).card : ℤ) * D.chi m := by
          rw [← Finset.sum_filter, hset, Finset.sum_const, nsmul_eq_mul]
        rw [h1, if_pos rfl, S.card_ptsOn]
        push_cast; ring
      · rw [if_neg hml]
        obtain ⟨P0, hP0, huniq⟩ := S.lines_in_plane_meet m l h hmh hl hml
        have hset : (S.ptsOn m).filter (fun P => P ∈ S.ptsOn l) = {P0} := by
          ext P; simp only [Finset.mem_filter, mem_ptsOn, Finset.mem_singleton]
          constructor
          · rintro ⟨h1, h2⟩; exact huniq P ⟨h1, h2⟩
          · intro hP; subst hP; exact hP0
        rw [← Finset.sum_filter, hset, Finset.sum_singleton]
    rw [Finset.sum_congr rfl hcard]
    have hsplit : ∀ m ∈ S.linesIn h, (if m = l then ((q : ℤ) + 1) * D.chi m else D.chi m)
        = D.chi m + (if m = l then (q : ℤ) * D.chi m else 0) := by
      intro m _; by_cases hm : m = l <;> simp [hm] <;> ring
    rw [Finset.sum_congr rfl hsplit, Finset.sum_add_distrib]
    have h2 : (∑ m ∈ S.linesIn h, (if m = l then (q : ℤ) * D.chi m else 0)) = (q : ℤ) * D.chi l := by
      have hmem : l ∈ S.linesIn h := (S.mem_linesIn).mpr hl
      rw [Finset.sum_eq_single l]
      · simp
      · intro m hm hml; simp [hml]
      · intro hnot; exact absurd hmem hnot
    rw [h2]
    have hn : D.n h = ∑ m ∈ S.linesIn h, D.chi m := rfl
    rw [hn]; ring
  rw [← hleft, hswap, hright]

lemma chi_sq (l : S.Line) : D.chi l * D.chi l = D.chi l := by
  rcases D.chi01 l with h | h <;> simp [h]

/-- Second moment of a plane in terms of `p`: `Σ_{P∈π} p(P,π)² = n_π(n_π+q)`. -/
lemma moment_plane_p (h : S.Plane) :
    (∑ P ∈ S.ptsIn h, D.p P h * D.p P h) = D.n h * (D.n h + q) := by
  have hexpand : ∀ P : S.Pt, D.p P h * D.p P h =
      ∑ l ∈ S.flagLines P h, D.chi l * D.p P h := by
    intro P
    have hp : D.p P h = ∑ l ∈ S.flagLines P h, D.chi l := rfl
    rw [hp, Finset.sum_mul]
  rw [Finset.sum_congr rfl (fun P _ => hexpand P)]
  rw [sum_swap_flags (S := S) h (fun P l => D.chi l * D.p P h)]
  have hinner : ∀ l ∈ S.linesIn h,
      (∑ P ∈ S.ptsOn l, D.chi l * D.p P h) = D.chi l * ((q : ℤ) * D.chi l + D.n h) := by
    intro l hl
    rw [← Finset.mul_sum, D.sum_ptsOn_p ((S.mem_linesIn).mp hl)]
  rw [Finset.sum_congr rfl hinner]
  have hsplit : ∀ l ∈ S.linesIn h, D.chi l * ((q : ℤ) * D.chi l + D.n h) =
      (q : ℤ) * (D.chi l * D.chi l) + D.n h * D.chi l := by intro l _; ring
  rw [Finset.sum_congr rfl hsplit, Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.mul_sum]
  have hsq : (∑ l ∈ S.linesIn h, D.chi l * D.chi l) = D.n h := by
    rw [Finset.sum_congr rfl (fun l _ => D.chi_sq l)]
    rfl
  have hn : (∑ l ∈ S.linesIn h, D.chi l) = D.n h := rfl
  rw [hsq, hn]
  ring

/-- Proposition 2.2(d), plane version: `Σ_{P∈π} (k_P+t_π)² = n_π(n_π+q)`. -/
lemma moment_plane (h : S.Plane) :
    (∑ P ∈ S.ptsIn h, (D.k P + D.t h) ^ 2) = D.n h * (D.n h + q) := by
  have hcongr : ∀ P ∈ S.ptsIn h, (D.k P + D.t h) ^ 2 = D.p P h * D.p P h := by
    intro P hP
    have hflag : D.k P + D.t h = D.p P h := D.pot_flag ((S.mem_ptsIn).mp hP)
    rw [hflag]; ring
  rw [Finset.sum_congr rfl hcongr]
  exact D.moment_plane_p h

/-- The number of planes containing two distinct lines through a common point is 1. -/
lemma card_planes_two_lines {P : S.Pt} {l m : S.Line} (hPl : S.onLine P l) (hPm : S.onLine P m)
    (hne : l ≠ m) :
    (univ.filter (fun h : S.Plane => S.inPlane l h ∧ S.inPlane m h)).card = 1 := by
  have hq := S.hq
  have hcardm : (S.ptsOn m).card = q + 1 := S.card_ptsOn m
  have hge2 : 2 ≤ (S.ptsOn m).card := by rw [hcardm]; omega
  have hpos : 0 < ((S.ptsOn m).erase P).card := by
    rw [Finset.card_erase_of_mem ((S.mem_ptsOn).mpr hPm)]; omega
  obtain ⟨Q, hQ⟩ := Finset.card_pos.mp hpos
  have hQm : S.onLine Q m := (S.mem_ptsOn).mp (Finset.mem_of_mem_erase hQ)
  have hQP : Q ≠ P := (Finset.mem_erase.mp hQ).1
  have hQl : ¬ S.onLine Q l := by
    intro hQl
    exact hQP (S.lines_through_pt_meet P l m hPl hPm hne Q hQl hQm)
  obtain ⟨h0, hh0, huniq⟩ := S.unique_plane l Q hQl
  have hPh0 : S.ptInPlane P h0 := S.line_le_plane l h0 P hh0.1 hPl
  have hmh0 : S.inPlane m h0 := S.plane_convex h0 m P Q (Ne.symm hQP) hPh0 hh0.2 hPm hQm
  have hset : univ.filter (fun h : S.Plane => S.inPlane l h ∧ S.inPlane m h) = {h0} := by
    ext h
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_singleton]
    constructor
    · rintro ⟨hl, hm⟩
      have hQh : S.ptInPlane Q h := S.line_le_plane m h Q hm hQm
      exact huniq h ⟨hl, hQh⟩
    · intro hh; subst hh; exact ⟨hh0.1, hmh0⟩
  rw [hset, Finset.card_singleton]

/-- Swap the double sum over the flags at a point, fixing the plane. -/
lemma sum_swap_flags_pt (P : S.Pt) (g : S.Plane → S.Line → ℤ) :
    (∑ h : S.Plane, if S.ptInPlane P h then ∑ m ∈ S.flagLines P h, g h m else 0)
      = ∑ l ∈ S.linesThrough P, ∑ h : S.Plane, if S.inPlane l h then g h l else 0 := by
  have h1 : ∀ h : S.Plane,
      (if S.ptInPlane P h then ∑ m ∈ S.flagLines P h, g h m else 0)
        = ∑ m : S.Line, if S.ptInPlane P h ∧ S.onLine P m ∧ S.inPlane m h then g h m else 0 := by
    intro h
    by_cases hh : S.ptInPlane P h
    · simp only [hh, if_true, true_and]
      rw [← Finset.sum_filter (s := (univ : Finset S.Line))
        (p := fun m => S.onLine P m ∧ S.inPlane m h) (f := fun m => g h m)]
      rfl
    · simp only [hh, if_false, false_and, if_false]; simp
  rw [Finset.sum_congr rfl (fun h _ => h1 h)]
  rw [Finset.sum_comm]
  have h2 : ∀ m : S.Line,
      (∑ h : S.Plane, if S.ptInPlane P h ∧ S.onLine P m ∧ S.inPlane m h then g h m else 0)
        = if S.onLine P m then ∑ h : S.Plane, if S.inPlane m h then g h m else 0 else 0 := by
    intro m
    by_cases hm : S.onLine P m
    · simp only [hm, if_true, true_and]
      refine Finset.sum_congr rfl ?_
      intro h _
      by_cases hh : S.inPlane m h
      · have hPh : S.ptInPlane P h := S.line_le_plane m h P hh hm
        simp [hh, hPh]
      · simp [hh]
    · simp [hm]
  rw [Finset.sum_congr rfl (fun m _ => h2 m)]
  rw [← Finset.sum_filter (s := (univ : Finset S.Line)) (p := fun m => S.onLine P m)
    (f := fun m => ∑ h : S.Plane, if S.inPlane m h then g h m else 0)]
  rfl

/-- `Σ_{π⊃ℓ} p(P,π) = q χ(ℓ) + s_P` for a point `P` on a line `ℓ`. -/
lemma sum_planesThrough_p {P : S.Pt} {l : S.Line} (hl : S.onLine P l) :
    (∑ h : S.Plane, if S.inPlane l h then D.p P h else 0) = (q : ℤ) * D.chi l + D.s P := by
  have hswap := sum_swap_flags_pt (S := S) P (fun h m => if S.inPlane l h then D.chi m else 0)
  have hleft : (∑ h : S.Plane, if S.ptInPlane P h then
        ∑ m ∈ S.flagLines P h, (if S.inPlane l h then D.chi m else 0) else 0)
      = ∑ h : S.Plane, if S.inPlane l h then D.p P h else 0 := by
    refine Finset.sum_congr rfl ?_
    intro h _
    by_cases hPlh : S.inPlane l h
    · have hPh : S.ptInPlane P h := S.line_le_plane l h P hPlh hl
      simp only [hPh, if_true, hPlh]; rfl
    · simp only [hPlh, if_false]; split_ifs <;> simp
  have hright : (∑ m ∈ S.linesThrough P, ∑ h : S.Plane,
        if S.inPlane m h then (if S.inPlane l h then D.chi m else 0) else 0)
      = (q : ℤ) * D.chi l + D.s P := by
    have hcard : ∀ m ∈ S.linesThrough P,
        (∑ h : S.Plane, if S.inPlane m h then (if S.inPlane l h then D.chi m else 0) else 0)
          = (if m = l then ((q : ℤ) + 1) * D.chi m else D.chi m) := by
      intro m hm
      have hPm : S.onLine P m := (S.mem_linesThrough).mp hm
      by_cases hml : m = l
      · subst hml
        have h1 : ∀ h : S.Plane, (if S.inPlane m h then (if S.inPlane m h then D.chi m else 0) else 0)
            = if S.inPlane m h then D.chi m else 0 := by
          intro h; by_cases hh : S.inPlane m h <;> simp [hh]
        rw [Finset.sum_congr rfl (fun h _ => h1 h)]
        have h2 : (∑ h : S.Plane, if S.inPlane m h then D.chi m else 0)
            = ∑ h ∈ S.planesThrough m, D.chi m := by
          rw [← Finset.sum_filter (s := (univ : Finset S.Plane)) (p := fun h => S.inPlane m h)
            (f := fun h => D.chi m)]
          rfl
        rw [h2, if_pos rfl, Finset.sum_const, nsmul_eq_mul, S.card_planesThrough]
        push_cast; ring
      · rw [if_neg hml]
        have h1 : ∀ h : S.Plane, (if S.inPlane m h then (if S.inPlane l h then D.chi m else 0) else 0)
            = if S.inPlane m h ∧ S.inPlane l h then D.chi m else 0 := by
          intro h; by_cases h1 : S.inPlane m h <;> by_cases h2 : S.inPlane l h <;> simp [h1, h2]
        rw [Finset.sum_congr rfl (fun h _ => h1 h)]
        have h2 : (∑ h : S.Plane, if S.inPlane m h ∧ S.inPlane l h then D.chi m else 0)
            = ∑ h ∈ univ.filter (fun h : S.Plane => S.inPlane m h ∧ S.inPlane l h), D.chi m := by
          rw [← Finset.sum_filter (s := (univ : Finset S.Plane))
            (p := fun h => S.inPlane m h ∧ S.inPlane l h) (f := fun h => D.chi m)]
        rw [h2, Finset.sum_const, nsmul_eq_mul]
        rw [card_planes_two_lines (S := S) hPm hl hml]
        simp
    rw [Finset.sum_congr rfl hcard]
    have hsplit : ∀ m ∈ S.linesThrough P, (if m = l then ((q : ℤ) + 1) * D.chi m else D.chi m)
        = D.chi m + (if m = l then (q : ℤ) * D.chi m else 0) := by
      intro m _; by_cases hm : m = l <;> simp [hm] <;> ring
    rw [Finset.sum_congr rfl hsplit, Finset.sum_add_distrib]
    have h2 : (∑ m ∈ S.linesThrough P, (if m = l then (q : ℤ) * D.chi m else 0)) = (q : ℤ) * D.chi l := by
      have hmem : l ∈ S.linesThrough P := (S.mem_linesThrough).mpr hl
      rw [Finset.sum_eq_single l]
      · simp
      · intro m hm hml; simp [hml]
      · intro hnot; exact absurd hmem hnot
    rw [h2]
    have hs : D.s P = ∑ m ∈ S.linesThrough P, D.chi m := rfl
    rw [hs]; ring
  rw [← hleft, hswap, hright]

/-- Second moment of a point in terms of `p`:
`Σ_{π∋P} p(P,π)² = s_P(s_P+q)` (as a conditional sum over planes). -/
lemma moment_point_p (P : S.Pt) :
    (∑ h : S.Plane, if S.ptInPlane P h then D.p P h * D.p P h else 0)
      = D.s P * (D.s P + q) := by
  have hexp : ∀ h : S.Plane,
      (if S.ptInPlane P h then D.p P h * D.p P h else 0)
        = if S.ptInPlane P h then ∑ m ∈ S.flagLines P h, D.chi m * D.p P h else 0 := by
    intro h
    by_cases hh : S.ptInPlane P h
    · simp only [hh, if_true]
      have hp : D.p P h = ∑ m ∈ S.flagLines P h, D.chi m := rfl
      rw [hp, Finset.sum_mul]
    · simp only [hh, if_false]
  rw [Finset.sum_congr rfl (fun h _ => hexp h)]
  rw [sum_swap_flags_pt (S := S) P (fun h m => D.chi m * D.p P h)]
  have hinner : ∀ l ∈ S.linesThrough P,
      (∑ h : S.Plane, if S.inPlane l h then D.chi l * D.p P h else 0)
        = D.chi l * ((q : ℤ) * D.chi l + D.s P) := by
    intro l hl
    have h1 : ∀ h : S.Plane, (if S.inPlane l h then D.chi l * D.p P h else 0)
        = D.chi l * (if S.inPlane l h then D.p P h else 0) := by
      intro h; by_cases hh : S.inPlane l h <;> simp [hh]
    rw [Finset.sum_congr rfl (fun h _ => h1 h), ← Finset.mul_sum]
    rw [D.sum_planesThrough_p ((S.mem_linesThrough).mp hl)]
  rw [Finset.sum_congr rfl hinner]
  have hsplit : ∀ l ∈ S.linesThrough P, D.chi l * ((q : ℤ) * D.chi l + D.s P) =
      (q : ℤ) * (D.chi l * D.chi l) + D.s P * D.chi l := by intro l _; ring
  rw [Finset.sum_congr rfl hsplit, Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.mul_sum]
  have hsq : (∑ l ∈ S.linesThrough P, D.chi l * D.chi l) = D.s P := by
    rw [Finset.sum_congr rfl (fun l _ => D.chi_sq l)]
    rfl
  have hs : (∑ l ∈ S.linesThrough P, D.chi l) = D.s P := rfl
  rw [hsq, hs]
  ring

/-- Proposition 2.2(d), point version: `Σ_{π∋P} (k_P+t_π)² = s_P(s_P+q)`. -/
lemma moment_point (P : S.Pt) :
    (∑ h : S.Plane, if S.ptInPlane P h then (D.k P + D.t h) ^ 2 else 0)
      = D.s P * (D.s P + q) := by
  have hcongr : ∀ h : S.Plane, (if S.ptInPlane P h then (D.k P + D.t h) ^ 2 else 0)
      = if S.ptInPlane P h then D.p P h * D.p P h else 0 := by
    intro h
    by_cases hh : S.ptInPlane P h
    · simp only [hh, if_true]
      have hflag : D.k P + D.t h = D.p P h := D.pot_flag hh
      rw [hflag]; ring
    · simp only [hh, if_false]
  rw [Finset.sum_congr rfl (fun h _ => hcongr h)]
  exact D.moment_point_p P

/-- Mixed swap: sum over lines in `A` and their points. -/
lemma sum_lines_pts_mixed (A : Finset S.Line) (g : S.Pt → S.Line → ℚ) :
    (∑ l ∈ A, ∑ P ∈ S.ptsOn l, g P l)
      = ∑ P : S.Pt, ∑ l ∈ A.filter (fun l => S.onLine P l), g P l := by
  have h1 : ∀ l ∈ A, (∑ P ∈ S.ptsOn l, g P l) = ∑ P : S.Pt, if S.onLine P l then g P l else 0 := by
    intro l _
    have : (∑ P ∈ S.ptsOn l, g P l) = ∑ P ∈ (univ : Finset S.Pt), (if S.onLine P l then g P l else 0) := by
      rw [ptsOn, Finset.sum_filter]
    simpa using this
  rw [Finset.sum_congr rfl h1, Finset.sum_comm]
  refine Finset.sum_congr rfl ?_
  intro P _
  rw [← Finset.sum_filter (s := A) (p := fun l => S.onLine P l) (f := fun l => g P l)]

/-- Swap over all lines through a point. -/
lemma sum_swap_lines (g : S.Pt → S.Line → ℚ) :
    (∑ P : S.Pt, ∑ l ∈ S.linesThrough P, g P l) = ∑ l : S.Line, ∑ P ∈ S.ptsOn l, g P l := by
  have h1 : ∀ P : S.Pt, (∑ l ∈ S.linesThrough P, g P l) =
      ∑ l : S.Line, if S.onLine P l then g P l else 0 := by
    intro P
    have : (∑ l ∈ S.linesThrough P, g P l) = ∑ l ∈ (univ : Finset S.Line), (if S.onLine P l then g P l else 0) := by
      rw [linesThrough, Finset.sum_filter]
    simpa using this
  rw [Finset.sum_congr rfl (fun P _ => h1 P), Finset.sum_comm]
  refine Finset.sum_congr rfl ?_
  intro l _
  rw [← Finset.sum_filter (s := (univ : Finset S.Pt)) (p := fun P => S.onLine P l) (f := fun P => g P l)]
  rfl

/-- `Σ_P w_P s_P = x N_0` and `Σ_P w_P² = x(N_0−x)/(q(q+1))`. -/
lemma sum_w_sq :
    (∑ P, D.w P * D.w P) =
      ((D.x : ℚ) * ((q : ℚ) * q + q + 1) - (D.x : ℚ) ^ 2) / ((q : ℚ) * (q + 1)) := by
  have hq : (0 : ℚ) < q := by exact_mod_cast S.hq
  -- Σ_P w_P s_P = Σ_l χ_l²
  have hcross : (∑ P, D.w P * (D.s P : ℚ)) = ∑ l, (D.chi l : ℚ) * D.chi l := by
    have ha : ∀ P : S.Pt, D.w P * (D.s P : ℚ) =
        ∑ l ∈ S.linesThrough P, D.w P * D.chi l := by
      intro P
      have hs : (D.s P : ℚ) = ∑ l ∈ S.linesThrough P, (D.chi l : ℚ) := by
        simp only [s, Int.cast_sum]
      rw [hs, Finset.mul_sum]
    rw [Finset.sum_congr rfl (fun P _ => ha P)]
    rw [sum_swap_lines (S := S) (fun P l => D.w P * D.chi l)]
    refine Finset.sum_congr rfl ?_
    intro l _
    have h1 : (∑ P ∈ S.ptsOn l, D.w P * D.chi l) = (∑ P ∈ S.ptsOn l, D.w P) * D.chi l := by
      rw [Finset.sum_mul]
    rw [h1, ← D.rowspace l]
  -- also Σ_P w_P s_P = q(q+1) Σ w² + x²
  have hb : (∑ P, D.w P * (D.s P : ℚ)) =
      (q : ℚ) * (q + 1) * (∑ P, D.w P * D.w P) + (D.x : ℚ) ^ 2 := by
    have ha : ∀ P : S.Pt, D.w P * (D.s P : ℚ) = D.w P * ((q : ℚ) * (q + 1) * D.w P + D.x) := by
      intro P
      have hs := D.s_eq P
      rw [D.W_eq] at hs
      rw [hs]
    rw [Finset.sum_congr rfl (fun P _ => ha P)]
    have h2 : ∀ P : S.Pt, D.w P * ((q : ℚ) * (q + 1) * D.w P + D.x) =
        (q : ℚ) * (q + 1) * (D.w P * D.w P) + D.x * D.w P := by intro P; ring
    rw [Finset.sum_congr rfl (fun P _ => h2 P), Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.mul_sum]
    rw [show (∑ i : S.Pt, D.w i) = D.W from rfl, D.W_eq]
    ring
  -- Σ_l χ_l² = Σ_l χ_l = x N0
  have hc : (∑ l, (D.chi l : ℚ) * D.chi l) = (D.x : ℚ) * ((q : ℚ) * q + q + 1) := by
    have hsq : (∑ l, (D.chi l : ℚ) * D.chi l) = ∑ l, (D.chi l : ℚ) := by
      refine Finset.sum_congr rfl ?_
      intro l _
      have := D.chi_sq l
      have hcast : ((D.chi l * D.chi l : ℤ) : ℚ) = ((D.chi l : ℤ) : ℚ) := by rw [this]
      push_cast at hcast
      push_cast
      exact hcast
    rw [hsq]
    have hsz := congrArg (fun z : ℤ => (z : ℚ)) D.size
    push_cast at hsz
    ring_nf at hsz ⊢
    exact hsz
  rw [hc] at hcross
  rw [hb] at hcross
  have hden : (q : ℚ) * (q + 1) ≠ 0 := by positivity
  have hfin : (q : ℚ) * (q + 1) * (∑ P, D.w P * D.w P) =
      (D.x : ℚ) * ((q : ℚ) * q + q + 1) - (D.x : ℚ) ^ 2 := by linarith
  rw [eq_div_iff hden]
  rw [mul_comm]
  exact hfin

/-- `p(P,π) = q w_P + Σ_{Q∈π} w_Q` for a flag. -/
lemma p_w {P : S.Pt} {h : S.Plane} (hP : S.ptInPlane P h) :
    (D.p P h : ℚ) = (q : ℚ) * D.w P + ∑ Q ∈ S.ptsIn h, D.w Q := by
  have hf := D.flag_formula hP
  have hn := D.n_eq h
  have hw := D.w_eq P
  have hqpos : (0 : ℚ) < q := by exact_mod_cast S.hq
  have hq : (q : ℚ) ≠ 0 := ne_of_gt hqpos
  have hq1 : ((q : ℚ) + 1) ≠ 0 := by positivity
  have h1 : (D.s P : ℚ) - D.x = (q : ℚ) * (q + 1) * D.w P := by
    rw [hw]; field_simp
  have h2 : (q + 1 : ℚ) * (D.p P h : ℚ) = (q : ℚ) * (q + 1) * D.w P +
      (q + 1) * ∑ Q ∈ S.ptsIn h, D.w Q := by
    rw [hf, hn]; linarith
  have hq1 : ((q : ℚ) + 1) ≠ 0 := by
    have hq : (0 : ℚ) < q := by exact_mod_cast S.hq
    positivity
  exact mul_left_cancel₀ hq1 (by rw [h2]; ring)

/-- `n_π = q Σ_{P∈π} w_P² + (n_π/(q+1))²`. -/
lemma n_eq_w_sq (h : S.Plane) :
    (D.n h : ℚ) = (q : ℚ) * (∑ P ∈ S.ptsIn h, D.w P * D.w P) +
      ((D.n h : ℚ) / (q + 1)) ^ 2 := by
  have hq : (0 : ℚ) < q := by exact_mod_cast S.hq
  have h0 : (D.n h : ℚ) = ∑ l ∈ S.linesIn h, (D.chi l : ℚ) * D.chi l := by
    rw [show (D.n h : ℚ) = ∑ l ∈ S.linesIn h, (D.chi l : ℚ) from by simp only [n, Int.cast_sum]]
    refine Finset.sum_congr rfl ?_
    intro l _
    have hsq : (D.chi l : ℚ) = (D.chi l : ℚ) * D.chi l := by
      rcases D.chi01 l with hl | hl <;> simp [hl]
    exact hsq
  have hstep : (D.n h : ℚ) = ∑ l ∈ S.linesIn h, ∑ P ∈ S.ptsOn l, (D.chi l : ℚ) * D.w P := by
    rw [h0]
    refine Finset.sum_congr rfl ?_
    intro l _
    have hrow : (D.chi l : ℚ) = ∑ P ∈ S.ptsOn l, D.w P := D.rowspace l
    nth_rewrite 2 [hrow]
    rw [Finset.mul_sum]
  conv_lhs => rw [hstep]
  rw [sum_lines_pts_mixed (S := S) (S.linesIn h) (fun P l => (D.chi l : ℚ) * D.w P)]
  have hinner : ∀ P : S.Pt,
      (∑ l ∈ (S.linesIn h).filter (fun l => S.onLine P l), (D.chi l : ℚ) * D.w P)
        = if S.ptInPlane P h then D.w P * (D.p P h : ℚ) else 0 := by
    intro P
    by_cases hP : S.ptInPlane P h
    · rw [if_pos hP]
      have hset : (S.linesIn h).filter (fun l => S.onLine P l) = S.flagLines P h := by
        ext l; simp only [Finset.mem_filter, mem_linesIn, mem_flagLines]; tauto
      rw [hset]
      have hsumχ : (∑ l ∈ S.flagLines P h, (D.chi l : ℚ)) = (D.p P h : ℚ) := by
        simp [p, Int.cast_sum]
      rw [← Finset.sum_mul, hsumχ]; ring
    · rw [if_neg hP]
      have hzero : (S.linesIn h).filter (fun l => S.onLine P l) = ∅ := by
        ext l; simp only [Finset.mem_filter, Finset.notMem_empty, iff_false, not_and]
        intro hl hPl
        exact hP (S.line_le_plane l h P ((S.mem_linesIn).mp hl) hPl)
      rw [hzero]; simp
  rw [Finset.sum_congr rfl (fun P _ => hinner P)]
  have hsum : (∑ P : S.Pt, if S.ptInPlane P h then D.w P * (D.p P h : ℚ) else 0)
      = ∑ P ∈ S.ptsIn h, D.w P * (D.p P h : ℚ) := by
    rw [← Finset.sum_filter (s := (univ : Finset S.Pt)) (p := fun P => S.ptInPlane P h)
      (f := fun P => D.w P * (D.p P h : ℚ))]
    rfl
  rw [hsum]
  have hpw : ∀ P ∈ S.ptsIn h, D.w P * (D.p P h : ℚ) =
      (q : ℚ) * (D.w P * D.w P) + D.w P * ∑ Q ∈ S.ptsIn h, D.w Q := by
    intro P hP
    rw [D.p_w ((S.mem_ptsIn).mp hP)]; ring
  rw [Finset.sum_congr rfl hpw, Finset.sum_add_distrib, ← Finset.mul_sum]
  have h2 : (∑ P ∈ S.ptsIn h, D.w P * ∑ Q ∈ S.ptsIn h, D.w Q) =
      ((D.n h : ℚ) / (q + 1)) ^ 2 := by
    rw [← Finset.sum_mul, D.w_plane_sum, sq]
  conv_lhs => rw [h2]

/-- The number of planes through a line containing a point: `q+1` on the line, `1` off it. -/
lemma card_planesThrough_pt (l : S.Line) (P : S.Pt) :
    ((S.planesThrough l).filter (fun h => S.ptInPlane P h)).card =
      if S.onLine P l then q + 1 else 1 := by
  by_cases hP : S.onLine P l
  · rw [if_pos hP]
    have hf : (S.planesThrough l).filter (fun h => S.ptInPlane P h) = S.planesThrough l := by
      ext h; simp only [Finset.mem_filter, mem_planesThrough, and_iff_left_iff_imp]
      intro hl; exact S.line_le_plane l h P hl hP
    rw [hf, S.card_planesThrough]
  · rw [if_neg hP]
    obtain ⟨h0, hh0, huniq⟩ := S.unique_plane l P hP
    have hf : (S.planesThrough l).filter (fun h => S.ptInPlane P h) = {h0} := by
      ext h; simp only [Finset.mem_filter, mem_planesThrough, Finset.mem_singleton]
      constructor
      · rintro ⟨h1, h2⟩; exact huniq h ⟨h1, h2⟩
      · intro hh; subst hh; exact hh0
    rw [hf, Finset.card_singleton]

/-- Proposition 2.2(e), second form:
`Σ_{π⊃ℓ} n_π² + Σ_{P∈ℓ} (s_P - x)² = (q+1)³(x + q χ(ℓ)) - (q+1) x (N_0 - x)`. -/
lemma pencil_identity' (l : S.Line) :
    (∑ h ∈ S.planesThrough l, (D.n h : ℚ) ^ 2) + (∑ P ∈ S.ptsOn l, ((D.s P : ℚ) - D.x) ^ 2)
      = (q + 1 : ℚ) ^ 3 * (D.x + q * D.chi l) -
          (q + 1) * D.x * (((q : ℚ) * q + q + 1) - D.x) := by
  have hqpos : (0 : ℚ) < q := by exact_mod_cast S.hq
  have hq : (q : ℚ) ≠ 0 := ne_of_gt hqpos
  have hq1 : ((q : ℚ) + 1) ≠ 0 := by positivity
  have h1 : (∑ h ∈ S.planesThrough l, (D.n h : ℚ)) =
      (q : ℚ) * (∑ h ∈ S.planesThrough l, ∑ P ∈ S.ptsIn h, D.w P * D.w P) +
        ((q + 1 : ℚ) ^ 2)⁻¹ * (∑ h ∈ S.planesThrough l, (D.n h : ℚ) ^ 2) := by
    rw [Finset.sum_congr rfl (fun h _ => D.n_eq_w_sq h)]
    rw [Finset.sum_add_distrib, ← Finset.mul_sum]
    have h2 : (∑ h ∈ S.planesThrough l, ((D.n h : ℚ) / (q + 1)) ^ 2)
        = ((q + 1 : ℚ) ^ 2)⁻¹ * (∑ h ∈ S.planesThrough l, (D.n h : ℚ) ^ 2) := by
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl ?_
      intro h _
      rw [div_pow, div_eq_mul_inv]
      ring
    rw [h2]
  have hterm : (∑ h ∈ S.planesThrough l, ∑ P ∈ S.ptsIn h, D.w P * D.w P) =
      (q : ℚ) * (∑ P ∈ S.ptsOn l, D.w P * D.w P) + (∑ P, D.w P * D.w P) := by
    rw [sum_planes_pts (S := S) (S.planesThrough l) (fun P => D.w P * D.w P)]
    have hcard : ∀ P : S.Pt,
        ((((S.planesThrough l).filter (fun h => S.ptInPlane P h)).card : ℚ)) =
          (if S.onLine P l then (q : ℚ) + 1 else 1) := by
      intro P; rw [card_planesThrough_pt l P]; split_ifs <;> simp
    rw [Finset.sum_congr rfl (fun P _ => by rw [hcard P])]
    have hstep : ∀ P : S.Pt, (if S.onLine P l then (q : ℚ) + 1 else 1) * (D.w P * D.w P) =
        D.w P * D.w P + (q : ℚ) * (if S.onLine P l then D.w P * D.w P else 0) := by
      intro P; by_cases hP : S.onLine P l <;> simp [hP] <;> ring
    rw [Finset.sum_congr rfl (fun P _ => hstep P), Finset.sum_add_distrib, ← Finset.mul_sum]
    have hif : (∑ P : S.Pt, if S.onLine P l then D.w P * D.w P else 0) =
        ∑ P ∈ S.ptsOn l, D.w P * D.w P := by
      rw [← Finset.sum_filter (s := (univ : Finset S.Pt)) (p := fun P => S.onLine P l)
        (f := fun P => D.w P * D.w P)]
      rfl
    rw [hif]
    ring
  have hw2 : (∑ P ∈ S.ptsOn l, D.w P * D.w P) =
      (((q : ℚ) * (q + 1)) ^ 2)⁻¹ * (∑ P ∈ S.ptsOn l, ((D.s P : ℚ) - D.x) ^ 2) := by
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl ?_
    intro P _
    rw [D.w_eq P]
    have hden : ((q : ℚ) * (q + 1)) ≠ 0 := mul_ne_zero hq hq1
    field_simp
  have hgoal : (∑ h ∈ S.planesThrough l, (D.n h : ℚ) ^ 2) =
      (q + 1 : ℚ) ^ 2 * ((∑ h ∈ S.planesThrough l, (D.n h : ℚ)) -
        (q : ℚ) * ((q : ℚ) * (∑ P ∈ S.ptsOn l, D.w P * D.w P) + (∑ P, D.w P * D.w P))) := by
    have h := h1
    rw [hterm] at h
    have hq1sq : ((q + 1 : ℚ) ^ 2) ≠ 0 := by positivity
    field_simp at h ⊢
    linarith
  have hnsum := D.sum_n_planesThrough l
  rw [hgoal, hw2, hnsum, D.sum_w_sq]
  field_simp
  ring

/-- Proposition 2.2(e), first form (pencil identity):
`(q+1)(Σ_{π⊃ℓ} t_π² + Σ_{P∈ℓ} k_P²) = a(a+q) + b(b+q) + q(q+1)² χ(ℓ)` with `a = x - n̂`, `b = n̂`. -/
lemma pencil_identity (l : S.Line) :
    ((q : ℤ) + 1) * ((∑ h ∈ S.planesThrough l, (D.t h) ^ 2) + (∑ P ∈ S.ptsOn l, (D.k P) ^ 2))
      = (D.x - D.nh) * ((D.x - D.nh) + q) + D.nh * (D.nh + q) +
          (q : ℤ) * ((q : ℤ) + 1) ^ 2 * D.chi l := by
  apply Int.cast_injective (α := ℚ)
  push_cast
  have hqpos : (0 : ℚ) < q := by exact_mod_cast S.hq
  have hq1 : ((q : ℚ) + 1) ≠ 0 := by positivity
  have ht : ∀ h ∈ S.planesThrough l, (D.n h : ℚ) = (D.nh : ℚ) + ((q : ℚ) + 1) * (D.t h : ℚ) := by
    intro h _
    have := congrArg (fun z : ℤ => (z : ℚ)) (D.t_spec h)
    push_cast at this
    linarith
  have hk : ∀ P ∈ S.ptsOn l, (D.s P : ℚ) - D.x = ((q : ℚ) + 1) * (D.k P : ℚ) - D.nh := by
    intro P _
    have := congrArg (fun z : ℤ => (z : ℚ)) (D.k_spec P)
    push_cast at this
    linarith
  have hsumt : (∑ h ∈ S.planesThrough l, (D.t h : ℚ)) = ((D.x : ℚ) - D.nh) + (q : ℚ) * D.chi l := by
    have := congrArg (fun z : ℤ => (z : ℚ)) (D.pot_line_t l)
    push_cast at this
    simpa using this
  have hsumk : (∑ P ∈ S.ptsOn l, (D.k P : ℚ)) = (D.nh : ℚ) + (q : ℚ) * D.chi l := by
    have := congrArg (fun z : ℤ => (z : ℚ)) (D.pot_line_k l)
    push_cast at this
    simpa using this
  have hcf : ((S.planesThrough l).card : ℚ) = (q : ℚ) + 1 := by
    rw [S.card_planesThrough]; push_cast; ring
  have hcp : ((S.ptsOn l).card : ℚ) = (q : ℚ) + 1 := by
    rw [S.card_ptsOn]; push_cast; ring
  have hexpn : (∑ h ∈ S.planesThrough l, (D.n h : ℚ) ^ 2) =
      (q + 1 : ℚ) * (D.nh : ℚ) ^ 2 + 2 * (D.nh : ℚ) * ((q : ℚ) + 1) * (∑ h ∈ S.planesThrough l, (D.t h : ℚ)) +
        ((q : ℚ) + 1) ^ 2 * (∑ h ∈ S.planesThrough l, (D.t h : ℚ) ^ 2) := by
    have hterm : ∀ h ∈ S.planesThrough l, (D.n h : ℚ) ^ 2 =
        (D.nh : ℚ) ^ 2 + (2 * (D.nh : ℚ) * ((q : ℚ) + 1)) * (D.t h : ℚ) +
          (((q : ℚ) + 1) ^ 2) * (D.t h : ℚ) ^ 2 := by
      intro h hh; rw [ht h hh]; ring
    rw [Finset.sum_congr rfl hterm]
    rw [Finset.sum_add_distrib, Finset.sum_add_distrib, Finset.sum_const, nsmul_eq_mul, hcf,
      ← Finset.mul_sum, ← Finset.mul_sum]
  have hexps : (∑ P ∈ S.ptsOn l, ((D.s P : ℚ) - D.x) ^ 2) =
      (q + 1 : ℚ) * (D.nh : ℚ) ^ 2 - 2 * (D.nh : ℚ) * ((q : ℚ) + 1) * (∑ P ∈ S.ptsOn l, (D.k P : ℚ)) +
        ((q : ℚ) + 1) ^ 2 * (∑ P ∈ S.ptsOn l, (D.k P : ℚ) ^ 2) := by
    have hterm : ∀ P ∈ S.ptsOn l, ((D.s P : ℚ) - D.x) ^ 2 =
        (D.nh : ℚ) ^ 2 - (2 * (D.nh : ℚ) * ((q : ℚ) + 1)) * (D.k P : ℚ) +
          (((q : ℚ) + 1) ^ 2) * (D.k P : ℚ) ^ 2 := by
      intro P hP; rw [hk P hP]; ring
    rw [Finset.sum_congr rfl hterm]
    rw [Finset.sum_add_distrib, Finset.sum_sub_distrib, Finset.sum_const, nsmul_eq_mul, hcp,
      ← Finset.mul_sum, ← Finset.mul_sum]
  have h' := D.pencil_identity' l
  have hsum2 : (∑ h ∈ S.planesThrough l, (D.n h : ℚ) ^ 2) +
        (∑ P ∈ S.ptsOn l, ((D.s P : ℚ) - D.x) ^ 2) =
      ((q : ℚ) + 1) ^ 2 * ((∑ h ∈ S.planesThrough l, (D.t h : ℚ) ^ 2) +
          (∑ P ∈ S.ptsOn l, (D.k P : ℚ) ^ 2)) +
        2 * (D.nh : ℚ) * ((q : ℚ) + 1) *
          ((∑ h ∈ S.planesThrough l, (D.t h : ℚ)) - (∑ P ∈ S.ptsOn l, (D.k P : ℚ))) +
        2 * ((q : ℚ) + 1) * (D.nh : ℚ) ^ 2 := by
    rw [hexpn, hexps]; ring
  rw [hsumt, hsumk] at hsum2
  rw [h'] at hsum2
  -- hsum2 : R = (q+1)^2 S2 + 2 nh (q+1)(x - 2 nh) + 2(q+1) nh^2
  have hlin : ((q : ℚ) + 1) ^ 2 * ((∑ h ∈ S.planesThrough l, (D.t h : ℚ) ^ 2) +
      (∑ P ∈ S.ptsOn l, (D.k P : ℚ) ^ 2)) =
      ((q : ℚ) + 1) * (((D.x : ℚ) - D.nh) * (((D.x : ℚ) - D.nh) + q) +
        (D.nh : ℚ) * ((D.nh : ℚ) + q) + (q : ℚ) * ((q : ℚ) + 1) ^ 2 * D.chi l) := by
    nlinarith [hsum2]
  apply mul_left_cancel₀ hq1
  calc ((q : ℚ) + 1) * (((q : ℚ) + 1) * ((∑ h ∈ S.planesThrough l, (D.t h : ℚ) ^ 2) +
        (∑ P ∈ S.ptsOn l, (D.k P : ℚ) ^ 2)))
      = ((q : ℚ) + 1) ^ 2 * ((∑ h ∈ S.planesThrough l, (D.t h : ℚ) ^ 2) +
        (∑ P ∈ S.ptsOn l, (D.k P : ℚ) ^ 2)) := by ring
    _ = ((q : ℚ) + 1) * (((D.x : ℚ) - D.nh) * (((D.x : ℚ) - D.nh) + q) +
        (D.nh : ℚ) * ((D.nh : ℚ) + q) + (q : ℚ) * ((q : ℚ) + 1) ^ 2 * D.chi l) := hlin

/-- Arithmetic core of the first inequality of Proposition 3.3. -/
lemma flag_ineq_core {q k t a b : ℤ}
    (h : (q + 1) * ((b - k) ^ 2 + q * k ^ 2 + q * t ^ 2 + (a - t) ^ 2) ≤ q * (a * (a + q) + b * (b + q))) :
    ((q + 1) * k - b) ^ 2 + ((q + 1) * t - a) ^ 2 ≤ q ^ 2 * (a + b) := by
  nlinarith [h]

/-- Arithmetic core of the second inequality of Proposition 3.3. -/
lemma flag_ineq_core' {q k t a b : ℤ}
    (h : (q + 1) * ((a + q - t) ^ 2 + (b + q - k) ^ 2 + q * t ^ 2 + q * k ^ 2) ≤
        q * (a * (a + q) + b * (b + q) + q * (q + 1) ^ 2)) :
    ((q + 1) * k - b - q) ^ 2 + ((q + 1) * t - a - q) ^ 2 ≤ q ^ 2 * (q ^ 2 + 1 - a - b) := by
  nlinarith [h]

/-- The equality core of Lemma 3.2. -/
lemma homog_core {q k t a b : ℤ}
    (h : (q + 1) * ((b - k) ^ 2 + q * k ^ 2 + q * t ^ 2 + (a - t) ^ 2) = q * (a * (a + q) + b * (b + q))) :
    ((q + 1) * k - b) ^ 2 + ((q + 1) * t - a) ^ 2 = q ^ 2 * (a + b) := by
  nlinarith [h]

lemma homog_core' {q k t a b : ℤ}
    (h : (q + 1) * ((a + q - t) ^ 2 + (b + q - k) ^ 2 + q * t ^ 2 + q * k ^ 2) =
        q * (a * (a + q) + b * (b + q) + q * (q + 1) ^ 2)) :
    ((q + 1) * k - b - q) ^ 2 + ((q + 1) * t - a - q) ^ 2 = q ^ 2 * (q ^ 2 + 1 - a - b) := by
  nlinarith [h]

/-- Cauchy--Schwarz for `q` integers (the erased pencil sum, card `q`). -/
lemma cs_erase {α : Type} [Fintype α] [DecidableEq α] (s : Finset α) (a : α)
    (f : α → ℤ) (hcard : (s.erase a).card = q) :
    (∑ x ∈ s.erase a, f x) ^ 2 ≤ (q : ℤ) * (∑ x ∈ s.erase a, (f x) ^ 2) := by
  have h := Finset.sum_mul_sq_le_sq_mul_sq (s.erase a) f (fun _ => (1 : ℤ))
  simp only [mul_one, one_pow, Finset.sum_const, nsmul_eq_mul, mul_one] at h
  rw [hcard] at h
  simpa [mul_comm] using h

/-- Proposition 3.3, first inequality: if `p(P,π) ≤ q` then
`(s_P - x)² + (n_π - x)² ≤ q² x`. -/
theorem flag_ineq {P : S.Pt} {h : S.Plane} (hP : S.ptInPlane P h) (hp : D.p P h ≤ (q : ℤ)) :
    ((D.s P : ℤ) - D.x) ^ 2 + ((D.n h : ℤ) - D.x) ^ 2 ≤ (q : ℤ) ^ 2 * D.x := by
  have hq := S.hq
  have hnot : ∃ l ∈ S.flagLines P h, D.chi l = 0 := by
    by_contra hcon
    push_neg at hcon
    have hge : (q : ℤ) + 1 ≤ D.p P h := by
      have hcard : (S.flagLines P h).card = q + 1 := S.card_flagLines' h P hP
      have hsum : ((S.flagLines P h).card : ℤ) ≤ ∑ l ∈ S.flagLines P h, D.chi l := by
        have h := Finset.card_nsmul_le_sum (S.flagLines P h) D.chi (1 : ℤ) (fun l hl => by
          rcases D.chi01 l with h0 | h1
          · exact absurd h0 (hcon l hl)
          · omega)
        simpa using h
      have hc : ((S.flagLines P h).card : ℤ) = (q : ℤ) + 1 := by rw [hcard]; push_cast; ring
      rw [hc] at hsum
      unfold CLData.p
      exact hsum
    omega
  obtain ⟨l, hl, hl0⟩ := hnot
  have hPl : S.onLine P l := (S.mem_flagLines.mp hl).1
  have hlh : S.inPlane l h := (S.mem_flagLines.mp hl).2
  have hkl : (∑ Q ∈ S.ptsOn l, D.k Q) = D.nh := by
    have h1 := D.pot_line_k l
    rw [hl0] at h1
    simpa using h1
  have htl : (∑ h' ∈ S.planesThrough l, D.t h') = (D.x - D.nh) := by
    have h1 := D.pot_line_t l
    rw [hl0] at h1
    simpa using h1
  have hPmem : P ∈ S.ptsOn l := (S.mem_ptsOn).mpr hPl
  have hhhmem : h ∈ S.planesThrough l := (S.mem_planesThrough).mpr hlh
  have hkP : D.k P + ∑ Q ∈ (S.ptsOn l).erase P, D.k Q = D.nh := by
    rw [Finset.add_sum_erase (S.ptsOn l) D.k hPmem]; exact hkl
  have htP : D.t h + ∑ h' ∈ (S.planesThrough l).erase h, D.t h' = (D.x - D.nh) := by
    rw [Finset.add_sum_erase (S.planesThrough l) D.t hhhmem]; exact htl
  have hcardP : ((S.ptsOn l).erase P).card = q := by
    rw [Finset.card_erase_of_mem hPmem, S.card_ptsOn]; omega
  have hcardh : ((S.planesThrough l).erase h).card = q := by
    rw [Finset.card_erase_of_mem hhhmem, S.card_planesThrough]; omega
  have hcsK := cs_erase (S.ptsOn l) P D.k hcardP
  have hcsT := cs_erase (S.planesThrough l) h D.t hcardh
  have hpencil := D.pencil_identity l
  rw [hl0] at hpencil
  simp only [mul_zero, add_zero] at hpencil
  have hsplitK : (∑ Q ∈ S.ptsOn l, (D.k Q) ^ 2) = (D.k P) ^ 2 + ∑ Q ∈ (S.ptsOn l).erase P, (D.k Q) ^ 2 := by
    rw [← Finset.add_sum_erase (S.ptsOn l) (fun Q => (D.k Q) ^ 2) hPmem]
  have hsplitT : (∑ h' ∈ S.planesThrough l, (D.t h') ^ 2) =
      (D.t h) ^ 2 + ∑ h' ∈ (S.planesThrough l).erase h, (D.t h') ^ 2 := by
    rw [← Finset.add_sum_erase (S.planesThrough l) (fun h' => (D.t h') ^ 2) hhhmem]
  let a : ℤ := D.x - D.nh
  let b : ℤ := D.nh
  have hut : ((q : ℤ) + 1) * ((b - D.k P) ^ 2 + (q : ℤ) * (D.k P) ^ 2 + (q : ℤ) * (D.t h) ^ 2 +
      (a - D.t h) ^ 2) ≤ (q : ℤ) * (a * (a + (q : ℤ)) + b * (b + (q : ℤ))) := by
    have hK : (q : ℤ) * (∑ Q ∈ (S.ptsOn l).erase P, (D.k Q) ^ 2) ≥ (b - D.k P) ^ 2 := by
      have hsumK : (∑ Q ∈ (S.ptsOn l).erase P, D.k Q) = b - D.k P := by
        dsimp [b]; linarith [hkP]
      have hcs := hcsK
      rw [hsumK] at hcs
      linarith [hcs]
    have hT : (q : ℤ) * (∑ h' ∈ (S.planesThrough l).erase h, (D.t h') ^ 2) ≥ (a - D.t h) ^ 2 := by
      have hsumT : (∑ h' ∈ (S.planesThrough l).erase h, D.t h') = a - D.t h := by
        dsimp [a]; linarith [htP]
      have hcs := hcsT
      rw [hsumT] at hcs
      linarith [hcs]
    have hpk := hpencil
    rw [hsplitK, hsplitT] at hpk
    have hqa : (q : ℤ) * (a * (a + (q : ℤ)) + b * (b + (q : ℤ))) =
        (q : ℤ) * (((q : ℤ) + 1) * ((D.t h) ^ 2 + (D.k P) ^ 2 +
          (∑ h' ∈ (S.planesThrough l).erase h, (D.t h') ^ 2) +
          (∑ Q ∈ (S.ptsOn l).erase P, (D.k Q) ^ 2))) := by
      rw [← hpk]; ring
    nlinarith [hK, hT, hqa, hpk]
  have hk_eq : ((q : ℤ) + 1) * D.k P - D.nh = D.s P - D.x := by
    have h1 := D.k_spec P; linarith
  have ht_eq : ((q : ℤ) + 1) * D.t h - (D.x - D.nh) = D.n h - D.x := by
    have h1 := D.t_spec h; linarith
  have hcore := flag_ineq_core hut
  rw [show (D.x - D.nh) + D.nh = D.x from by ring] at hcore
  rw [hk_eq, ht_eq] at hcore
  exact hcore

/-- Proposition 3.3, second inequality: if `p(P,π) ≥ 1` then
`(s_P - x - q)² + (n_π - x - q)² ≤ q²(q² + 1 - x)`. -/
theorem flag_ineq' {P : S.Pt} {h : S.Plane} (_hP : S.ptInPlane P h) (hp : 1 ≤ D.p P h) :
    ((D.s P : ℤ) - D.x - q) ^ 2 + ((D.n h : ℤ) - D.x - q) ^ 2 ≤
      (q : ℤ) ^ 2 * ((q : ℤ) ^ 2 + 1 - D.x) := by
  have hq := S.hq
  have hnot : ∃ l ∈ S.flagLines P h, D.chi l = 1 := by
    by_contra hcon
    push_neg at hcon
    have hle : D.p P h ≤ 0 := by
      unfold CLData.p
      have hsum : (∑ l ∈ S.flagLines P h, D.chi l) ≤ ∑ l ∈ S.flagLines P h, (0 : ℤ) := by
        refine Finset.sum_le_sum ?_
        intro l hl
        rcases D.chi01 l with h0 | h1
        · omega
        · exact absurd h1 (hcon l hl)
      simpa using hsum
    omega
  obtain ⟨l, hl, hl1⟩ := hnot
  have hPl : S.onLine P l := (S.mem_flagLines.mp hl).1
  have hlh : S.inPlane l h := (S.mem_flagLines.mp hl).2
  have hkl : (∑ Q ∈ S.ptsOn l, D.k Q) = D.nh + q := by
    have h1 := D.pot_line_k l
    rw [hl1] at h1
    simpa [mul_one] using h1
  have htl : (∑ h' ∈ S.planesThrough l, D.t h') = (D.x - D.nh + q) := by
    have h1 := D.pot_line_t l
    rw [hl1] at h1
    simpa [mul_one] using h1
  have hPmem : P ∈ S.ptsOn l := (S.mem_ptsOn).mpr hPl
  have hhhmem : h ∈ S.planesThrough l := (S.mem_planesThrough).mpr hlh
  have hkP : D.k P + ∑ Q ∈ (S.ptsOn l).erase P, D.k Q = D.nh + q := by
    rw [Finset.add_sum_erase (S.ptsOn l) D.k hPmem]; exact hkl
  have htP : D.t h + ∑ h' ∈ (S.planesThrough l).erase h, D.t h' = (D.x - D.nh + q) := by
    rw [Finset.add_sum_erase (S.planesThrough l) D.t hhhmem]; exact htl
  have hcardP : ((S.ptsOn l).erase P).card = q := by
    rw [Finset.card_erase_of_mem hPmem, S.card_ptsOn]; omega
  have hcardh : ((S.planesThrough l).erase h).card = q := by
    rw [Finset.card_erase_of_mem hhhmem, S.card_planesThrough]; omega
  have hcsK := cs_erase (S.ptsOn l) P D.k hcardP
  have hcsT := cs_erase (S.planesThrough l) h D.t hcardh
  have hpencil := D.pencil_identity l
  rw [hl1] at hpencil
  simp only [mul_one] at hpencil
  have hsplitK : (∑ Q ∈ S.ptsOn l, (D.k Q) ^ 2) = (D.k P) ^ 2 + ∑ Q ∈ (S.ptsOn l).erase P, (D.k Q) ^ 2 := by
    rw [← Finset.add_sum_erase (S.ptsOn l) (fun Q => (D.k Q) ^ 2) hPmem]
  have hsplitT : (∑ h' ∈ S.planesThrough l, (D.t h') ^ 2) =
      (D.t h) ^ 2 + ∑ h' ∈ (S.planesThrough l).erase h, (D.t h') ^ 2 := by
    rw [← Finset.add_sum_erase (S.planesThrough l) (fun h' => (D.t h') ^ 2) hhhmem]
  let a : ℤ := D.x - D.nh
  let b : ℤ := D.nh
  have hut : ((q : ℤ) + 1) * ((a + q - D.t h) ^ 2 + (b + q - D.k P) ^ 2 +
      (q : ℤ) * (D.t h) ^ 2 + (q : ℤ) * (D.k P) ^ 2) ≤
      (q : ℤ) * (a * (a + (q : ℤ)) + b * (b + (q : ℤ)) + (q : ℤ) * ((q : ℤ) + 1) ^ 2) := by
    have hK : (q : ℤ) * (∑ Q ∈ (S.ptsOn l).erase P, (D.k Q) ^ 2) ≥ (b + q - D.k P) ^ 2 := by
      have hsumK : (∑ Q ∈ (S.ptsOn l).erase P, D.k Q) = b + q - D.k P := by
        dsimp [b]; linarith [hkP]
      have hcs := hcsK
      rw [hsumK] at hcs
      linarith [hcs]
    have hT : (q : ℤ) * (∑ h' ∈ (S.planesThrough l).erase h, (D.t h') ^ 2) ≥ (a + q - D.t h) ^ 2 := by
      have hsumT : (∑ h' ∈ (S.planesThrough l).erase h, D.t h') = a + q - D.t h := by
        dsimp [a]; linarith [htP]
      have hcs := hcsT
      rw [hsumT] at hcs
      linarith [hcs]
    have hpk := hpencil
    rw [hsplitK, hsplitT] at hpk
    have hqa : (q : ℤ) * (a * (a + (q : ℤ)) + b * (b + (q : ℤ)) + (q : ℤ) * ((q : ℤ) + 1) ^ 2) =
        (q : ℤ) * (((q : ℤ) + 1) * ((D.t h) ^ 2 + (D.k P) ^ 2 +
          (∑ h' ∈ (S.planesThrough l).erase h, (D.t h') ^ 2) +
          (∑ Q ∈ (S.ptsOn l).erase P, (D.k Q) ^ 2))) := by
      rw [← hpk]; ring
    nlinarith [hK, hT, hqa, hpk]
  have hk_eq : ((q : ℤ) + 1) * D.k P - D.nh - q = D.s P - D.x - q := by
    have h1 := D.k_spec P; linarith
  have ht_eq : ((q : ℤ) + 1) * D.t h - (D.x - D.nh) - q = D.n h - D.x - q := by
    have h1 := D.t_spec h; linarith
  have hcore := flag_ineq_core' hut
  dsimp only [a, b] at hcore
  have hab : ((q : ℤ) ^ 2 + 1 - (D.x - D.nh) - D.nh) = ((q : ℤ) ^ 2 + 1 - D.x) := by ring
  rw [hab] at hcore
  rw [hk_eq, ht_eq] at hcore
  exact hcore

/-- Lemma 3.2: a homogeneous line gives the Diophantine equality.
If `k` is constant on the points of `ℓ` other than `P` and `t` is constant on the planes
through `ℓ` other than `π`, then `(s_P - x)² + (n_π - x)² = q² x` when `ℓ ∉ L`, and
`(s_P - x - q)² + (n_π - x - q)² = q²(q² + 1 - x)` when `ℓ ∈ L`. -/
theorem homog_equation {P : S.Pt} {h : S.Plane} {l : S.Line} (_hP : S.ptInPlane P h)
    (hPl : S.onLine P l) (hlh : S.inPlane l h)
    (κ τ : ℤ)
    (hk : ∀ Q ∈ S.ptsOn l, Q ≠ P → D.k Q = κ)
    (ht : ∀ h' ∈ S.planesThrough l, h' ≠ h → D.t h' = τ) :
    (D.chi l = 1 → ((D.s P : ℤ) - D.x - q) ^ 2 + ((D.n h : ℤ) - D.x - q) ^ 2 =
      (q : ℤ) ^ 2 * ((q : ℤ) ^ 2 + 1 - D.x)) ∧
    (D.chi l = 0 → ((D.s P : ℤ) - D.x) ^ 2 + ((D.n h : ℤ) - D.x) ^ 2 = (q : ℤ) ^ 2 * D.x) := by
  have hq := S.hq
  have hPmem : P ∈ S.ptsOn l := (S.mem_ptsOn).mpr hPl
  have hhhmem : h ∈ S.planesThrough l := (S.mem_planesThrough).mpr hlh
  have hcardP : ((S.ptsOn l).erase P).card = q := by
    rw [Finset.card_erase_of_mem hPmem, S.card_ptsOn]; omega
  have hcardh : ((S.planesThrough l).erase h).card = q := by
    rw [Finset.card_erase_of_mem hhhmem, S.card_planesThrough]; omega
  have hsplitK : (∑ Q ∈ S.ptsOn l, (D.k Q) ^ 2) = (D.k P) ^ 2 + ∑ Q ∈ (S.ptsOn l).erase P, (D.k Q) ^ 2 := by
    rw [← Finset.add_sum_erase (S.ptsOn l) (fun Q => (D.k Q) ^ 2) hPmem]
  have hsplitT : (∑ h' ∈ S.planesThrough l, (D.t h') ^ 2) =
      (D.t h) ^ 2 + ∑ h' ∈ (S.planesThrough l).erase h, (D.t h') ^ 2 := by
    rw [← Finset.add_sum_erase (S.planesThrough l) (fun h' => (D.t h') ^ 2) hhhmem]
  have hKsq : (∑ Q ∈ (S.ptsOn l).erase P, (D.k Q) ^ 2) = (q : ℤ) * κ ^ 2 := by
    have h1 : ∀ Q ∈ (S.ptsOn l).erase P, (D.k Q) ^ 2 = κ ^ 2 := by
      intro Q hQ
      rw [hk Q (Finset.mem_of_mem_erase hQ) (Finset.mem_erase.mp hQ).1]
    rw [Finset.sum_congr rfl h1, Finset.sum_const, nsmul_eq_mul, hcardP]
  have hTsq : (∑ h' ∈ (S.planesThrough l).erase h, (D.t h') ^ 2) = (q : ℤ) * τ ^ 2 := by
    have h1 : ∀ h' ∈ (S.planesThrough l).erase h, (D.t h') ^ 2 = τ ^ 2 := by
      intro h' hh'
      rw [ht h' (Finset.mem_of_mem_erase hh') (Finset.mem_erase.mp hh').1]
    rw [Finset.sum_congr rfl h1, Finset.sum_const, nsmul_eq_mul, hcardh]
  have hKsum : (∑ Q ∈ (S.ptsOn l).erase P, D.k Q) = (q : ℤ) * κ := by
    have h1 : ∀ Q ∈ (S.ptsOn l).erase P, D.k Q = κ := by
      intro Q hQ; exact hk Q (Finset.mem_of_mem_erase hQ) (Finset.mem_erase.mp hQ).1
    rw [Finset.sum_congr rfl h1, Finset.sum_const, nsmul_eq_mul, hcardP]
  have hTsum : (∑ h' ∈ (S.planesThrough l).erase h, D.t h') = (q : ℤ) * τ := by
    have h1 : ∀ h' ∈ (S.planesThrough l).erase h, D.t h' = τ := by
      intro h' hh'; exact ht h' (Finset.mem_of_mem_erase hh') (Finset.mem_erase.mp hh').1
    rw [Finset.sum_congr rfl h1, Finset.sum_const, nsmul_eq_mul, hcardh]
  constructor
  · intro hl1
    have hkl := D.pot_line_k l
    rw [hl1] at hkl
    have hkP : D.k P + (q : ℤ) * κ = D.nh + q := by
      rw [← hKsum, Finset.add_sum_erase (S.ptsOn l) D.k hPmem]
      simpa [mul_one] using hkl
    have htl := D.pot_line_t l
    rw [hl1] at htl
    have htP : D.t h + (q : ℤ) * τ = (D.x - D.nh + q) := by
      rw [← hTsum, Finset.add_sum_erase (S.planesThrough l) D.t hhhmem]
      simpa [mul_one] using htl
    have hpen := D.pencil_identity l
    rw [hl1] at hpen
    simp only [mul_one] at hpen
    rw [hsplitK, hsplitT, hKsq, hTsq] at hpen
    let a : ℤ := D.x - D.nh
    let b : ℤ := D.nh
    have hq1 : ((q : ℤ) + 1) * ((q : ℤ) * κ ^ 2 + (q : ℤ) * τ ^ 2 + (D.k P) ^ 2 + (D.t h) ^ 2) =
        a * (a + (q : ℤ)) + b * (b + (q : ℤ)) + (q : ℤ) * ((q : ℤ) + 1) ^ 2 := by
      dsimp [a, b]; linarith [hpen]
    have hqk : (q : ℤ) * κ = b + q - D.k P := by dsimp [b]; linarith [hkP]
    have hqt : (q : ℤ) * τ = a + q - D.t h := by dsimp [a]; linarith [htP]
    have hqne : (q : ℤ) ≠ 0 := by omega
    have hcancel : ((q : ℤ) + 1) * ((a + q - D.t h) ^ 2 + (b + q - D.k P) ^ 2 +
        (q : ℤ) * (D.t h) ^ 2 + (q : ℤ) * (D.k P) ^ 2) =
        (q : ℤ) * (a * (a + (q : ℤ)) + b * (b + (q : ℤ)) + (q : ℤ) * ((q : ℤ) + 1) ^ 2) := by
      apply mul_left_cancel₀ hqne
      calc (q : ℤ) * (((q : ℤ) + 1) * ((a + q - D.t h) ^ 2 + (b + q - D.k P) ^ 2 +
            (q : ℤ) * (D.t h) ^ 2 + (q : ℤ) * (D.k P) ^ 2))
          = (q : ℤ) * ((q : ℤ) * (((q : ℤ) + 1) * ((q : ℤ) * κ ^ 2 + (q : ℤ) * τ ^ 2 +
              (D.k P) ^ 2 + (D.t h) ^ 2))) := by
              rw [← hqk, ← hqt]; ring
        _ = (q : ℤ) * ((q : ℤ) * (a * (a + (q : ℤ)) + b * (b + (q : ℤ)) +
              (q : ℤ) * ((q : ℤ) + 1) ^ 2)) := by rw [hq1]
    have hcore := homog_core' (q := (q : ℤ)) (k := D.k P) (t := D.t h) (a := a) (b := b) hcancel
    dsimp only [a, b] at hcore
    have hk_eq : ((q : ℤ) + 1) * D.k P - D.nh - q = D.s P - D.x - q := by
      have h1 := D.k_spec P; linarith
    have ht_eq : ((q : ℤ) + 1) * D.t h - (D.x - D.nh) - q = D.n h - D.x - q := by
      have h1 := D.t_spec h; linarith
    have hab : ((q : ℤ) ^ 2 + 1 - (D.x - D.nh) - D.nh) = ((q : ℤ) ^ 2 + 1 - D.x) := by ring
    rw [hab] at hcore
    rw [hk_eq, ht_eq] at hcore
    exact hcore
  · intro hl0
    have hkl := D.pot_line_k l
    rw [hl0] at hkl
    have hkP : D.k P + (q : ℤ) * κ = D.nh := by
      rw [← hKsum, Finset.add_sum_erase (S.ptsOn l) D.k hPmem]
      simpa using hkl
    have htl := D.pot_line_t l
    rw [hl0] at htl
    have htP : D.t h + (q : ℤ) * τ = (D.x - D.nh) := by
      rw [← hTsum, Finset.add_sum_erase (S.planesThrough l) D.t hhhmem]
      simpa using htl
    have hpen := D.pencil_identity l
    rw [hl0] at hpen
    simp only [mul_zero, add_zero] at hpen
    rw [hsplitK, hsplitT, hKsq, hTsq] at hpen
    let a : ℤ := D.x - D.nh
    let b : ℤ := D.nh
    have hq1 : ((q : ℤ) + 1) * ((q : ℤ) * κ ^ 2 + (q : ℤ) * τ ^ 2 + (D.k P) ^ 2 + (D.t h) ^ 2) =
        a * (a + (q : ℤ)) + b * (b + (q : ℤ)) := by
      dsimp [a, b]; linarith [hpen]
    have hqk : (q : ℤ) * κ = b - D.k P := by dsimp [b]; linarith [hkP]
    have hqt : (q : ℤ) * τ = a - D.t h := by dsimp [a]; linarith [htP]
    have hqne : (q : ℤ) ≠ 0 := by omega
    have hcancel : ((q : ℤ) + 1) * ((b - D.k P) ^ 2 + (q : ℤ) * (D.k P) ^ 2 +
        (q : ℤ) * (D.t h) ^ 2 + (a - D.t h) ^ 2) =
        (q : ℤ) * (a * (a + (q : ℤ)) + b * (b + (q : ℤ))) := by
      apply mul_left_cancel₀ hqne
      calc (q : ℤ) * (((q : ℤ) + 1) * ((b - D.k P) ^ 2 + (q : ℤ) * (D.k P) ^ 2 +
            (q : ℤ) * (D.t h) ^ 2 + (a - D.t h) ^ 2))
          = (q : ℤ) * ((q : ℤ) * (((q : ℤ) + 1) * ((q : ℤ) * κ ^ 2 + (q : ℤ) * τ ^ 2 +
              (D.k P) ^ 2 + (D.t h) ^ 2))) := by
              rw [← hqk, ← hqt]; ring
        _ = (q : ℤ) * ((q : ℤ) * (a * (a + (q : ℤ)) + b * (b + (q : ℤ)))) := by rw [hq1]
    have hcore := homog_core (q := (q : ℤ)) (k := D.k P) (t := D.t h) (a := a) (b := b) hcancel
    dsimp only [a, b] at hcore
    have hk_eq : ((q : ℤ) + 1) * D.k P - D.nh = D.s P - D.x := by
      have h1 := D.k_spec P; linarith
    have ht_eq : ((q : ℤ) + 1) * D.t h - (D.x - D.nh) = D.n h - D.x := by
      have h1 := D.t_spec h; linarith
    rw [show (D.x - D.nh) + D.nh = D.x from by ring] at hcore
    rw [hk_eq, ht_eq] at hcore
    exact hcore

/-- Lemma 5.1: the number of class lines meeting two skew lines is `x + q(χ₁ + χ₂)`. -/
theorem transversal_count {l1 l2 : S.Line}
    (hskew : ∀ P, S.onLine P l1 → ¬ S.onLine P l2) :
    (((univ : Finset S.Line).filter (fun l => (∃ P ∈ S.ptsOn l1, S.onLine P l) ∧
        (∃ Q ∈ S.ptsOn l2, S.onLine Q l) ∧ D.chi l = 1)).card : ℤ)
      = D.x + (q : ℤ) * (D.chi l1 + D.chi l2) := by
  classical
  have hq := S.hq
  have hex : ∀ P : S.Pt, ∃ h : S.Plane, S.inPlane l2 h ∧ (P ∈ S.ptsOn l1 → S.ptInPlane P h) := by
    intro P
    by_cases hP : P ∈ S.ptsOn l1
    · have hPn : ¬ S.onLine P l2 := hskew P (S.mem_ptsOn.mp hP)
      obtain ⟨h, hh, hh2⟩ := S.unique_plane l2 P hPn
      exact ⟨h, hh.1, fun _ => hh.2⟩
    · have hcard : 0 < (S.planesThrough l2).card := by rw [S.card_planesThrough]; omega
      obtain ⟨h, hh⟩ := Finset.card_pos.mp hcard
      exact ⟨h, (S.mem_planesThrough).mp hh, fun h' => absurd h' hP⟩
  let phi : S.Pt → S.Plane := fun P => Classical.choose (hex P)
  have phi_in : ∀ P ∈ S.ptsOn l1, S.inPlane l2 (phi P) := fun P _ =>
    (Classical.choose_spec (hex P)).1
  have phi_pt : ∀ P ∈ S.ptsOn l1, S.ptInPlane P (phi P) := fun P hP =>
    (Classical.choose_spec (hex P)).2 hP
  let B : Finset S.Line := (univ : Finset S.Line).filter (fun l =>
    (∃ P ∈ S.ptsOn l1, S.onLine P l) ∧ (∃ Q ∈ S.ptsOn l2, S.onLine Q l) ∧ D.chi l = 1)
  let Sp : S.Pt → Finset S.Line := fun P => (S.flagLines P (phi P)).filter (fun l => D.chi l = 1)
  have hfacP : ∀ P : S.Pt, P ∈ S.ptsOn l1 → P ∉ S.ptsOn l2 := by
    intro P hP hP2
    exact hskew P (S.mem_ptsOn.mp hP) (S.mem_ptsOn.mp hP2)
  have hunion : B = (S.ptsOn l1).biUnion Sp := by
    ext l
    constructor
    · intro hl
      simp only [B, Finset.mem_filter, Finset.mem_univ, true_and] at hl
      obtain ⟨⟨P, hP, hPl⟩, ⟨Q, hQ, hQl⟩, hl1⟩ := hl
      refine Finset.mem_biUnion.mpr ⟨P, hP, ?_⟩
      rw [Finset.mem_filter, mem_flagLines]
      exact ⟨⟨hPl, S.plane_convex (phi P) l P Q (fun hPQ => hfacP P hP (by rw [hPQ]; exact hQ))
        (phi_pt P hP) (S.line_le_plane l2 (phi P) Q (phi_in P hP) (S.mem_ptsOn.mp hQ)) hPl hQl⟩, hl1⟩
    · intro hl
      obtain ⟨P, hP, hlP⟩ := Finset.mem_biUnion.mp hl
      rw [Finset.mem_filter, mem_flagLines] at hlP
      obtain ⟨⟨hPl, hlphi⟩, hl1⟩ := hlP
      simp only [B, Finset.mem_filter, Finset.mem_univ, true_and]
      refine ⟨⟨P, hP, hPl⟩, ?_, hl1⟩
      have hphi_l2 : S.inPlane l2 (phi P) := phi_in P hP
      have hne : l ≠ l2 := by
        intro h; subst h
        exact hfacP P hP ((S.mem_ptsOn).mpr hPl)
      obtain ⟨Q, hQ1, hQ2⟩ := S.lines_in_plane_meet l l2 (phi P) hlphi hphi_l2 hne
      exact ⟨Q, (S.mem_ptsOn).mpr hQ1.2, hQ1.1⟩
  have hdisj : ((S.ptsOn l1 : Finset S.Pt) : Set S.Pt).PairwiseDisjoint Sp := by
    intro P hP P' hP' hne
    refine Finset.disjoint_left.mpr ?_
    intro l hl hl'
    simp only [Sp, Finset.mem_filter, mem_flagLines] at hl hl'
    obtain ⟨⟨hPl, hlphi⟩, _⟩ := hl
    obtain ⟨⟨hPl', _⟩, _⟩ := hl'
    have hl1 : l = l1 := by
      obtain ⟨m, hm, huniq⟩ := S.unique_line P P' hne
      have h1 : l = m := huniq l ⟨hPl, hPl'⟩
      have h2 : l1 = m := huniq l1 ⟨(S.mem_ptsOn.mp hP), (S.mem_ptsOn.mp hP')⟩
      rw [h1, ← h2]
    rw [hl1] at hlphi
    have hphi_l2 : S.inPlane l2 (phi P) := phi_in P hP
    have hne2 : l1 ≠ l2 := by
      intro h; subst h
      exact hfacP P hP ((S.mem_ptsOn).mpr (by rw [← hl1]; exact hPl))
    obtain ⟨Q, hQ1, hQ2⟩ := S.lines_in_plane_meet l1 l2 (phi P) hlphi hphi_l2 hne2
    exact hskew Q hQ1.1 hQ1.2
  have hcardB : (B.card : ℤ) = ∑ P ∈ S.ptsOn l1, ((Sp P).card : ℤ) := by
    rw [hunion, Finset.card_biUnion hdisj]
    push_cast
    rfl
  have hpcard : ∀ P ∈ S.ptsOn l1, ((Sp P).card : ℤ) = D.p P (phi P) := by
    intro P _
    simp only [Sp]
    have h1 : D.p P (phi P) = ∑ l ∈ S.flagLines P (phi P), (if D.chi l = 1 then (1 : ℤ) else 0) := by
      rw [show D.p P (phi P) = ∑ l ∈ S.flagLines P (phi P), D.chi l from rfl]
      refine Finset.sum_congr rfl ?_
      intro l _
      rcases D.chi01 l with h | h <;> simp [h]
    rw [h1]
    rw [← Finset.sum_filter (s := S.flagLines P (phi P)) (p := fun l => D.chi l = 1)
      (f := fun _ => (1 : ℤ))]
    rw [Finset.sum_const, nsmul_eq_mul, mul_one]
  rw [hcardB, Finset.sum_congr rfl hpcard]
  have hpt : ∀ P ∈ S.ptsOn l1, D.p P (phi P) = D.k P + D.t (phi P) := by
    intro P hP; exact (D.pot_flag (phi_pt P hP)).symm
  rw [Finset.sum_congr rfl hpt, Finset.sum_add_distrib]
  have hk : (∑ P ∈ S.ptsOn l1, D.k P) = D.nh + (q : ℤ) * D.chi l1 := D.pot_line_k l1
  have ht_bij : (∑ P ∈ S.ptsOn l1, D.t (phi P)) = ∑ h ∈ S.planesThrough l2, D.t h := by
    refine Finset.sum_nbij (phi) ?_ ?_ ?_ ?_
    · intro P hP
      exact (S.mem_planesThrough).mpr (phi_in P hP)
    · intro P hP P' hP' hPP'
      by_contra hne
      have hlin : S.inPlane l1 (phi P) := by
        have hP'phi : S.ptInPlane P' (phi P) := by rw [hPP']; exact phi_pt P' hP'
        exact S.plane_convex (phi P) l1 P P' hne (phi_pt P hP) hP'phi
          (S.mem_ptsOn.mp hP) (S.mem_ptsOn.mp hP')
      have hne12 : l1 ≠ l2 := by
        intro h; subst h
        exact hfacP P hP hP
      obtain ⟨Q, hQ1, hQ2⟩ := S.lines_in_plane_meet l1 l2 (phi P) hlin (phi_in P hP) hne12
      exact hskew Q hQ1.1 hQ1.2
    · intro h hh
      obtain ⟨P, hPl1, hPh⟩ := S.line_meets_plane l1 h
      refine ⟨P, (S.mem_ptsOn).mpr hPl1, ?_⟩
      have hPn : ¬ S.onLine P l2 := hskew P hPl1
      obtain ⟨h0, hh0, huniq⟩ := S.unique_plane l2 P hPn
      have hPm : P ∈ S.ptsOn l1 := (S.mem_ptsOn).mpr hPl1
      have h1 : phi P = h0 := huniq (phi P) ⟨phi_in P hPm, phi_pt P hPm⟩
      have h2 : h = h0 := huniq h ⟨(S.mem_planesThrough).mp hh, hPh⟩
      rw [h1, h2]
    · intro P _
      rfl
  have ht : (∑ P ∈ S.ptsOn l1, D.t (phi P)) = (D.x - D.nh) + (q : ℤ) * D.chi l2 := by
    rw [ht_bij]; exact D.pot_line_t l2
  rw [hk, ht]
  ring

end CLPG3Q.Proj3.CLData

namespace CLPG3Q

/-- Theorem 6.2, congruence part: if `r` is prime, `r ∣ q² + 1` and `r ∣ x(q² + q + 1)`,
then `r ∣ x` (and hence `r ∣ q² + 1 - x`). -/
theorem d4_dvd {r q x : ℕ} (hr : r.Prime) (hq1 : r ∣ q ^ 2 + 1)
    (hx : r ∣ x * (q ^ 2 + q + 1)) : r ∣ x := by
  rcases hr.dvd_mul.mp hx with h | h
  · exact h
  · exfalso
    have hsub : (q ^ 2 + q + 1) - (q ^ 2 + 1) = q := by omega
    have hq : r ∣ q := by
      rw [← hsub]
      exact Nat.dvd_sub h hq1
    have hq2 : r ∣ q ^ 2 := by
      rw [pow_two]; exact dvd_mul_of_dvd_left hq q
    have h1 : r ∣ 1 := by
      have hsub2 : (q ^ 2 + 1) - q ^ 2 = 1 := by omega
      rw [← hsub2]
      exact Nat.dvd_sub hq1 hq2
    exact hr.not_dvd_one h1

/-- Theorem 6.3, arithmetic part: if `r` is prime and `r ∣ q² + q + 1`, then `r ∤ q + 1`. -/
theorem d3_not_dvd_q1 {r q : ℕ} (hr : r.Prime) (h : r ∣ q ^ 2 + q + 1) : ¬ r ∣ q + 1 := by
  intro h2
  have hq1 : q ^ 2 + q + 1 = q * (q + 1) + 1 := by ring
  rw [hq1] at h
  have hd : r ∣ q * (q + 1) := dvd_mul_of_dvd_right h2 q
  have h1 : r ∣ 1 := by
    have hsub : (q * (q + 1) + 1) - q * (q + 1) = 1 := by omega
    rw [← hsub]
    exact Nat.dvd_sub h hd
  exact hr.not_dvd_one h1

end CLPG3Q
