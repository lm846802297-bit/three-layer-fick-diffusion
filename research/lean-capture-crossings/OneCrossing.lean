import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Analysis.SpecialFunctions.ExpDeriv
import Mathlib.Analysis.SpecialFunctions.Log.Deriv
import Mathlib.Analysis.Calculus.LocalExtr.Rolle
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Set Filter
open scoped Topology

set_option warningAsError true

namespace FickRobin

/-- A function starting at zero, with a strictly positive derivative before the
turn and a strictly negative derivative afterwards, has one simple positive-time
zero if it is negative at any later test point. -/
theorem one_simple_zero
    {Y dY : ℝ → ℝ} {turn a b : ℝ}
    (ht : 0 < turn) (ha : 0 < a) (hab : a < b)
    (hc : ContinuousOn Y (Ici 0)) (h0 : Y 0 = 0)
    (hd : ∀ x > 0, HasDerivAt Y (dY x) x)
    (hup : ∀ x ∈ Ioo 0 turn, 0 < dY x)
    (hdown : ∀ x ∈ Ioi turn, dY x < 0)
    (hleft : 0 < Y a) (hright : Y b < 0) :
    ∃ x ∈ Ioo a b, Y x = 0 ∧ dY x < 0 ∧
      ∀ z > 0, Y z = 0 → z = x := by
  have hinc : StrictMonoOn Y (Icc 0 turn) := by
    apply strictMonoOn_of_deriv_pos (convex_Icc 0 turn)
      (hc.mono (fun x hx ↦ hx.1))
    rw [interior_Icc]
    intro x hx
    rw [(hd x hx.1).deriv]
    exact hup x hx
  have hdec : StrictAntiOn Y (Ici turn) := by
    apply strictAntiOn_of_deriv_neg (convex_Ici turn)
      (hc.mono (fun x hx ↦ ht.le.trans hx))
    rw [interior_Ici]
    intro x hx
    rw [(hd x (ht.trans hx)).deriv]
    exact hdown x hx
  have hpos : ∀ z, 0 < z → z ≤ turn → 0 < Y z := by
    intro z hz hzt
    simpa only [h0] using hinc ⟨le_rfl, ht.le⟩ ⟨hz.le, hzt⟩ hz
  have hsurj := intermediate_value_Icc' hab.le
    (hc.mono (fun x hx ↦ ha.le.trans hx.1) : ContinuousOn Y (Icc a b))
  obtain ⟨x, hx, hzero⟩ := hsurj (show 0 ∈ Icc (Y b) (Y a) from ⟨hright.le, hleft.le⟩)
  have hax : a < x := lt_of_le_of_ne hx.1 (by
    rintro rfl
    linarith)
  have hxb : x < b := lt_of_le_of_ne hx.2 (by
    rintro rfl
    linarith)
  have hxpos := ha.trans hax
  have htx : turn < x := lt_of_not_ge (fun hx' ↦ (hpos x hxpos hx').ne' hzero)
  refine ⟨x, ⟨hax, hxb⟩, hzero, hdown x htx, ?_⟩
  intro z hz hz0
  have htz : turn < z := lt_of_not_ge (fun hz' ↦ (hpos z hz hz').ne' hz0)
  exact hdec.injOn htz.le htx.le (hz0.trans hzero.symm)

