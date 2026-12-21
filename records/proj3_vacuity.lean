import CLPG3Q.Potentials

open Finset

namespace CLPG3Q

/-- The structure `Proj3` as stated is uninhabited: `plane_convex` has no distinctness hypothesis,
so applied to `P = Q` it forces every line through `P` in `h` to lie in `h`. -/
theorem proj3_false (q : Nat) (S : Proj3 q) : False := by
  obtain ⟨h0⟩ := S.planeExists
  have hne : (univ.filter (fun P => S.ptInPlane P h0)).Nonempty := by
    apply Finset.card_pos.mp
    rw [S.n_ptsInPlane h0]
    nlinarith [S.hq]
  obtain ⟨P, hP⟩ := hne
  rw [mem_filter] at hP
  have hPpt : S.ptInPlane P h0 := hP.2
  have hsub : (univ.filter (fun l => S.inPlane l h0 ∧ S.onLine P l)) ⊆ (univ.filter (fun l => S.onLine P l)) := by
    intro l hl
    simp only [mem_filter, mem_univ, true_and] at hl ⊢
    exact hl.2
  have hlt : (univ.filter (fun l => S.inPlane l h0 ∧ S.onLine P l)).card <
      (univ.filter (fun l => S.onLine P l)).card := by
    rw [S.n_linesThrough P, S.linesInPlaneThroughPt h0 P hPpt]
    nlinarith [S.hq]
  have hss : (univ.filter (fun l => S.inPlane l h0 ∧ S.onLine P l)) ⊂ (univ.filter (fun l => S.onLine P l)) :=
    Finset.ssubset_iff_subset_ne.mpr ⟨hsub, fun h => by rw [h] at hlt; exact lt_irrefl _ hlt⟩
  obtain ⟨l, hl, hlnot⟩ := Finset.exists_of_ssubset hss
  simp only [mem_filter, mem_univ, true_and] at hl hlnot
  exact absurd (S.plane_convex h0 l P P hPpt hPpt hl hl) (fun hin => hlnot ⟨hin, hl⟩)

theorem not_nonempty_proj3 (q : Nat) : ¬ Nonempty (Proj3 q) := fun ⟨S⟩ => proj3_false q S

end CLPG3Q
