import Mathlib.Analysis.SpecificLimits.Normed
import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

open scoped BigOperators
set_option warningAsError true
set_option maxHeartbeats 1500000
set_option maxRecDepth 2200

namespace FickRobin

noncomputable def bracketLeft : ℝ := 6411105444155 / 10^14
noncomputable def bracketRight : ℝ := 6411105444156 / 10^14

/-- A rational starting threshold lower than both bracket endpoints. -/
theorem endpoint_thresholds : (1 : ℝ)/20 ≤ bracketLeft ∧
    (1 : ℝ)/20 ≤ bracketRight := by norm_num [bracketLeft, bracketRight]

noncomputable def tailRadius (t : ℝ) : ℝ := 80 * Real.exp (-(12/5) * 112^2 * t)

/-- The exact Gaussian ratio is less than one half, without numerical exp. -/
theorem gaussian_ratio_lt_half {t : ℝ} (ht : (1 : ℝ)/20 ≤ t) :
    Real.exp (-((12/5) * 225 * t)) < 1/2 := by
  let u : ℝ := (12/5) * 225 * t
  have hu : 1 < u := by dsimp [u]; linarith
  have he : 2 < Real.exp u := lt_of_lt_of_le (by linarith) (Real.add_one_le_exp u)
  change Real.exp (-u) < 1/2
  rw [Real.exp_neg, inv_eq_one_div]
  exact one_div_lt_one_div_of_lt (by norm_num) he

/-- Zero-based convention: index j represents physical mode n=j+1.
The infinite tail after Finset.range 112 starts with j=112. -/
theorem tail_majorant {c lam : ℕ → ℝ} {t : ℝ} (ht : (1 : ℝ)/20 ≤ t)
    (hc : ∀ j : ℕ, 112 ≤ j → |c j| ≤ 40)
    (hlam : ∀ j : ℕ, 112 ≤ j → (12/5) * (j : ℝ)^2 ≤ lam j) :
    |∑' k : ℕ, c (k+112) * Real.exp (-(lam (k+112)) * t)| ≤ tailRadius t := by
  let A : ℝ := 40 * Real.exp (-(12/5) * 112^2 * t)
  have hA : 0 ≤ A := by dsimp [A]; positivity
  have htp : 0 ≤ t := by linarith
  have hs : HasSum (fun k : ℕ ↦ ((1 : ℝ)/2)^k) 2 := by
    convert hasSum_geometric_of_abs_lt_one (r := (1 : ℝ)/2) (by norm_num) using 1
    norm_num
  have hmaj : HasSum (fun k : ℕ ↦ A * ((1 : ℝ)/2)^k) (tailRadius t) := by
    convert hs.mul_left A using 1
    unfold tailRadius A
    ring
  rw [← Real.norm_eq_abs]
  apply tsum_of_norm_bounded hmaj
  intro k
  rw [Real.norm_eq_abs, abs_mul, abs_of_nonneg (Real.exp_pos _).le]
  have hk : (112 : ℕ) ≤ k+112 := by omega
  have hcast : (k : ℝ) + 112 = ((k+112 : ℕ) : ℝ) := by push_cast; ring
  have hquad : (112 : ℝ)^2 + 225 * k ≤ ((k+112 : ℕ) : ℝ)^2 := by
    rw [← hcast]
    cases k with
    | zero => norm_num
    | succ k =>
      push_cast
      nlinarith [sq_nonneg (k : ℝ), Nat.cast_nonneg (α := ℝ) k]
  have hpow : (12/5 : ℝ) * (112^2 + 225*k) ≤ lam (k+112) :=
    (mul_le_mul_of_nonneg_left hquad (by norm_num)).trans (hlam _ hk)
  calc
    _ ≤ 40 * Real.exp (-(lam (k+112)) * t) :=
      mul_le_mul_of_nonneg_right (hc _ hk) (Real.exp_pos _).le
    _ ≤ 40 * Real.exp (-(12/5) * 112^2 * t + (k : ℝ) * (-((12/5)*225*t))) := by
      apply mul_le_mul_of_nonneg_left _ (by norm_num)
      apply Real.exp_le_exp.mpr
      nlinarith [mul_le_mul_of_nonneg_right hpow htp]
    _ = A * Real.exp (-((12/5)*225*t))^k := by
      rw [Real.exp_add, Real.exp_nat_mul]
      unfold A
      ring
    _ ≤ _ := mul_le_mul_of_nonneg_left
      (pow_le_pow_left₀ (Real.exp_pos _).le (gaussian_ratio_lt_half ht).le _) hA