/-- Transfer to the physical difference D using the integrating factor.
The exact derivative identity and the two endpoint signs are inputs here. -/
theorem one_simple_capture_reversal
    {D dD G S : ℝ → ℝ} {lam turn a b : ℝ}
    (hlam : 0 < lam) (ht : 0 < turn) (ha : 0 < a) (hab : a < b)
    (hc : ContinuousOn D (Ici 0)) (h0 : D 0 = 0)
    (hd : ∀ t > 0, HasDerivAt D (dD t) t)
    (hG : ∀ t > 0, 0 < G t)
    (htransfer : ∀ t > 0, dD t + lam * D t = (lam / 2) * G t * (1 - S t))
    (hbelow : ∀ t ∈ Ioo 0 turn, S t < 1)
    (habove : ∀ t ∈ Ioi turn, 1 < S t)
    (hleft : 0 < D a) (hright : D b < 0) :
    ∃ x ∈ Ioo a b, D x = 0 ∧ dD x < 0 ∧
      ∀ z > 0, D z = 0 → z = x := by
  let Y := fun t : ℝ ↦ Real.exp (lam * t) * D t
  let dY := fun t : ℝ ↦ Real.exp (lam * t) * ((lam / 2) * G t * (1 - S t))
  have hY : ∀ t > 0, HasDerivAt Y (dY t) t := by
    intro t htp
    have he := (((hasDerivAt_id t).const_mul lam).exp)
    have H := he.mul (hd t htp)
    convert H using 1
    · rfl
    · dsimp [dY]
      rw [← htransfer t htp]
      ring
  have hE : Continuous (fun t : ℝ ↦ Real.exp (lam * t)) :=
    Real.continuous_exp.comp (continuous_const.mul continuous_id)
  have hCY : ContinuousOn Y (Ici 0) := hE.continuousOn.mul hc
  have hY0 : Y 0 = 0 := by simp [Y, h0]
  have hpos : ∀ t ∈ Ioo 0 turn, 0 < dY t := by
    intro t h
    exact mul_pos (Real.exp_pos _) (mul_pos (mul_pos (by linarith) (hG t h.1)) (sub_pos.mpr (hbelow t h)))
  have hneg : ∀ t ∈ Ioi turn, dY t < 0 := by
    intro t h
    exact mul_neg_of_pos_of_neg (Real.exp_pos _) (mul_neg_of_pos_of_neg
      (mul_pos (by linarith) (hG t (ht.trans h))) (sub_neg.mpr (habove t h)))
  obtain ⟨x, hx, hz, hs, hu⟩ := one_simple_zero ht ha hab hCY hY0 hY hpos hneg
    (mul_pos (Real.exp_pos _) hleft) (mul_neg_of_pos_of_neg (Real.exp_pos _) hright)
  have hxD : D x = 0 := (mul_eq_zero.mp hz).resolve_left (Real.exp_pos _).ne'
  have hxpos := ha.trans hx.1
  have hds : dD x < 0 := by
    change Real.exp (lam * x) * ((lam / 2) * G x * (1 - S x)) < 0 at hs
    rw [← htransfer x hxpos, hxD, mul_zero, add_zero] at hs
    by_contra! hn
    exact hs.not_ge (mul_nonneg (Real.exp_pos _).le hn)
  exact ⟨x, hx, hxD, hds, fun z hzpos hzD ↦ hu z hzpos (by simp [Y, hzD])⟩


/-- A strictly increasing then strictly decreasing response ratio, with initial
value below 1 and limit 1 at infinity, crosses 1 exactly once and upward. -/
theorem one_upcrossing_of_peak
    {S : ℝ → ℝ} {m : ℝ}
    (hm : 0 < m) (hc : ContinuousOn S (Ici 0)) (h0 : S 0 < 1)
    (hinc : StrictMonoOn S (Icc 0 m)) (hdec : StrictAntiOn S (Ici m))
    (hlim : Tendsto S atTop (𝓝 1)) :
    ∃ c ∈ Ioo 0 m, S c = 1 ∧
      (∀ t ∈ Ioo 0 c, S t < 1) ∧ (∀ t ∈ Ioi c, 1 < S t) := by
  have habove : ∀ x ≥ m, 1 < S x := by
    intro x hx
    let y := x + 1
    have hxy : x < y := by dsimp [y]; linarith
    have hmy : m ≤ y := hx.trans hxy.le
    have hupper : ∀ᶠ z : ℝ in atTop, S z ≤ S y :=
      (eventually_ge_atTop y).mono fun z hz ↦ hdec.antitoneOn hmy (hmy.trans hz) hz
    exact (le_of_tendsto hlim hupper).trans_lt (hdec hx hmy hxy)
  have hs := intermediate_value_Icc hm.le
    (hc.mono (fun x hx ↦ hx.1) : ContinuousOn S (Icc 0 m))
  obtain ⟨c, hc', hc1⟩ := hs (show (1 : ℝ) ∈ Icc (S 0) (S m) from ⟨h0.le, (habove m le_rfl).le⟩)
  have hc0 : 0 < c := lt_of_le_of_ne hc'.1 (by
    rintro rfl
    linarith)
  have hcm : c < m := lt_of_le_of_ne hc'.2 (by
    rintro rfl
    exact (habove c le_rfl).ne' hc1)
  refine ⟨c, ⟨hc0, hcm⟩, hc1, ?_, ?_⟩
  · intro t ht
    rw [← hc1]
    exact hinc ⟨ht.1.le, ht.2.le.trans hc'.2⟩ hc' ht.2
  · intro t ht
    by_cases htm : m ≤ t
    · exact habove t htm
    · rw [← hc1]
      exact hinc hc' ⟨hc0.le.trans ht.le, le_of_not_ge htm⟩ ht

