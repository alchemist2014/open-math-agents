import Mathlib

namespace OMA.S_oeis_a033093

def a (n : ℕ) : ℕ :=
  ∑ b ∈ Finset.Icc 2 (n + 1), ((Nat.digits b n).filter (· = 0)).length

end OMA.S_oeis_a033093

namespace A033093

open OMA.S_oeis_a033093

private theorem binary_ones (digits : List ℕ) (h : ∀ d ∈ digits, d = 1) :
    Nat.ofDigits 2 digits + 1 = 2 ^ digits.length := by
  induction digits with
  | nil => rfl
  | cons x xs ih =>
    have hx : x = 1 := h _ (by simp)
    have ht := ih (fun d hd => h d (by simp [hd]))
    rw [Nat.ofDigits_cons, hx, List.length_cons, pow_succ, ← ht]
    omega

theorem binary_zero {n : ℕ} (h : ∀ k : ℕ, n ≠ 2 ^ k - 1) :
    0 ∈ Nat.digits 2 n := by
  by_contra hzero
  have hones : ∀ d ∈ Nat.digits 2 n, d = 1 := by
    intro d hd
    have hlt : d < 2 := Nat.digits_lt_base (by decide) hd
    have hne : d ≠ 0 := fun he => hzero (he ▸ hd)
    omega
  have hall := binary_ones _ hones
  rw [Nat.ofDigits_digits] at hall
  exact h (Nat.digits 2 n).length (by omega)

