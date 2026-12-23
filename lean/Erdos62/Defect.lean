import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Filter
import Mathlib.Tactic.Linarith

/- A Boolean bipartition turns a defective colouring into a cut
   whose crossing edges were monochromatic. -/
namespace Erdos62.Defect
variable {V : Type}

def crossing (N : V → Finset V) (flip : V → Bool) (x : V) :=
  (N x).filter (fun y => flip x ≠ flip y)

def same (N : V → Finset V) (c : V → Bool) (x : V) :=
  (N x).filter (fun y => c x = c y)

theorem rigid (N : V → Finset V) (base c : V → Bool) (d : ℕ)
    (bip : ∀ x, ∀ y ∈ N x, base x ≠ base y)
    (defect : ∀ x, (same N c x).card ≤ d)
    (mix : ∀ f : V → Bool, (∃ u v, f u ≠ f v) →
       ∃ x, d < (crossing N f x).card) (u v : V) (uv : base u ≠ base v) :
    c u ≠ c v := by
  let f := fun x => decide (base x = c x)
  intro h
  have diff : f u ≠ f v := by
    unfold f
    revert uv h
    cases base u <;> cases base v <;> cases c u <;> cases c v <;> decide
  obtain ⟨x,hx⟩ := mix f ⟨u,v,diff⟩
  have sub : crossing N f x ⊆ same N c x := by
    intro y hy
    obtain ⟨e,sep⟩ := Finset.mem_filter.mp hy
    refine Finset.mem_filter.mpr ⟨e,?_⟩
    have ne := bip x y e
    unfold f at sep
    revert ne sep
    cases base x <;> cases base y <;> cases c x <;> cases c y <;> decide
  exact (not_lt.mpr ((Finset.card_le_card sub).trans (defect x))) hx

theorem alternate (a : ℕ → Bool) (n : ℕ)
    (step : ∀ j < n, a j ≠ a (j+1)) :
    a n = if n % 2 = 0 then a 0 else !(a 0) := by
  induction n with
  | zero => simp
  | succ n ih =>
    have prev := ih fun j h => step j (by omega)
    have ne := step n (by omega)
    have r : a (n+1) = !(a n) := by
      revert ne
      cases a n <;> cases a (n+1) <;> decide
    rw [r,prev]
    split <;> split <;> simp <;> omega

theorem odd (a : ℕ → Bool) (n : ℕ) (parity : n % 2 = 1)
    (closed : a n = a 0) (step : ∀ j < n, a j ≠ a (j+1)) : False := by
  have h := alternate a n step
  rw [closed,parity] at h
  cases h0 : a 0 <;> simp [h0] at h
end Erdos62.Defect