/-- The derivative of the numerator controlling the sign of the response-ratio
derivative. The cancellation checks the weighted-average step algebraically. -/
theorem numerator_deriv {G H r : ℝ → ℝ} {t g rp : ℝ}
    (hG : HasDerivAt G g t) (hH : HasDerivAt H (r t * g) t)
    (hr : HasDerivAt r rp t) :
    HasDerivAt (fun x ↦ G x * r x - H x) (G t * rp) t := by
  convert (hG.mul hr).sub hH using 1
  ring

theorem ratio_deriv {G H r : ℝ → ℝ} {t g : ℝ}
    (hG : HasDerivAt G g t) (hH : HasDerivAt H (r t * g) t) (hnz : G t ≠ 0) :
    HasDerivAt (fun x ↦ H x / G x)
      (g * (G t * r t - H t) / (G t)^2) t := by
  convert hH.div hG hnz using 1
  ring

/-- The numerator test gives a single peak for the weighted response ratio,
under the single-peak hypothesis for r on its positive interval. -/
theorem ratio_peak_of_numerator
    {G H r g rp : ℝ → ℝ} {m edge : ℝ}
    (hm : 0 < m) (hme : m < edge)
    (hGL : G 0 = 0) (hHL : H 0 = 0) (hrE : r edge = 0)
    (hGpos : ∀ x > 0, 0 < G x) (hHpos : ∀ x > 0, 0 < H x)
    (hgpos : ∀ x > 0, 0 < g x)
    (hG : ∀ x > 0, HasDerivAt G (g x) x)
    (hH : ∀ x > 0, HasDerivAt H (r x * g x) x)
    (hr : ∀ x ∈ Ioo 0 edge, HasDerivAt r (rp x) x)
    (hrup : ∀ x ∈ Ioo 0 m, 0 < rp x)
    (hrdown : ∀ x ∈ Ioo m edge, rp x < 0)
    (hrtail : ∀ x > edge, r x ≤ 0)
    (hB : ContinuousOn (fun x ↦ G x * r x - H x) (Icc 0 edge))
    (hS : ContinuousOn (fun x ↦ H x / G x) (Ici 0)) :
    ∃ c ∈ Ioo m edge,
      StrictMonoOn (fun x ↦ H x / G x) (Icc 0 c) ∧
      StrictAntiOn (fun x ↦ H x / G x) (Ici c) := by
  let B := fun x ↦ G x * r x - H x
  have hB0 : B 0 = 0 := by simp [B, hGL, hHL]
  have hBE : B edge < 0 := by
    simpa [B, hrE] using hHpos edge (hm.trans hme)
  have hBp : ∀ x ∈ Ioo 0 edge, HasDerivAt B (G x * rp x) x := fun x hx ↦
    numerator_deriv (hG x hx.1) (hH x hx.1) (hr x hx)
  have hinc : StrictMonoOn B (Icc 0 m) := by
    apply strictMonoOn_of_deriv_pos (convex_Icc 0 m)
      (hB.mono (fun x hx ↦ ⟨hx.1, hx.2.trans hme.le⟩))
    rw [interior_Icc]
    intro x hx
    rw [(hBp x ⟨hx.1, hx.2.trans hme⟩).deriv]
    exact mul_pos (hGpos x hx.1) (hrup x hx)
  have hdec : StrictAntiOn B (Icc m edge) := by
    apply strictAntiOn_of_deriv_neg (convex_Icc m edge)
      (hB.mono (fun x hx ↦ ⟨hm.le.trans hx.1, hx.2⟩))
    rw [interior_Icc]
    intro x hx
    rw [(hBp x ⟨hm.trans hx.1, hx.2⟩).deriv]
    exact mul_neg_of_pos_of_neg (hGpos x (hm.trans hx.1)) (hrdown x hx)
  have hmB : 0 < B m := by
    simpa only [hB0] using hinc ⟨le_rfl, hm.le⟩ ⟨hm.le, le_rfl⟩ hm
  have hsurj := intermediate_value_Icc' hme.le
    (hB.mono (fun x hx ↦ ⟨hm.le.trans hx.1, hx.2⟩) : ContinuousOn B (Icc m edge))
  obtain ⟨c, hc, hc0⟩ := hsurj (show 0 ∈ Icc (B edge) (B m) from ⟨hBE.le, hmB.le⟩)
  have hc0' : B c = 0 := hc0
  have hmc : m < c := lt_of_le_of_ne hc.1 (by rintro rfl; linarith)
  have hce : c < edge := lt_of_le_of_ne hc.2 (by rintro rfl; linarith)
  have hBpos : ∀ t ∈ Ioo 0 c, 0 < B t := by
    intro t ht
    by_cases htm : t ≤ m
    · simpa only [hB0] using hinc ⟨le_rfl, hm.le⟩ ⟨ht.1.le, htm⟩ ht.1
    · simpa only [hc0'] using hdec (show t ∈ Icc m edge from
        ⟨le_of_not_ge htm, ht.2.le.trans hc.2⟩) hc ht.2
  have hBneg : ∀ t ∈ Ioi c, B t < 0 := by
    intro t ht
    by_cases hte : t ≤ edge
    · simpa only [hc0'] using hdec hc ⟨hc.1.trans ht.le, hte⟩ ht
    · have h0t := (hm.trans hme).trans (lt_of_not_ge hte)
      dsimp [B]
      have hh := hHpos t h0t
      have := mul_nonpos_of_nonneg_of_nonpos (hGpos t h0t).le (hrtail t (lt_of_not_ge hte))
      linarith
  have hD := fun t (ht : 0 < t) ↦
    ratio_deriv (hG t ht) (hH t ht) (hGpos t ht).ne'
  refine ⟨c, ⟨hmc, hce⟩, ?_, ?_⟩
  · apply strictMonoOn_of_deriv_pos (convex_Icc 0 c)
      (hS.mono (fun x hx ↦ hx.1))
    rw [interior_Icc]
    intro x hx
    rw [(hD x hx.1).deriv]
    exact div_pos (mul_pos (hgpos x hx.1) (hBpos x hx)) (pow_pos (hGpos x hx.1) _)
  · apply strictAntiOn_of_deriv_neg (convex_Ici c)
      (hS.mono (fun x hx ↦ (hm.trans hmc).le.trans hx))
    rw [interior_Ici]
    intro x hx
    have h0x := (hm.trans hmc).trans hx
    rw [(hD x h0x).deriv]
    exact div_neg_of_neg_of_pos (mul_neg_of_pos_of_neg (hgpos x h0x) (hBneg x hx))
      (pow_pos (hGpos x h0x) _)


/-- A negative second derivative of log r forces one strict peak of r between
two zero endpoints. In particular the peak is not a numerical input. -/
theorem r_peak_of_log_curvature
    {r rp κ : ℝ → ℝ} {edge : ℝ}
    (he : 0 < edge) (hzero : r 0 = r edge)
    (hc : ContinuousOn r (Icc 0 edge))
    (hpos : ∀ t ∈ Ioo 0 edge, 0 < r t)
    (hr : ∀ t ∈ Ioo 0 edge, HasDerivAt r (rp t) t)
    (hneg : ∀ t ∈ Ioo 0 edge, κ t < 0)
    (hcurv : ∀ t ∈ Ioo 0 edge,
      HasDerivAt (deriv (fun x ↦ Real.log (r x))) (κ t) t) :
    ∃ m ∈ Ioo 0 edge, rp m = 0 ∧
      (∀ t ∈ Ioo 0 m, 0 < rp t) ∧ (∀ t ∈ Ioo m edge, rp t < 0) := by
  obtain ⟨m, hm, hm0⟩ := exists_hasDerivAt_eq_zero he hc hzero hr
  let L := deriv (fun x ↦ Real.log (r x))
  have hL : ∀ x ∈ Ioo 0 edge, L x = rp x / r x := fun x hx ↦
    ((hr x hx).log (hpos x hx).ne').deriv
  have hLm : L m = 0 := by rw [hL m hm, hm0, zero_div]
  have hanti : StrictAntiOn L (Ioo 0 edge) := by
    apply strictAntiOn_of_deriv_neg (convex_Ioo 0 edge)
      (fun x hx ↦ (hcurv x hx).continuousAt.continuousWithinAt)
    rw [interior_Ioo]
    intro x hx
    rw [(hcurv x hx).deriv]
    exact hneg x hx
  refine ⟨m, hm, hm0, ?_, ?_⟩
  · intro x hx
    have hxe : x ∈ Ioo 0 edge := ⟨hx.1, hx.2.trans hm.2⟩
    have H := hanti hxe hm hx.2
    rw [hLm, hL x hxe] at H
    exact (div_pos_iff_of_pos_right (hpos x hxe)).mp H
  · intro x hx
    have hxe : x ∈ Ioo 0 edge := ⟨hm.1.trans hx.1, hx.2⟩
    have H := hanti hm hxe hx.1
    rw [hLm, hL x hxe] at H
    by_contra! hn
    exact H.not_ge (div_nonneg hn (hpos x hxe).le)

/-- Main analytic reduction. The curvature, transfer identity and bracket
signs still need to be established for the Robin benchmark. -/
theorem unique_reversal_from_curvature
    {G H r g rp κ D dD : ℝ → ℝ} {edge lam a b : ℝ}
    (he : 0 < edge) (hlam : 0 < lam) (ha : 0 < a) (hab : a < b)
    (hGL : G 0 = 0) (hHL : H 0 = 0) (hr0 : r 0 = 0) (hrE : r edge = 0)
    (hGpos : ∀ t > 0, 0 < G t) (hHpos : ∀ t > 0, 0 < H t)
    (hgpos : ∀ t > 0, 0 < g t)
    (hG : ∀ t > 0, HasDerivAt G (g t) t)
    (hH : ∀ t > 0, HasDerivAt H (r t * g t) t)
    (hr : ∀ t ∈ Ioo 0 edge, HasDerivAt r (rp t) t)
    (hrpos : ∀ t ∈ Ioo 0 edge, 0 < r t)
    (hrtail : ∀ t > edge, r t ≤ 0)
    (hrc : ContinuousOn r (Icc 0 edge))
    (hcurv : ∀ t ∈ Ioo 0 edge, HasDerivAt (deriv (fun x ↦ Real.log (r x))) (κ t) t)
    (hneg : ∀ t ∈ Ioo 0 edge, κ t < 0)
    (hGc : ContinuousOn G (Icc 0 edge)) (hHc : ContinuousOn H (Icc 0 edge))
    (hSc : ContinuousOn (fun x ↦ H x / G x) (Ici 0))
    (hSlim : Tendsto (fun x ↦ H x / G x) atTop (𝓝 1))
    (hDc : ContinuousOn D (Ici 0)) (hD0 : D 0 = 0)
    (hD : ∀ t > 0, HasDerivAt D (dD t) t)
    (htr : ∀ t > 0, dD t + lam * D t =
      (lam / 2) * G t * (1 - H t / G t))
    (hleft : 0 < D a) (hright : D b < 0) :
    ∃ t ∈ Ioo a b, D t = 0 ∧ dD t < 0 ∧
      ∀ z > 0, D z = 0 → z = t := by
  obtain ⟨m, hm, _, hru, hrd⟩ := r_peak_of_log_curvature he
    (hr0.trans hrE.symm) hrc hrpos hr hneg hcurv
  obtain ⟨c, hc, hSu, hSd⟩ := ratio_peak_of_numerator hm.1 hm.2 hGL hHL hrE
    hGpos hHpos hgpos hG hH hr hru hrd hrtail ((hGc.mul hrc).sub hHc) hSc
  obtain ⟨turn, hturn, _, hbelow, habove⟩ := one_upcrossing_of_peak (hm.1.trans hc.1)
    hSc (by simp [hHL]) hSu hSd hSlim
  exact one_simple_capture_reversal hlam hturn.1 ha hab hDc hD0 hD hGpos
    htr hbelow habove hleft hright

/-- Exact resistances of the kappa=4 benchmark, including the Robin walls. -/
theorem equal_resistances :
    (1 : ℝ)/4 + (25/66)/25 + (4/33)/(1/4) = 3/4 ∧
    (1 : ℝ)/4 + (1/2)/1 = 3/4 := by norm_num

/-- The proposed bracket endpoints are exact rational reals, not floating-point data. -/
theorem benchmark_bracket_order :
    (0 : ℝ) < 6411105444155 / 10^14 ∧
    (6411105444155 : ℝ) / 10^14 < 6411105444156 / 10^14 := by norm_num

/-- Algebraic normalization given the zero-frequency resolvent's split. -/
theorem benchmark_equal_split {QL QR : ℝ} (hL : QL = 3/4) (hR : QR = 3/4) :
    QR / (QL + QR) = 1/2 ∧ QL / (QL + QR) = 1/2 := by
  rw [hL, hR]
  norm_num

#print axioms unique_reversal_from_curvature
#print axioms r_peak_of_log_curvature
#print axioms benchmark_bracket_order
#print axioms benchmark_equal_split
#print axioms equal_resistances
#print axioms one_simple_capture_reversal
#print axioms one_upcrossing_of_peak
#print axioms ratio_peak_of_numerator

end FickRobin
