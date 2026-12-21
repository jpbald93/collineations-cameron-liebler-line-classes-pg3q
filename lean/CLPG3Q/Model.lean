import CLPG3Q.Potentials

/-!
# A concrete model: PG(3, 2), the empty class and a star class

`pg2 : Proj3 2` is the incidence structure of PG(3, 2). The 15 points are the nonzero vectors of
F_2^4, indexed `0..14` by the bit masks `1..15`; the 35 lines and 15 planes are given by their point
masks (a line is a 3-bit mask, a plane a 7-bit mask of the points it contains). Incidences are bit
tests on these masks, and every incidence requirement of `Proj3` is a finite decidable statement, closed by
`decide`. `pg2Empty : CLData pg2` is the empty class (`chi = 0`, `x = 0`, `w = 0`), and
`pg2Star P0 : CLData pg2` is the star of a point `P0` (the lines through `P0`, parameter `x = 1`,
weights the indicator of `P0`).

The theorems `exists_proj3`, `exists_class` and `exists_star_class` record what this gives: the
abstract structures of `CLPG3Q/Potentials.lean` are inhabited, and `CLData` carries both an empty class
and a class with non-zero characteristic function (the star of a point).
-/

namespace CLPG3Q.Model

open Finset

abbrev Pt2 := Fin 15
abbrev Line2 := Fin 35
abbrev Plane2 := Fin 15

/-- Point masks of the 35 lines of PG(3, 2). -/
def lineMasks : List Nat := [7, 25, 97, 385, 1537, 6145, 24577, 42, 82, 642, 1282, 10242, 20482, 76, 52, 1156, 772, 18436, 12292, 2184, 4360, 8712, 17416, 4240, 2320, 16912, 9232, 8352, 16672, 2592, 5152, 16576, 8512, 4672, 3136]

/-- Point masks of the 15 planes of PG(3, 2). -/
def planeMasks : List Nat := [127, 1927, 6553, 7777, 10922, 11602, 13132, 13492, 19252, 19660, 21202, 21802, 25057, 26137, 30727]

def lineMask (l : Line2) : Nat := lineMasks.getD l.val 0
def planeMask (h : Plane2) : Nat := planeMasks.getD h.val 0

/-- `P` lies on `l`: bit `P` of the line mask. -/
def pgOnLine (P : Pt2) (l : Line2) : Prop := ((lineMask l >>> P.val) &&& 1) = 1
/-- `l` lies in `h`: the line mask is contained in the plane mask. -/
def pgInPlane (l : Line2) (h : Plane2) : Prop := (lineMask l &&& planeMask h) = lineMask l
/-- `P` lies in `h`: bit `P` of the plane mask. -/
def pgPtInPlane (P : Pt2) (h : Plane2) : Prop := ((planeMask h >>> P.val) &&& 1) = 1

instance decOnLine : DecidableRel pgOnLine := fun P l => by unfold pgOnLine; infer_instance
instance decInPlane : DecidableRel pgInPlane := fun l h => by unfold pgInPlane; infer_instance
instance decPtInPlane : DecidableRel pgPtInPlane := fun P h => by unfold pgPtInPlane; infer_instance

set_option maxHeartbeats 2000000 in
/-- The projective 3-space PG(3, 2) as a `Proj3 2`. -/
def pg2 : Proj3 2 where
  hq := by decide
  Pt := Pt2
  Line := Line2
  Plane := Plane2
  planeExists := ⟨0⟩
  ptFintype := inferInstance
  lineFintype := inferInstance
  planeFintype := inferInstance
  ptDecEq := inferInstance
  lineDecEq := inferInstance
  planeDecEq := inferInstance
  onLine := pgOnLine
  inPlane := pgInPlane
  ptInPlane := pgPtInPlane
  onLineDec := decOnLine
  inPlaneDec := decInPlane
  ptInPlaneDec := decPtInPlane
  n_ptsOnLine := by decide
  n_linesThrough := by decide
  n_linesIn := by decide
  n_ptsInPlane := by decide
  n_planesThrough := by decide
  n_planesOf := by decide
  line_le_plane := by decide +kernel
  line_meets_plane := by decide +kernel
  plane_convex := by decide +kernel
  unique_line := by unfold ExistsUnique; decide +kernel
  unique_plane := by unfold ExistsUnique; decide +kernel
  planes_meet := by unfold ExistsUnique; decide +kernel
  lines_in_plane_meet := by unfold ExistsUnique; decide +kernel
  lines_through_pt_meet := by decide +kernel
  linesInPlaneThroughPt := by decide +kernel

/-- The empty class of PG(3, 2): no class lines, parameter `0`, zero weights. -/
def pg2Empty : Proj3.CLData pg2 where
  chi := fun _ => 0
  x := 0
  w := fun _ => 0
  chi01 := fun _ => Or.inl rfl
  rowspace := fun l => by simp
  size := by simp

/-- The abstract incidence structure is inhabited: PG(3, 2) is a `Proj3 2`. -/
theorem exists_proj3 : ∃ q, Nonempty (Proj3 q) := ⟨2, ⟨pg2⟩⟩

/-- The abstract class structure is inhabited: the empty class of PG(3, 2). -/
theorem exists_class : ∃ (q : Nat) (S : Proj3 q), Nonempty (Proj3.CLData S) := ⟨2, pg2, ⟨pg2Empty⟩⟩

/-! ### A class with non-zero characteristic function on `pg2`: the star of a point

The star of a point `P0` is the set of lines through `P0`: a class with parameter `x = 1` and weight
function the indicator of `P0`. It exercises the `rowspace` and `size` fields of `CLData` with a
non-zero characteristic function. -/

/-- The characteristic function of the star of `P0`: the lines through `P0`. -/
def starChi (P0 : Pt2) (l : Line2) : ℤ := if pgOnLine P0 l then 1 else 0

/-- The weights of the star of `P0`: the indicator of `P0`. -/
def starW (P0 : Pt2) (P : Pt2) : ℚ := if P = P0 then 1 else 0

/-- The star of `P0` in PG(3, 2): the lines through `P0`, parameter `x = 1`. -/
def pg2Star (P0 : Pt2) : Proj3.CLData pg2 where
  chi := starChi P0
  x := 1
  w := starW P0
  chi01 := fun l => by unfold starChi; split_ifs <;> simp
  rowspace := fun l => by
    show ((starChi P0 l : ℤ) : ℚ) = ∑ P ∈ (univ.filter (fun P : Pt2 => pgOnLine P l)), starW P0 P
    unfold starChi starW
    simp [Finset.sum_ite_eq']
  size := by
    show (∑ l : Line2, starChi P0 l) = 1 * ((2 : ℤ) ^ 2 + 2 + 1)
    have h : ∀ p : Pt2, (∑ l : Line2, (if pgOnLine p l then (1 : ℤ) else 0)) =
        1 * ((2 : ℤ) ^ 2 + 2 + 1) := by decide +kernel
    exact h P0

/-- The star of point `0` has parameter `x = 1`. -/
theorem pg2Star_x : (pg2Star 0).x = 1 := rfl

/-- The star of point `0` contains a line. -/
theorem pg2Star_line : ∃ l : Line2, (pg2Star 0).chi l = 1 := ⟨0, by decide⟩

/-- A star class exists: the star of point `0` in PG(3, 2), parameter `x = 1`. -/
theorem exists_star_class :
    ∃ (q : Nat) (S : Proj3 q) (D : Proj3.CLData S), D.x = 1 ∧ ∃ l, D.chi l = 1 :=
  ⟨2, pg2, pg2Star 0, rfl, (0 : Line2), by decide⟩

end CLPG3Q.Model