/-- A deliberately loose but rational tail budget at both endpoints, derived
without computing transcendental values or enormous decimal fractions. -/
theorem tail_radius_lt_rational {t : ℝ} (ht : (1 : ℝ)/20 ≤ t) :
    tailRadius t < (1 : ℝ)/10^30 := by
  let u : ℝ := (12/5) * 112^2 * t / 128
  have hu : 1 < u := by dsimp [u]; linarith
  have he : 2 < Real.exp u := lt_of_lt_of_le (by linarith) (Real.add_one_le_exp u)
  have hq : Real.exp (-u) < (1 : ℝ)/2 := by
    rw [Real.exp_neg, inv_eq_one_div]
    exact one_div_lt_one_div_of_lt (by norm_num) he
  have heq : -((12/5 : ℝ)) * 112^2 * t = (128 : ℕ) * (-u) := by
    dsimp [u]
    ring
  unfold tailRadius
  rw [heq, Real.exp_nat_mul]
  calc
    _ ≤ 80 * ((1 : ℝ)/2)^128 := mul_le_mul_of_nonneg_left
      (pow_le_pow_left₀ (Real.exp_pos _).le hq.le _) (by norm_num)
    _ < _ := by norm_num


/-- A single row: interval eigenvalues and signed amplitudes give an interval
for the modal term. The exponential itself is kept exact at this layer. -/
theorem modal_term_enclosure {cl ch al ah c a t : ℝ}
    (hcl : cl ≤ c) (hch : c ≤ ch) (hal : al ≤ a) (hah : a ≤ ah) (ht : 0 ≤ t) :
    min (cl * Real.exp (-ah*t)) (cl * Real.exp (-al*t)) ≤ c * Real.exp (-a*t) ∧
    c * Real.exp (-a*t) ≤ max (ch * Real.exp (-ah*t)) (ch * Real.exp (-al*t)) := by
  let e := Real.exp (-a*t)
  let el := Real.exp (-ah*t)
  let eh := Real.exp (-al*t)
  have he : 0 ≤ e := (Real.exp_pos _).le
  have hle : el ≤ e := Real.exp_le_exp.mpr (by
    have h := mul_le_mul_of_nonneg_right hah ht
    nlinarith)
  have hge : e ≤ eh := Real.exp_le_exp.mpr (by
    have h := mul_le_mul_of_nonneg_right hal ht
    nlinarith)
  change min (cl*el) (cl*eh) ≤ c*e ∧ c*e ≤ max (ch*el) (ch*eh)
  have hlc : cl*e ≤ c*e := mul_le_mul_of_nonneg_right hcl he
  have huc : c*e ≤ ch*e := mul_le_mul_of_nonneg_right hch he
  constructor
  · by_cases hp : 0 ≤ cl
    · exact (min_le_left _ _).trans ((mul_le_mul_of_nonneg_left hle hp).trans hlc)
    · exact (min_le_right _ _).trans ((mul_le_mul_of_nonpos_left hge (le_of_not_ge hp)).trans hlc)
  · by_cases hp : 0 ≤ ch
    · exact huc.trans ((mul_le_mul_of_nonneg_left hge hp).trans (le_max_right _ _))
    · exact huc.trans ((mul_le_mul_of_nonpos_left hle (le_of_not_ge hp)).trans (le_max_left _ _))

/-- Using a rigorous interval for each signed term, obtain bounds on the finite sum. -/
theorem finite_sum_enclosed {term lo hi : ℕ → ℝ}
    (hlo : ∀ j < 112, lo j ≤ term j) (hhi : ∀ j < 112, term j ≤ hi j) :
    (∑ j ∈ Finset.range 112, lo j) ≤ (∑ j ∈ Finset.range 112, term j) ∧
    (∑ j ∈ Finset.range 112, term j) ≤ (∑ j ∈ Finset.range 112, hi j) :=
  ⟨Finset.sum_le_sum (fun j hj ↦ hlo j (Finset.mem_range.mp hj)),
   Finset.sum_le_sum (fun j hj ↦ hhi j (Finset.mem_range.mp hj))⟩

/-- The exact finite-sum inequalities required to transfer endpoint signs.
No assertion that the archived output supplies these inequalities to Lean. -/
theorem signs_of_enclosed_sums {dL dR pL pR tailL tailR radiusL radiusR : ℝ}
    (hsL : dL = pL + tailL) (hsR : dR = pR + tailR)
    (htL : |tailL| ≤ radiusL) (htR : |tailR| ≤ radiusR)
    (hL : radiusL < pL) (hR : pR < -radiusR) :
    0 < dL ∧ dR < 0 := by
  obtain ⟨hLneg, _⟩ := abs_le.mp htL
  obtain ⟨_, hRpos⟩ := abs_le.mp htR
  constructor <;> linarith

