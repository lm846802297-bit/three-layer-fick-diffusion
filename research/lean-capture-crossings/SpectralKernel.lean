import Mathlib.Analysis.SpecialFunctions.ExpDeriv
import Mathlib.Analysis.Calculus.LocalExtr.Rolle
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Tactic.Ring

open Set
set_option warningAsError true

namespace FickRobin

/-- Consecutive ordered roots provide an ordered list of Rolle nodes. -/
theorem ordered_rolle {n : ℕ} {f g : ℝ → ℝ}
    (hf : ∀ t, HasDerivAt f (g t) t) {x : Fin (n+1) → ℝ}
    (hx : StrictMono x) (hz : ∀ i, f (x i) = 0) :
    ∃ y : Fin n → ℝ, StrictMono y ∧ ∀ i, g (y i) = 0 := by
  have hyp (i : Fin n) : ∃ c ∈ Ioo (x i.castSucc) (x i.succ), g c = 0 :=
    exists_hasDerivAt_eq_zero (hx Fin.castSucc_lt_succ)
      (continuous_iff_continuousAt.mpr (fun t ↦ (hf t).continuousAt)).continuousOn
      ((hz i.castSucc).trans (hz i.succ).symm) (fun t _ ↦ hf t)
  choose y hy hyz using hyp
  refine ⟨y, ?_, hyz⟩
  intro i j hij
  have hindex : i.succ ≤ j.castSucc := by
    change (i : ℕ)+1 ≤ (j : ℕ)
    exact hij
  exact (hy i).2.trans_le ((hx.monotone hindex).trans (hy j).1.le)

/-- Chebyshev distinct-zero bound for n+1 real exponentials. Terms with
zero leading coefficients may be discarded before applying the theorem. -/
theorem exponential_sum_zero_bound (n : ℕ) (a rates : Fin (n+1) → ℝ)
    (hr : StrictMono rates) (ha : a (Fin.last n) ≠ 0)
    (x : Fin (n+1) → ℝ) (hx : StrictMono x) :
    ¬ ∀ j, (∑ i, a i * Real.exp (-rates i * x j)) = 0 := by
  induction n with
  | zero =>
    intro h
    have hv := h 0
    have hzero : a 0 * Real.exp (-rates 0 * x 0) = 0 := by simpa using hv
    change a 0 ≠ 0 at ha
    exact
      (mul_ne_zero ha (Real.exp_pos _).ne') hzero
  | succ n ih =>
    let b : Fin (n+1) → ℝ := fun i ↦ a i.succ * (rates 0 - rates i.succ)
    let ρ : Fin (n+1) → ℝ := fun i ↦ rates i.succ - rates 0
    let F := fun t : ℝ ↦ ∑ i, a i * Real.exp ((rates 0 - rates i) * t)
    let G := fun t : ℝ ↦ ∑ i, b i * Real.exp (-ρ i * t)
    have db : StrictMono ρ := by
      intro i j hij
      exact sub_lt_sub_right (hr (Fin.succ_lt_succ_iff.mpr hij)) _
    have hb : b (Fin.last n) ≠ 0 := by
      dsimp [b]
      apply mul_ne_zero ha
      have hidx : (0 : Fin (n+2)) < Fin.last (n+1) := by
        change 0 < n+1
        exact Nat.zero_lt_succ n
      exact (sub_neg.mpr (hr hidx)).ne
    have dF (t : ℝ) : HasDerivAt F (G t) t := by
      have hs := HasDerivAt.fun_sum (u := Finset.univ) (fun i _ ↦
        ((((hasDerivAt_id t).const_mul (rates 0-rates i)).exp).const_mul (a i)))
      convert hs using 1
      dsimp [G]
      rw [Fin.sum_univ_succ]
      simp only [sub_self, mul_zero, zero_mul, zero_add]
      apply Finset.sum_congr rfl
      intro i _
      dsimp [b, ρ]
      rw [show -(rates i.succ - rates 0) = rates 0 - rates i.succ by ring]
      ring
    intro hz
    have hFz (j : Fin (n+2)) : F (x j) = 0 := by
      have heq : F (x j) = Real.exp (rates 0 * x j) *
           (∑ i, a i * Real.exp (-rates i * x j)) := by
        dsimp [F]
        rw [Finset.mul_sum]
        apply Finset.sum_congr rfl
        intro i _
        rw [show (rates 0-rates i) * x j = rates 0*x j + -rates i*x j by ring, Real.exp_add]
        ring
      rw [heq, hz, mul_zero]
    obtain ⟨y,hy,hyz⟩ := ordered_rolle dF hx hFz
    exact ih b ρ db hb y hy hyz

/-- The exponential evaluation matrix in Supplement S12 has trivial
kernel on strictly ordered rates and offsets. -/
theorem exponential_evaluation_trivial_kernel (n : ℕ)
    (a rates x : Fin (n+1) → ℝ) (hr : StrictMono rates) (hx : StrictMono x)
    (hz : ∀ j, (∑ i, a i * Real.exp (-rates i * x j)) = 0) :
    ∀ i, a i = 0 := by
  induction n with
  | zero =>
    intro i
    have he : i = 0 := by
      apply Fin.ext
      exact Nat.lt_one_iff.mp i.isLt
    rw [he]
    by_contra h
    exact exponential_sum_zero_bound 0 a rates hr
      (by simpa only [Fin.last_zero] using h) x hx hz
  | succ n ih =>
    have hn : a (Fin.last (n+1)) = 0 := by
      by_contra h
      exact exponential_sum_zero_bound (n+1) a rates hr h x hx hz
    have hi : ∀ j : Fin (n+1), (∑ i : Fin (n+1),
        a i.castSucc * Real.exp (-rates i.castSucc * x j.castSucc)) = 0 := by
      intro j
      have h := hz j.castSucc
      rw [Fin.sum_univ_castSucc, hn, zero_mul, add_zero] at h
      exact h
    have ha := ih (fun i ↦ a i.castSucc) (fun i ↦ rates i.castSucc)
      (fun i ↦ x i.castSucc) (fun _ _ h ↦ hr h) (fun _ _ h ↦ hx h) hi
    exact Fin.lastCases hn ha

#print axioms exponential_evaluation_trivial_kernel

#print axioms ordered_rolle
#print axioms exponential_sum_zero_bound

end FickRobin
