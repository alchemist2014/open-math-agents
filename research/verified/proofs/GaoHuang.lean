import Mathlib

namespace GaoHuang

variable {A : Type*} [CommRing A]

def lower (v : ℕ → A) : ℕ → A
  | 0 => 0
  | k + 1 => v k

def normalized (x : A) : ℕ → ℕ → A
  | 0, k => if k = 0 then 1 else 0
  | m + 1, k => lower (normalized x m) k + normalized x m k +
      (k + 1 : A) * (x - k - 1) * normalized x m (k + 1)

def walk (w : ℕ → A) : ℕ → ℕ → A
  | 0, k => if k = 0 then 1 else 0
  | m + 1, k => lower (walk w m) k + w k * walk w m (k + 1)

def weight (x : A) (k : ℕ) : A := (k + 1 : A) * (x - k)

theorem expansion (x : A) (m k : ℕ) :
    normalized x m k = walk (weight x) m k + (k + 1 : A) * walk (weight x) m (k + 1) := by
  induction m generalizing k with
  | zero => simp [normalized, walk]
  | succ m ih =>
    cases k with
    | zero =>
      simp only [normalized, lower, ih, walk, weight, Nat.cast_zero]
      ring
    | succ k =>
      simp only [normalized, lower, ih, walk, weight, Nat.cast_succ]
      ring

theorem walk_support (w : ℕ → A) (m k : ℕ) (h : m < k ∨ m % 2 ≠ k % 2) :
    walk w m k = 0 := by
  induction m generalizing k with
  | zero => simp [walk, show k ≠ 0 by omega]
  | succ m ih =>
    cases k with
    | zero => simp [walk, lower, ih 1 (by omega)]
    | succ k => simp [walk, lower, ih k (by omega), ih (k + 1 + 1) (by omega)]

theorem walk_neg (w : ℕ → A) (m k q : ℕ) (hm : m = k + 2 * q) :
    walk (fun h => -w h) m k = (-1 : A)^q * walk w m k := by
  induction m generalizing k q with
  | zero =>
    obtain rfl : k = 0 := by omega
    obtain rfl : q = 0 := by omega
    simp [walk]
  | succ m ih =>
    cases q with
    | zero =>
      obtain rfl : k = m + 1 := by omega
      simp only [walk, lower, pow_zero, one_mul]
      rw [walk_support (fun h => -w h) m (m + 1 + 1) (Or.inl (by omega)),
        walk_support w m (m + 1 + 1) (Or.inl (by omega)), ih m 0 (by omega)]
      simp
    | succ q =>
      cases k with
      | zero =>
        simp only [walk, lower, zero_add]
        rw [ih 1 q (by omega), pow_succ]
        ring
      | succ k =>
        simp only [walk, lower]
        rw [ih k (q + 1) (by omega), ih (k + 1 + 1) q (by omega), pow_succ]
        ring

noncomputable def positiveWeight (k : ℕ) : Polynomial ℤ :=
  (k + 1 : Polynomial ℤ) * (Polynomial.X + (k : Polynomial ℤ))

theorem reflected (m k : ℕ) :
    normalized (-Polynomial.X : Polynomial ℤ) m k =
      (-1 : Polynomial ℤ)^((m-k)/2) *
      (if (m-k)%2 = 0 then walk positiveWeight m k
       else (k + 1 : Polynomial ℤ) * walk positiveWeight m (k+1)) := by
  rw [expansion]
  have hw : weight (-Polynomial.X : Polynomial ℤ) = fun h => -positiveWeight h := by
    funext h
    unfold weight positiveWeight
    ring
  rw [hw]
  by_cases hk : m < k
  · simp [walk_support _ m k (Or.inl hk), walk_support _ m (k+1) (Or.inl (by omega)),
      Nat.sub_eq_zero_of_le (by omega : m ≤ k)]
  · split_ifs with h
    · rw [walk_support _ m (k+1) (Or.inr (by omega)), walk_neg positiveWeight m k ((m-k)/2) (by omega)]
      ring
    · rw [walk_support _ m k (Or.inr (by omega)), walk_neg positiveWeight m (k+1) ((m-k)/2) (by omega)]
      ring

