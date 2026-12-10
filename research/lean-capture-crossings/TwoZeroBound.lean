import Mathlib.Analysis.Calculus.LocalExtr.Rolle
import Mathlib.Analysis.Convex.Deriv
import Mathlib.Analysis.SpecialFunctions.ExpDeriv
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Set Filter
open scoped Topology
set_option warningAsError true

namespace FickRobin

/-- On the real positive half-line, three distinct points can be sorted. -/
def NoThreeAtLevel (f : ℝ → ℝ) (v : ℝ) : Prop :=
  ∀ ⦃x y z : ℝ⦄, 0 < x → x < y → y < z → f x = v → f y = v → f z = v → False

/-- A positive level of the response derivative ratio cannot meet its strictly
log-concave interval at three points. The nonpositive part is excluded. -/
theorem log_concave_no_three_at_level {r : ℝ → ℝ} {edge level : ℝ}
    (hlevel : 0 < level)
    (hstrict : StrictConcaveOn ℝ (Ioo 0 edge) (fun t ↦ Real.log (r t)))
    (htail : ∀ t ≥ edge, r t ≤ 0) :
    NoThreeAtLevel r level := by
  intro x y z hx hxy hyz hxv hyv hzv
  have hxz : x < z := hxy.trans hyz
  have hzedge : z < edge := lt_of_not_ge fun h ↦
    hlevel.not_ge (hzv ▸ htail z h)
  have hz : z ∈ Ioo 0 edge := ⟨hx.trans hxz, hzedge⟩
  have hx' : x ∈ Ioo 0 edge := ⟨hx, hxz.trans hzedge⟩
  let a := (z-y)/(z-x)
  let b := (y-x)/(z-x)
  have hden : 0 < z-x := sub_pos.mpr hxz
  have ha : 0 < a := div_pos (sub_pos.mpr hyz) hden
  have hb : 0 < b := div_pos (sub_pos.mpr hxy) hden
  have hab : a+b=1 := by
    dsimp [a,b]
    field_simp [hden.ne']
    ring
  have hy : a • x + b • z = y := by
    change a*x+b*z=y
    dsimp [a,b]
    field_simp [hden.ne']
    ring
  have hh := hstrict.2 hx' hz hxz.ne ha hb hab
  change a * Real.log (r x) + b * Real.log (r z) <
    Real.log (r (a • x + b • z)) at hh
  rw [hy, hxv, hyv, hzv, ← add_mul, hab, one_mul] at hh
  exact (lt_irrefl _ hh)

/-- Three strictly positive roots of f, and the root at zero, force three
distinct positive roots of its derivative. -/
theorem no_three_zeros_by_rolle {f df : ℝ → ℝ}
    (hc : ContinuousOn f (Ici 0)) (h0 : f 0 = 0)
    (hd : ∀ t > 0, HasDerivAt f (df t) t)
    (hdf : NoThreeAtLevel df 0) : NoThreeAtLevel f 0 := by
  intro x y z hx hxy hyz hx0 hy0 hz0
  have between : ∀ u v : ℝ, 0 ≤ u → u < v → f u = f v →
      ∃ c ∈ Ioo u v, df c = 0 := by
    intro u v hu huv heq
    exact exists_hasDerivAt_eq_zero huv
      (hc.mono (fun _ ht ↦ hu.trans ht.1)) heq
      (fun t ht ↦ hd t (hu.trans_lt ht.1))
  obtain ⟨a, ha, ha0⟩ := between 0 x le_rfl hx (h0.trans hx0.symm)
  obtain ⟨b, hb, hb0⟩ := between x y hx.le hxy (hx0.trans hy0.symm)
  obtain ⟨c, hc', hc0⟩ := between y z (hx.trans hxy).le hyz (hy0.trans hz0.symm)
  exact hdf ha.1 (ha.2.trans hb.1) (hb.2.trans hc'.1) ha0 hb0 hc0

/-- General two-zero bound as in merged PR #7. Model-specific first-mode
identity and strict log-concavity remain explicit mathematical inputs. -/
theorem physical_two_zero_bound
    {D dD G H g r : ℝ → ℝ} {edge level lam scale : ℝ}
    (hlevel : 0 < level) (hscale : scale ≠ 0)
    (hstrict : StrictConcaveOn ℝ (Ioo 0 edge) (fun t ↦ Real.log (r t)))
    (htail : ∀ t ≥ edge, r t ≤ 0)
    (hGc : ContinuousOn G (Ici 0)) (hHc : ContinuousOn H (Ici 0))
    (hG0 : G 0 = 0) (hH0 : H 0 = 0)
    (hG : ∀ t > 0, HasDerivAt G (g t) t)
    (hH : ∀ t > 0, HasDerivAt H (g t * r t) t)
    (hgp : ∀ t > 0, 0 < g t)
    (hDc : ContinuousOn D (Ici 0)) (hD0 : D 0 = 0)
    (hD : ∀ t > 0, HasDerivAt D (dD t) t)
    (hfirst : ∀ t > 0, dD t + lam * D t = scale * (H t - level * G t)) :
    NoThreeAtLevel D 0 := by
  let F := fun t ↦ H t - level * G t
  let dF := fun t ↦ g t * (r t - level)
  have hF : ∀ t > 0, HasDerivAt F (dF t) t := by
    intro t ht
    convert (hH t ht).sub ((hG t ht).const_mul level) using 1
    dsimp [dF]
    ring
  have hr := log_concave_no_three_at_level hlevel hstrict htail
  have hdF : NoThreeAtLevel dF 0 := by
    have hz : ∀ t > 0, dF t = 0 → r t = level := by
      intro t ht h
      exact sub_eq_zero.mp ((mul_eq_zero.mp h).resolve_left (hgp t ht).ne')
    intro x y z hx hxy hyz hx0 hy0 hz0
    exact hr hx hxy hyz (hz x hx hx0) (hz y (hx.trans hxy) hy0)
      (hz z ((hx.trans hxy).trans hyz) hz0)
  have hFno : NoThreeAtLevel F 0 :=
    no_three_zeros_by_rolle (hHc.sub (continuousOn_const.mul hGc))
      (by simp [F, hG0, hH0]) hF hdF
  let Y := fun t ↦ Real.exp (lam*t) * D t
  let dY := fun t ↦ Real.exp (lam*t) * (scale * F t)
  have hY : ∀ t > 0, HasDerivAt Y (dY t) t := by
    intro t ht
    have he := (((hasDerivAt_id t).const_mul lam).exp)
    convert he.mul (hD t ht) using 1
    · rfl
    · dsimp [dY,F]
      rw [← hfirst t ht]
      ring
  have hdY : NoThreeAtLevel dY 0 := by
    have hz : ∀ t, dY t = 0 → F t = 0 := by
      intro t h
      exact (mul_eq_zero.mp ((mul_eq_zero.mp h).resolve_left (Real.exp_pos _).ne')).resolve_left hscale
    intro x y z hx hxy hyz hx0 hy0 hz0
    exact hFno hx hxy hyz (hz x hx0) (hz y hy0) (hz z hz0)
  have hE : Continuous (fun t : ℝ ↦ Real.exp (lam*t)) :=
    Real.continuous_exp.comp (continuous_const.mul continuous_id)
  have hnY : NoThreeAtLevel Y 0 := no_three_zeros_by_rolle
    (hE.continuousOn.mul hDc) (by simp [Y,hD0]) hY hdY
  intro x y z hx hxy hyz hx0 hy0 hz0
  exact hnY hx hxy hyz (by simp [Y,hx0]) (by simp [Y,hy0]) (by simp [Y,hz0])

/-- Bridge from the sign of the second derivative to the strict log-concavity
hypothesis of the positive-level lemma. -/
theorem strict_log_concave_of_negative_curvature {r k : ℝ → ℝ} {edge : ℝ}
    (hc : ContinuousOn (fun t ↦ Real.log (r t)) (Ioo 0 edge))
    (hd : ∀ t ∈ Ioo 0 edge, HasDerivAt (deriv (fun x ↦ Real.log (r x))) (k t) t)
    (hs : ∀ t ∈ Ioo 0 edge, k t < 0) :
    StrictConcaveOn ℝ (Ioo 0 edge) (fun t ↦ Real.log (r t)) := by
  apply strictConcaveOn_of_deriv2_neg' (convex_Ioo 0 edge) hc
  intro t ht
  change deriv (deriv (fun x ↦ Real.log (r x))) t < 0
  rw [(hd t ht).deriv]
  exact hs t ht

/-- The manuscript's first-mode limit supplies a finite negative time for the
conditional existence proof, without using the two numerical bracket signs. -/
theorem negative_first_mode_gives_negative_time {D : ℝ → ℝ} {lam c₁ bound : ℝ}
    (hc : 0 < c₁)
    (hlim : Tendsto (fun t ↦ Real.exp (lam*t) * D t) atTop (𝓝 (-c₁))) :
    ∃ t > bound, D t < 0 := by
  have hneg := hlim.eventually_lt_const (neg_neg_of_pos hc)
  obtain ⟨t, ht, htn⟩ := ((eventually_gt_atTop bound).and hneg).exists
  refine ⟨t, ht, ?_⟩
  by_contra! hp
  exact (not_lt_of_ge (mul_nonneg (Real.exp_pos (lam*t)).le hp)) htn

#print axioms strict_log_concave_of_negative_curvature
#print axioms negative_first_mode_gives_negative_time
#print axioms physical_two_zero_bound
#print axioms log_concave_no_three_at_level
#print axioms no_three_zeros_by_rolle

end FickRobin
