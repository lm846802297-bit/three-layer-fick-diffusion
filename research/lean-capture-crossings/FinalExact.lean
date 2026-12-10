import OneCrossing
import TwoZeroBound

open Set Filter
open scoped Topology
set_option warningAsError true

namespace FickRobin

/-- The merged manuscript obtains existence from the first-mode limit rather
than the computed bracket. This statement takes the model-specific transfer
identity, one upward crossing of the ratio, and first-mode limit as inputs. -/
theorem unique_simple_reversal_from_first_mode
    {D dD G S : ℝ → ℝ} {lam turn c₁ : ℝ}
    (hlam : 0 < lam) (ht : 0 < turn)
    (hc : ContinuousOn D (Ici 0)) (h0 : D 0 = 0)
    (hd : ∀ t > 0, HasDerivAt D (dD t) t)
    (hG : ∀ t > 0, 0 < G t)
    (htr : ∀ t > 0, dD t + lam * D t = (lam/2) * G t * (1-S t))
    (hbelow : ∀ t ∈ Ioo 0 turn, S t < 1)
    (habove : ∀ t ∈ Ioi turn, 1 < S t)
    (hc₁ : 0 < c₁)
    (hlim : Tendsto (fun t ↦ Real.exp (lam*t) * D t) atTop (𝓝 (-c₁))) :
    ∃ t > 0, D t = 0 ∧ dD t < 0 ∧ ∀ z > 0, D z = 0 → z = t := by
  let Y := fun t ↦ Real.exp (lam*t) * D t
  have hE : Continuous (fun t : ℝ ↦ Real.exp (lam*t)) :=
    Real.continuous_exp.comp (continuous_const.mul continuous_id)
  have hYc : ContinuousOn Y (Icc 0 turn) :=
    hE.continuousOn.mul (hc.mono (fun _ hy ↦ hy.1))
  have hYmono : StrictMonoOn Y (Icc 0 turn) := by
    apply strictMonoOn_of_deriv_pos (convex_Icc 0 turn) hYc
    rw [interior_Icc]
    intro x hx
    have he := (((hasDerivAt_id x).const_mul lam).exp)
    have hder : HasDerivAt Y (Real.exp (lam*x) * ((lam/2)*G x*(1-S x))) x := by
      convert he.mul (hd x hx.1) using 1
      · rfl
      · rw [← htr x hx.1]
        simp only [id_eq]
        ring
    rw [hder.deriv]
    exact mul_pos (Real.exp_pos _) (mul_pos
      (mul_pos (by linarith) (hG x hx.1)) (sub_pos.mpr (hbelow x hx)))
  have hy0 : Y 0 = 0 := by simp [Y,h0]
  have hyl : 0 < Y turn := by
    simpa only [hy0] using hYmono ⟨le_rfl, ht.le⟩ ⟨ht.le, le_rfl⟩ ht
  have hDl : 0 < D turn := by
    by_contra! h
    exact hyl.not_ge (mul_nonpos_of_nonneg_of_nonpos (Real.exp_pos (lam*turn)).le h)
  obtain ⟨b, htb, hDb⟩ := negative_first_mode_gives_negative_time (bound := turn) hc₁ hlim
  obtain ⟨t, htb', ht0, hts, hu⟩ := one_simple_capture_reversal hlam ht ht htb
    hc h0 hd hG htr hbelow habove hDl hDb
  exact ⟨t, ht.trans htb'.1, ht0, hts, hu⟩

#print axioms unique_simple_reversal_from_first_mode
end FickRobin