theorem lower_bound {b n : ℕ} (hb : 2 ≤ b) (hbn : b < n) :
    ((Nat.digits b n).filter (· = 0)).length + 1 ≤ a n := by
  let z := fun t => ((Nat.digits t n).filter (· = 0)).length
  have hsub : ({b,n} : Finset ℕ) ⊆ Finset.Icc 2 (n+1) := by
    intro x hx
    simp only [Finset.mem_insert, Finset.mem_singleton] at hx
    apply Finset.mem_Icc.mpr
    omega
  have sum := Finset.sum_le_sum_of_subset (f := z) hsub
  rw [Finset.sum_pair (by omega)] at sum
  have hn : 1 ≤ z n := by
    dsimp [z]
    rw [Nat.digits_def' (by omega) (by omega), Nat.mod_self]
    simp
  change _ ≤ ∑ t ∈ Finset.Icc 2 (n+1), z t
  exact (Nat.add_le_add_left hn _).trans sum

private theorem zero_counts {l : List ℕ} (h : 0 ∈ l) :
    1 ≤ (l.filter (· = 0)).length := by
  have hm : 0 ∈ l.filter (· = 0) := by simpa using h
  exact List.length_pos_of_mem hm

theorem non_mersenne {n : ℕ} (hn : 2 < n) (h : ∀ k : ℕ, n ≠ 2 ^ k - 1) : 2 ≤ a n :=
  (Nat.add_le_add_right (zero_counts (binary_zero h)) 1).trans (lower_bound (by decide) hn)

theorem ternary_class {n : ℕ} (hn : 3 < n) (h : n % 9 = 1) : 2 ≤ a n := by
  have hzero : 0 ∈ Nat.digits 3 n := by
    rw [Nat.digits_def' (by decide) (by omega), Nat.digits_def' (by decide) (show 0 < n / 3 by omega)]
    simp [show n / 3 % 3 = 0 by omega]
  exact (Nat.add_le_add_right (zero_counts hzero) 1).trans (lower_bound (by decide) hn)

theorem mersenne_one_mod_six (t : ℕ) (ht : 0 < t) :
    2 ≤ a (2 ^ (6 * t + 1) - 1) := by
  have hpow : (2 ^ (6 * t + 1) : ℕ) % 9 = 2 := by
    rw [pow_succ, pow_mul, Nat.mul_mod, Nat.pow_mod]
    norm_num
  have hbig : 2 ^ 3 ≤ (2 ^ (6*t+1) : ℕ) := Nat.pow_le_pow_right (by decide) (by omega)
  apply ternary_class <;> omega

def exceptions : List ℕ := [11, 17, 29, 53, 71, 89, 119, 137, 173, 179]

private theorem mod_period (t r : ℕ) :
    2 ^ (180 * t + r + 2) % 2700 = 2 ^ (r + 2) % 2700 := by
  induction t with
  | zero => simp
  | succ t ih =>
    rw [show 180 * (t + 1) + r + 2 = 180 + (180 * t + r + 2) by omega, pow_add,
      Nat.mul_mod, ih, ← Nat.mul_mod, pow_add]
    have hc : (2 : ℕ) ^ 180 * (2 ^ r * 2 ^ 2) = 2 ^ r * 2 ^ 182 := by ring
    rw [hc]
    exact (Nat.ModEq.refl (2 ^ r)).mul (show 2 ^ 182 ≡ 2 ^ 2 [MOD 2700] by decide)

private theorem small_digit {b n : ℕ} (hb : 2 ≤ b) (hn : b ≤ n)
    (hd : n / b % b = 0) : 0 ∈ Nat.digits b n := by
  have hdiv : 0 < n / b := Nat.div_pos hn (by omega)
  rw [Nat.digits_def' (by omega) (by omega), Nat.digits_def' (by omega) hdiv, hd]
  simp

theorem mersenne_covered {k : ℕ} (hk : 7 ≤ k) (hcp : Nat.Coprime (k % 180) 180)
    (hx : k % 180 ∉ exceptions) : 2 ≤ a (2 ^ k - 1) := by
  have cert : ∀ j : Fin 180, Nat.Coprime ((j.val + 2) % 180) 180 →
      (j.val + 2) % 180 ∉ exceptions →
      let m := 2 ^ (j.val + 2) % 2700
      (m + 2699) % 9 < 3 ∨ (m + 2699) % 27 < 9 ∨
      (m + 2699) % 25 < 5 ∨ (m + 2699) % 100 < 10 := by decide +kernel
  let j : Fin 180 := ⟨(k - 2) % 180, Nat.mod_lt _ (by decide)⟩
  have hj : k = 180 * ((k - 2) / 180) + j.val + 2 := by dsimp [j]; omega
  have hr : (j.val + 2) % 180 = k % 180 := by dsimp [j]; omega
  have he := cert j (hr ▸ hcp) (hr ▸ hx)
  have hm : 2 ^ k % 2700 = 2 ^ (j.val + 2) % 2700 := by
    conv_lhs => rw [hj]
    exact mod_period _ _
  have hbig : 2 ^ 7 ≤ (2 ^ k : ℕ) := Nat.pow_le_pow_right (by decide) hk
  let n := 2 ^ k - 1
  have hlarge : 100 ≤ n := by dsimp [n]; omega
  have hcond : n / 3 % 3 = 0 ∨ n / 9 % 3 = 0 ∨ n / 5 % 5 = 0 ∨ n / 10 % 10 = 0 := by
    dsimp only at he
    rw [← hm] at he
    dsimp [n]
    omega
  have suff (b : ℕ) (hb : 2 ≤ b) (hlt : b < n) (hzero : 0 ∈ Nat.digits b n) : 2 ≤ a n :=
    (Nat.add_le_add_right (zero_counts hzero) 1).trans (lower_bound hb hlt)
  rcases hcond with h | h | h | h
  · exact suff 3 (by decide) (by omega) (small_digit (by decide) (by omega) h)
  · apply suff 3 (by decide) (by omega)
    rw [Nat.digits_def' (by decide) (show 0 < n by omega)]
    exact List.mem_cons_of_mem _ (small_digit (by decide) (by omega) (by rwa [Nat.div_div_eq_div_mul]))
  · exact suff 5 (by decide) (by omega) (small_digit (by decide) (by omega) h)
  · exact suff 10 (by decide) (by omega) (small_digit (by decide) (by omega) h)

private theorem two_zeros_of_dvd {b n : ℕ} (hb : 2 ≤ b) (hlt : b < n) (hd : b ∣ n) :
    2 ≤ a n := by
  have hz : 0 ∈ Nat.digits b n := by
    rw [Nat.digits_def' (by omega) (by omega), Nat.mod_eq_zero_of_dvd hd]
    simp
  exact (Nat.add_le_add_right (zero_counts hz) 1).trans (lower_bound hb hlt)

theorem transfer_ternary_zero {k : ℕ} (hk : 4 ≤ k) (hz : 0 ∈ Nat.digits 3 (2 ^ k)) :
    2 ≤ a (2 ^ k - 1) := by
  have hbig : 2 ^ 4 ≤ (2 ^ k : ℕ) := Nat.pow_le_pow_right (by decide) hk
  have hunit : 2 ^ k % 3 ≠ 0 := by
    intro h
    exact (by decide : ¬ 3 ∣ 2) (Nat.prime_three.dvd_of_dvd_pow (Nat.dvd_of_mod_eq_zero h))
  have htail : (2 ^ k - 1) / 3 = 2 ^ k / 3 := by omega
  rw [Nat.digits_def' (by decide) (by omega)] at hz
  have h : 0 ∈ Nat.digits 3 (2 ^ k / 3) :=
    (List.mem_cons.mp hz).resolve_left (Ne.symm hunit)
  have hz' : 0 ∈ Nat.digits 3 (2 ^ k - 1) := by
    rw [Nat.digits_def' (by decide) (by omega), htail]
    exact List.mem_cons_of_mem _ h
  exact (Nat.add_le_add_right (zero_counts hz') 1).trans (lower_bound (by decide) (by omega))

private theorem classification_from_mersenne (K : ℕ)
    (check : ∀ k : ℕ, 4 ≤ k → k ≤ K → 2 ≤ a (2 ^ k - 1))
    {n : ℕ} (hn : 8 ≤ n) (hmax : n < 2 ^ (K + 1) - 1) : 2 ≤ a n := by
  by_cases hm : ∃ k : ℕ, n = 2 ^ k - 1
  · obtain ⟨k, rfl⟩ := hm
    have hk : 4 ≤ k := by
      by_contra! h
      interval_cases k <;> norm_num at hn
    have hkmax : k ≤ K := by
      by_contra! h
      have he : (2 : ℕ) ^ (K + 1) ≤ 2 ^ k := Nat.pow_le_pow_right (by decide) h
      omega
    exact check k hk hkmax
  · exact non_mersenne (by omega) (fun k he => hm ⟨k, he⟩)

theorem classification_from_ternary_check (K : ℕ)
    (check : ∀ k : ℕ, 5 ≤ k → k ≤ K → k ≠ 15 → 0 ∈ Nat.digits 3 (2 ^ k))
    {n : ℕ} (hn : 8 ≤ n) (hmax : n < 2 ^ (K + 1) - 1) : 2 ≤ a n := by
  apply classification_from_mersenne K _ hn hmax
  intro k hk hkmax
  by_cases h4 : k = 4
  · subst k
    exact two_zeros_of_dvd (b := 3) (by decide) (by decide) (by decide)
  by_cases h15 : k = 15
  · subst k
    exact two_zeros_of_dvd (b := 7) (by decide) (by decide) (by decide)
  exact transfer_ternary_zero hk (check k (by omega) hkmax h15)

private theorem mersenne_dvd {b d k : ℕ} (h : 1 ≡ 2 ^ d [MOD b]) (hd : d ∣ k) :
    b ∣ 2 ^ k - 1 := by
  obtain ⟨t, rfl⟩ := hd
  simpa only [one_pow, pow_mul] using (h.pow t).dvd'

theorem classification_from_coprime_check (K : ℕ)
    (check : ∀ k : ℕ, 5 ≤ k → k ≤ K → Nat.Coprime k 6 → 2 ≤ a (2 ^ k - 1))
    {n : ℕ} (hn : 8 ≤ n) (hmax : n < 2 ^ (K + 1) - 1) : 2 ≤ a n := by
  apply classification_from_mersenne K _ hn hmax
  intro k hk hkmax
  have big : 2 ^ 4 ≤ (2 ^ k : ℕ) := Nat.pow_le_pow_right (by decide) hk
  by_cases h2 : 2 ∣ k
  · exact two_zeros_of_dvd (b := 3) (by decide) (by omega)
      (mersenne_dvd (d := 2) (by decide) h2)
  by_cases h3 : 3 ∣ k
  · exact two_zeros_of_dvd (b := 7) (by decide) (by omega)
      (mersenne_dvd (d := 3) (by decide) h3)
  apply check k (by omega) hkmax
  change Nat.Coprime k (2 * 3)
  exact Nat.Coprime.mul_right (Nat.prime_two.coprime_iff_not_dvd.mpr h2).symm
    (Nat.prime_three.coprime_iff_not_dvd.mpr h3).symm

theorem finite_classification (K : ℕ)
    (check : ∀ k : ℕ, 5 ≤ k → k ≤ K → Nat.Coprime k 6 → 2 ≤ a (2 ^ k - 1))
    {n : ℕ} (hn : 1 ≤ n) (hmax : n < 2 ^ (K + 1) - 1) :
    a n = 1 ↔ n = 2 ∨ n = 3 ∨ n = 7 := by
  by_cases h : n < 8
  · interval_cases n <;> decide
  · have hi := classification_from_coprime_check K check (by omega) hmax
    omega

end A033093