/-- Assemble endpoint signs for the particular rational bracket from a spectral
representation, high-mode estimates and the finite-sum margins. -/
theorem bracket_signs_from_spectral_data
    {c lam : ℕ → ℝ} {D : ℝ → ℝ}
    (hc : ∀ j : ℕ, 112 ≤ j → |c j| ≤ 40)
    (hlam : ∀ j : ℕ, 112 ≤ j → (12/5) * (j : ℝ)^2 ≤ lam j)
    (hrep : ∀ t ∈ ({bracketLeft, bracketRight} : Set ℝ),
      D t = ∑' j, (-c j) * Real.exp (-(lam j) * t))
    (hsm : ∀ t ∈ ({bracketLeft, bracketRight} : Set ℝ),
      Summable (fun j ↦ (-c j) * Real.exp (-(lam j) * t)))
    {loL hiR : ℕ → ℝ}
    (hLo : ∀ j < 112, loL j ≤ (-c j) * Real.exp (-(lam j) * bracketLeft))
    (hHi : ∀ j < 112, (-c j) * Real.exp (-(lam j) * bracketRight) ≤ hiR j)
    (hL : tailRadius bracketLeft < ∑ j ∈ Finset.range 112, loL j)
    (hR : (∑ j ∈ Finset.range 112, hiR j) < -tailRadius bracketRight) :
    0 < D bracketLeft ∧ D bracketRight < 0 := by
  let term := fun (t : ℝ) (j : ℕ) ↦ (-c j) * Real.exp (-(lam j) * t)
  have hsplit : ∀ t ∈ ({bracketLeft, bracketRight} : Set ℝ),
      D t = (∑ j ∈ Finset.range 112, term t j) + ∑' k : ℕ, term t (k + 112) := by
    intro t ht
    exact (hrep t ht).trans (Summable.sum_add_tsum_nat_add 112 (hsm t ht)).symm
  have htail : ∀ t ≥ (1 : ℝ)/20, |∑' k : ℕ, term t (k+112)| ≤ tailRadius t := by
    intro t ht
    exact tail_majorant (c := fun j ↦ -c j) ht (fun j hj ↦ by simpa using hc j hj) hlam
  have hLa : (∑ j ∈ Finset.range 112, loL j) ≤ (∑ j ∈ Finset.range 112, term bracketLeft j) :=
    Finset.sum_le_sum (fun j hj ↦ hLo j (Finset.mem_range.mp hj))
  have hRa : (∑ j ∈ Finset.range 112, term bracketRight j) ≤ (∑ j ∈ Finset.range 112, hiR j) :=
    Finset.sum_le_sum (fun j hj ↦ hHi j (Finset.mem_range.mp hj))
  exact signs_of_enclosed_sums (hsplit bracketLeft (by simp)) (hsplit bracketRight (by simp))
    (htail _ endpoint_thresholds.1) (htail _ endpoint_thresholds.2) (hL.trans_le hLa) (hRa.trans_lt hR)

/-- Purely rational margins suffice as inputs once the modal terms are enclosed. -/
theorem bracket_signs_from_rational_margins
    {c lam : ℕ → ℝ} {D : ℝ → ℝ}
    (hc : ∀ j : ℕ, 112 ≤ j → |c j| ≤ 40)
    (hlam : ∀ j : ℕ, 112 ≤ j → (12/5) * (j : ℝ)^2 ≤ lam j)
    (hrep : ∀ t ∈ ({bracketLeft, bracketRight} : Set ℝ),
      D t = ∑' j, (-c j) * Real.exp (-(lam j) * t))
    (hsm : ∀ t ∈ ({bracketLeft, bracketRight} : Set ℝ),
      Summable (fun j ↦ (-c j) * Real.exp (-(lam j) * t)))
    {loL hiR : ℕ → ℝ}
    (hLo : ∀ j < 112, loL j ≤ (-c j) * Real.exp (-(lam j) * bracketLeft))
    (hHi : ∀ j < 112, (-c j) * Real.exp (-(lam j) * bracketRight) ≤ hiR j)
    (hL : (1 : ℝ)/10^30 ≤ ∑ j ∈ Finset.range 112, loL j)
    (hR : (∑ j ∈ Finset.range 112, hiR j) ≤ -((1 : ℝ)/10^30)) :
    0 < D bracketLeft ∧ D bracketRight < 0 :=
  bracket_signs_from_spectral_data hc hlam hrep hsm hLo hHi
    ((tail_radius_lt_rational endpoint_thresholds.1).trans_le hL)
    (hR.trans_lt (neg_lt_neg (tail_radius_lt_rational endpoint_thresholds.2)))

#print axioms bracket_signs_from_rational_margins
#print axioms bracket_signs_from_spectral_data
#print axioms modal_term_enclosure
#print axioms gaussian_ratio_lt_half
#print axioms tail_majorant
#print axioms tail_radius_lt_rational
#print axioms finite_sum_enclosed
#print axioms signs_of_enclosed_sums

end FickRobin