open Polynomial

def CoeffNonnegative (p : Polynomial ℤ) : Prop := ∀ j, 0 ≤ p.coeff j

theorem nonnegative_mul {p r : Polynomial ℤ} (hp : CoeffNonnegative p)
    (hr : CoeffNonnegative r) : CoeffNonnegative (p * r) := by
  intro j
  rw [coeff_mul]
  exact Finset.sum_nonneg (fun v _ => mul_nonneg (hp v.1) (hr v.2))

theorem nonnegative_nat (k : ℕ) : CoeffNonnegative (k : Polynomial ℤ) := by
  intro j
  cases j <;> simp

theorem nonnegative_succ (k : ℕ) : CoeffNonnegative (k + 1 : Polynomial ℤ) := by
  simpa only [Nat.cast_succ] using nonnegative_nat (k+1)

theorem positive_walk (m k : ℕ) : CoeffNonnegative (walk positiveWeight m k) := by
  induction m generalizing k with
  | zero =>
    unfold walk
    split_ifs
    · simpa only [Nat.cast_one] using nonnegative_nat 1
    · simpa only [Nat.cast_zero] using nonnegative_nat 0
  | succ m ih =>
    have hw : CoeffNonnegative (positiveWeight k) := by
      unfold positiveWeight
      apply nonnegative_mul (nonnegative_succ k)
      intro j
      rw [coeff_add]
      apply add_nonneg _ (nonnegative_nat k j)
      simp only [coeff_X]
      split <;> decide
    have hl : CoeffNonnegative (lower (walk positiveWeight m) k) := by
      cases k with
      | zero => simpa only [lower, Nat.cast_zero] using nonnegative_nat 0
      | succ k => exact ih k
    intro j
    rw [walk, coeff_add]
    exact add_nonneg (hl j) (nonnegative_mul hw (ih (k+1)) j)

theorem map_normalized {B : Type*} [CommRing B] (f : A →+* B) (x : A) (m k : ℕ) :
    f (normalized x m k) = normalized (f x) m k := by
  induction m generalizing k with
  | zero => simp [normalized, apply_ite f]
  | succ m ih =>
    cases k <;> simp [normalized, lower, ih]

theorem ordinary_sign (m k j : ℕ) :
    0 ≤ (-1 : ℤ)^((m-k)/2+j) * (normalized (X : Polynomial ℤ) m k).coeff j := by
  let p := normalized (X : Polynomial ℤ) m k
  let b := if (m-k)%2 = 0 then walk positiveWeight m k
           else (k + 1 : Polynomial ℤ) * walk positiveWeight m (k+1)
  have hb : CoeffNonnegative b := by
    dsimp [b]
    split_ifs
    · exact positive_walk m k
    · exact nonnegative_mul (nonnegative_succ k) (positive_walk m (k+1))
  have hcomp : p.comp (-X) = normalized (-X) m k := by
    simpa [p] using map_normalized (compRingHom (-X : Polynomial ℤ)) X m k
  have hid : p.comp (C (-1) * X) = C ((-1 : ℤ)^((m-k)/2)) * b := by
    simpa [b] using hcomp.trans (reflected m k)
  have h : p.coeff j * (-1 : ℤ)^j = (-1 : ℤ)^((m-k)/2) * b.coeff j := by
    simpa only [comp_C_mul_X_coeff, coeff_C_mul] using congrArg (fun u : Polynomial ℤ => u.coeff j) hid
  have hs : (-1 : ℤ)^((m-k)/2) * (-1 : ℤ)^((m-k)/2) = 1 := by
    rw [← mul_pow]
    simp
  change 0 ≤ (-1 : ℤ)^((m-k)/2+j) * p.coeff j
  rw [pow_add, mul_assoc, mul_comm ((-1 : ℤ)^j), h, ← mul_assoc, hs, one_mul]
  exact hb j

end GaoHuang
