import Mathlib

namespace OeisA113010

-- Definition from FormalConjectures/OEIS/113010.lean.
def a (n : ℕ) : ℕ :=
  ((10).digits n).length ^ (List.sum ((10).digits n))

def candidateExponent (d : ℕ) : ℕ := Nat.log d (10 ^ d - 1)

theorem forced_exponent {d n : ℕ} (hd : 10 ≤ d)
    (hlen : (Nat.digits 10 n).length = d) (hfix : a n = n) :
    candidateExponent d = (Nat.digits 10 n).sum := by
  have hn : n ≠ 0 := by
    rintro rfl
    simp at hlen
    omega
  have hu := Nat.lt_base_pow_length_digits (b := 10) (m := n) (by decide)
  have hl := Nat.base_pow_length_digits_le 10 n (by decide) hn
  rw [hlen] at hu hl
  have hp : d ^ (Nat.digits 10 n).sum = n := by simpa [a, hlen] using hfix
  apply Nat.log_eq_of_pow_le_of_lt_pow
  · rw [hp]
    omega
  · rw [pow_succ, hp]
    have hmul : 10*n ≤ n*d := by
      simpa [Nat.mul_comm] using (Nat.mul_le_mul_right n hd)
    have hpos : 0 < (10 : ℕ)^d := by positivity
    omega

theorem fixed_iff_candidate {d n : ℕ} (hd : 10 ≤ d)
    (hlen : (Nat.digits 10 n).length = d) :
    a n = n ↔ n = d ^ candidateExponent d ∧
      (Nat.digits 10 n).sum = candidateExponent d := by
  constructor
  · intro h
    have he := forced_exponent hd hlen h
    exact ⟨by simpa [a, hlen, he] using h.symm, he.symm⟩
  · rintro ⟨hp, hs⟩
    simpa [a, hlen, hs] using hp.symm

theorem unique_at_length {d m n : ℕ} (hd : 10 ≤ d)
    (hm : (Nat.digits 10 m).length = d) (hn : (Nat.digits 10 n).length = d)
    (hfm : a m = m) (hfn : a n = n) : m = n :=
  ((fixed_iff_candidate hd hm).mp hfm).1.trans
    ((fixed_iff_candidate hd hn).mp hfn).1.symm

set_option maxRecDepth 10000 in
set_option maxHeartbeats 3000000 in
private theorem small_powers : ∀ (d : Fin 10) (s : Fin 30),
    (Nat.digits 10 (d.val ^ s.val)).length = d.val →
    (Nat.digits 10 (d.val ^ s.val)).sum = s.val →
    d.val ^ s.val = 1 ∨ d.val ^ s.val = 32 := by decide +kernel

theorem small_length {n : ℕ} (hlen : (Nat.digits 10 n).length < 10)
    (hfix : a n = n) : n = 1 ∨ n = 32 := by
  let d := (Nat.digits 10 n).length
  let s := (Nat.digits 10 n).sum
  have hp : d ^ s = n := hfix
  by_cases hd : 2 ≤ d
  · have hu := Nat.lt_base_pow_length_digits (b := 10) (m := n) (by decide)
    have hle : 10 ^ d ≤ (10 : ℕ) ^ 9 :=
      Nat.pow_le_pow_right (by decide) (by dsimp [d]; omega)
    have hs : s < 30 := by
      by_contra! h
      have hlo : (2 : ℕ)^30 ≤ d^s :=
        (Nat.pow_le_pow_left hd 30).trans (Nat.pow_le_pow_right (by omega) h)
      change n < 10 ^ d at hu
      rw [hp] at hlo
      norm_num at hlo hle
      omega
    simpa only [hp] using (small_powers ⟨d, hlen⟩ ⟨s, hs⟩
      (congrArg (fun t => (Nat.digits 10 t).length) hp)
      (congrArg (fun t => (Nat.digits 10 t).sum) hp))
  · rcases (show d = 0 ∨ d = 1 by omega) with h | h
    · have hu := Nat.lt_base_pow_length_digits (b := 10) (m := n) (by decide)
      change n < 10 ^ d at hu
      rw [h] at hu
      simp at hu
      rw [hu] at hfix
      exact False.elim ((by decide : a 0 ≠ 0) hfix)
    · rw [h, one_pow] at hp
      exact Or.inl hp.symm

theorem question_iff_lengths :
    (∃ n : ℕ, a n = n ∧ n ≠ 1 ∧ n ≠ 32) ↔
      ∃ d : ℕ, 10 ≤ d ∧
        (Nat.digits 10 (d ^ candidateExponent d)).length = d ∧
        (Nat.digits 10 (d ^ candidateExponent d)).sum = candidateExponent d := by
  constructor
  · rintro ⟨n, hf, h1, h32⟩
    let d := (Nat.digits 10 n).length
    have hd : 10 ≤ d := by
      by_contra! h
      exact (small_length h hf).elim h1 h32
    obtain ⟨hc, hs⟩ := (fixed_iff_candidate hd (rfl : (Nat.digits 10 n).length = d)).mp hf
    exact ⟨d, hd, hc ▸ rfl, by simpa only [← hc] using hs⟩
  · rintro ⟨d, hd, hl, hs⟩
    refine ⟨_, (fixed_iff_candidate hd hl).mpr ⟨rfl, hs⟩, ?_, ?_⟩
    · intro h
      rw [h] at hl
      have : (Nat.digits 10 1).length = 1 := by decide
      omega
    · intro h
      rw [h] at hl
      have : (Nat.digits 10 32).length = 2 := by decide
      omega

end OeisA113010
