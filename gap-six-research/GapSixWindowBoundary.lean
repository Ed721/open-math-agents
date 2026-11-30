import Mathlib

namespace GapSixWindowBoundary

private theorem abs_multiple {M t : ℤ} (hM : 0 ≤ M) (ht : t ≠ 0) :
    M ≤ |M*t| := by
  have hp := abs_pos.mpr ht
  rw [abs_mul, abs_of_nonneg hM]
  nlinarith [mul_nonneg hM (show 0 ≤ |t|-1 by omega)]

/-- The weak separation inequality has exactly one extra family. -/
theorem classify {M A B p q : ℤ} (hm : 12 < M) (ha : 0 ≤ A) (hb : 0 ≤ B)
    (hq : 0 < q)
    (eqn : (1+M*B)*q-(1+M*A)*p = 6)
    (window : |((1+M*A)-(1+M*B))*(q-p)| ≤ M*(M-6)) :
    q = p+6 ∨ (B = A+1 ∧ q = 1+(M-6)*A ∧ p = 1+(M-6)*(A+1)) := by
  by_cases hit : q=p+6
  · exact Or.inl hit
  right
  have hM : 0 < M := by omega
  have hab : A≠B := by
    intro h
    subst B
    have hd : (1+M*A) ∣ (6:ℤ) := ⟨q-p, by nlinarith [eqn]⟩
    have hle := Int.le_of_dvd (by norm_num : (0:ℤ)<6) hd
    have hz : A=0 := by
      by_contra hn
      nlinarith [mul_nonneg hM.le (show 0≤A-1 by omega)]
    subst A
    apply hit
    nlinarith
  have hk : q-p-6 = M*(A*p-B*q) := by nlinarith [eqn]
  have hn : A*p-B*q ≠ 0 := by intro h; rw [h,mul_zero] at hk; omega
  have hlarge := abs_multiple hM.le hn
  rw [←hk] at hlarge
  have hc := abs_multiple hM.le (sub_ne_zero.mpr hab)
  have hid : (1+M*A)-(1+M*B)=M*(A-B) := by ring
  rw [hid, abs_mul] at window
  have limk : |q-p| ≤ M-6 := by
    apply (mul_le_mul_iff_right₀ hM).mp
    exact (mul_le_mul_of_nonneg_right hc (abs_nonneg _)).trans window
  have diff : q-p=6-M := by
    rcases abs_cases (q-p-6) with hh | hh <;>
      rcases abs_le.mp limk with ⟨lo,hi⟩ <;> omega
  have hkabs : |q-p|=M-6 := by rw [diff,abs_of_neg (by omega : 6-M<0)]; ring
  rw [hkabs] at window
  have cs : |M*(A-B)| ≤ M :=
    (mul_le_mul_iff_left₀ (show 0<M-6 by omega)).mp window
  rw [abs_mul,abs_of_nonneg hM.le] at cs
  have habs : |A-B| ≤ 1 := by
    apply (mul_le_mul_iff_right₀ hM).mp
    simpa using cs
  have ordered : A < B := by
    by_contra! h
    have h1 : 1+M*B ≤ 1+M*A := by
      nlinarith [mul_nonneg hM.le (sub_nonneg.mpr h)]
    have h2 : (1+M*B)*q ≤ (1+M*A)*p :=
      mul_le_mul h1 (by omega) hq.le (by nlinarith [mul_nonneg hM.le ha])
    omega
  have step : B=A+1 := by have := abs_le.mp habs; omega
  have subq : q=p+(6-M) := by omega
  have hcancel : M*(q-(1+(M-6)*A))=0 := by
    rw [step, subq] at eqn
    rw [subq]
    nlinarith only [eqn]
  have qval := (mul_eq_zero.mp hcancel).resolve_left (ne_of_gt hM)
  refine ⟨step, by linarith, ?_⟩
  nlinarith only [diff,qval]

theorem boundary_family (M A : ℤ) :
    (1+M*(A+1))*(1+(M-6)*A)-(1+M*A)*(1+(M-6)*(A+1)) = 6 ∧
    ((1+M*A)-(1+M*(A+1)))*((1+(M-6)*A)-(1+(M-6)*(A+1))) = M*(M-6) := by
  constructor <;> ring

end GapSixWindowBoundary

#print axioms GapSixWindowBoundary.classify
#print axioms GapSixWindowBoundary.boundary_family
