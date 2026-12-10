import TwoZeroBound
import FinalExact
import EndpointCertificate
import Mathlib.Tactic.NormNum

open Set Filter
open scoped Topology
set_option warningAsError true

namespace FickRobin

/-- Proposition 2.1 in the uploaded manuscript. Endpoint limits on r are
stronger than the tail sign and are not needed in the two Rolle steps. -/
theorem filtered_response_zero_count
    {F dF H PL r : ℝ → ℝ} {edge lam scale : ℝ}
    (hscale : 0 < scale)
    (hstrict : StrictConcaveOn ℝ (Ioo 0 edge) (fun t ↦ Real.log (r t)))
    (htail : ∀ t ≥ edge, r t ≤ 0)
    (hFc : ContinuousOn F (Ici 0)) (hHc : ContinuousOn H (Ici 0))
    (hF0 : F 0 = 0) (hH0 : H 0 = 0)
    (hdF : ∀ t > 0, HasDerivAt F (dF t) t)
    (hdH : ∀ t > 0, HasDerivAt H (PL t * (1 - r t)) t)
    (hPL : ∀ t > 0, 0 < PL t)
    (hfilter : ∀ t > 0, dF t + lam * F t = scale * H t) :
    NoThreeAtLevel F 0 := by
  have hlevels := log_concave_no_three_at_level (level := 1) (by norm_num) hstrict htail
  have hz : ∀ t > 0, PL t * (1 - r t) = 0 → r t = 1 := by
    intro t ht h
    exact (sub_eq_zero.mp ((mul_eq_zero.mp h).resolve_left (hPL t ht).ne')).symm
  have hdno : NoThreeAtLevel (fun t ↦ PL t * (1 - r t)) 0 := by
    intro x y z hx hxy hyz h1 h2 h3
    exact hlevels hx hxy hyz (hz x hx h1) (hz y (hx.trans hxy) h2) (hz z (hx.trans (hxy.trans hyz)) h3)
  have hno := no_three_zeros_by_rolle hHc hH0 hdH hdno
  let Y := fun t ↦ Real.exp (lam*t) * F t
  let dY := fun t ↦ Real.exp (lam*t) * (scale * H t)
  have hY : ∀ t > 0, HasDerivAt Y (dY t) t := by
    intro t ht
    have he := (((hasDerivAt_id t).const_mul lam).exp)
    convert he.mul (hdF t ht) using 1
    · rfl
    · dsimp [dY]
      rw [← hfilter t ht]
      ring
  have hyz : ∀ t, dY t = 0 → H t = 0 := by
    intro t h
    exact (mul_eq_zero.mp ((mul_eq_zero.mp h).resolve_left (Real.exp_pos _).ne')).resolve_left hscale.ne'
  have hydno : NoThreeAtLevel dY 0 := by
    intro x y z hx hxy hyz' h1 h2 h3
    exact hno hx hxy hyz' (hyz x h1) (hyz y h2) (hyz z h3)
  have hE : Continuous (fun t : ℝ ↦ Real.exp (lam*t)) :=
    Real.continuous_exp.comp (continuous_const.mul continuous_id)
  have hny : NoThreeAtLevel Y 0 := no_three_zeros_by_rolle
    (hE.continuousOn.mul hFc) (by simp [Y,hF0]) hY hydno
  intro x y z hx hxy hyz' h1 h2 h3
  exact hny hx hxy hyz' (by simp [Y,h1]) (by simp [Y,h2]) (by simp [Y,h3])

/-- The analytic implication in Theorem 6.3, pointwise in a parameter set.
Derivative, tail-sign and strict curvature certificates are inputs. -/
theorem uniform_filtered_two_zero_of_curvature {Θ : Type*} {Q : Set Θ}
    {F dF H PL r curv : Θ → ℝ → ℝ} {edge lam scale : Θ → ℝ}
    (hscale : ∀ θ ∈ Q, 0 < scale θ)
    (hlogc : ∀ θ ∈ Q, ContinuousOn (fun t ↦ Real.log (r θ t)) (Ioo 0 (edge θ)))
    (hcurv : ∀ θ ∈ Q, ∀ t ∈ Ioo 0 (edge θ),
      HasDerivAt (deriv (fun x ↦ Real.log (r θ x))) (curv θ t) t)
    (hneg : ∀ θ ∈ Q, ∀ t ∈ Ioo 0 (edge θ), curv θ t < 0)
    (htail : ∀ θ ∈ Q, ∀ t ≥ edge θ, r θ t ≤ 0)
    (hFc : ∀ θ ∈ Q, ContinuousOn (F θ) (Ici 0))
    (hHc : ∀ θ ∈ Q, ContinuousOn (H θ) (Ici 0))
    (hF0 : ∀ θ ∈ Q, F θ 0 = 0) (hH0 : ∀ θ ∈ Q, H θ 0 = 0)
    (hdF : ∀ θ ∈ Q, ∀ t > 0, HasDerivAt (F θ) (dF θ t) t)
    (hdH : ∀ θ ∈ Q, ∀ t > 0, HasDerivAt (H θ) (PL θ t * (1 - r θ t)) t)
    (hPL : ∀ θ ∈ Q, ∀ t > 0, 0 < PL θ t)
    (hfilter : ∀ θ ∈ Q, ∀ t > 0, dF θ t + lam θ * F θ t = scale θ * H θ t) :
    ∀ θ ∈ Q, NoThreeAtLevel (F θ) 0 := by
  intro θ hθ
  exact filtered_response_zero_count (hscale θ hθ)
    (strict_log_concave_of_negative_curvature (hlogc θ hθ) (hcurv θ hθ) (hneg θ hθ))
    (htail θ hθ) (hFc θ hθ) (hHc θ hθ) (hF0 θ hθ) (hH0 θ hθ)
    (hdF θ hθ) (hdH θ hθ) (hPL θ hθ) (hfilter θ hθ)

/-- Algebraic check of the static datum (3.2)–(3.3), not a derivation
of the PDE resolvent. -/
theorem benchmark_static_resistances :
    let QL : ℝ := 1/4 + (25/66)/25 + (4/33)/(1/4)
    let QR : ℝ := 1/4 + (1/2)/1
    QL = 3/4 ∧ QR = 3/4 ∧ QR/(QL+QR) = 1/2 ∧ QL/(QL+QR) = 1/2 := by
  norm_num

#print axioms filtered_response_zero_count
#print axioms uniform_filtered_two_zero_of_curvature
#print axioms benchmark_static_resistances

end FickRobin
