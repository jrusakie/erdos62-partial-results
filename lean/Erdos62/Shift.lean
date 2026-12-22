import Mathlib.Data.Fintype.Powerset
import Mathlib.Data.Finset.Max
import Mathlib.Data.Fintype.Pigeonhole

/-!
Directed shifts, indexed starting at one. The vertices at the next level are
the arrows at this level. In particular there are no parallel arrows.
-/
namespace Erdos62

structure Digraph where
  V : Type
  edge : V → V → Prop

def Proper {C : Type} (G : Digraph) (f : G.V → C) : Prop :=
  ∀ ⦃x y⦄, G.edge x y → f x ≠ f y

def Digraph.line (G : Digraph) : Digraph where
  V := {p : G.V × G.V // G.edge p.1 p.2}
  edge x y := x.val.2 = y.val.1

def outColors {C : Type} {G : Digraph} (f : G.line.V → C) (x : G.V) : Set C :=
  {a | ∃ (y : G.V) (e : G.edge x y), f ⟨(x, y), e⟩ = a}

theorem line_descent {C : Type} {G : Digraph} {f : G.line.V → C}
    (h : Proper G.line f) : Proper G (outColors (G := G) f) := by
  intro x y e eq
  have hc : f ⟨(x, y), e⟩ ∈ outColors (G := G) f x := ⟨y, e, rfl⟩
  rw [eq] at hc
  obtain ⟨z, e', he⟩ := hc
  exact h (x := ⟨(x, y), e⟩) (y := ⟨(y, z), e'⟩) rfl he.symm

def ordered (n : ℕ) : Digraph where
  V := Fin n
  edge x y := x < y

/-- The order of the shift is one more than the iteration count. -/
def shift (n : ℕ) : ℕ → Digraph
  | 0 => ordered n
  | d + 1 => (shift n d).line

def tower : ℕ → ℕ → ℕ
  | 0, q => q
  | d + 1, q => tower d (2 ^ q)

theorem shift_bound {n d : ℕ} {C : Type} [Fintype C]
    {f : (shift n d).V → C} (h : Proper (shift n d) f) :
    n ≤ tower d (Fintype.card C) := by
  induction d generalizing C with
  | zero =>
    change Fin n → C at f
    have inj : Function.Injective f := by
      intro i j e
      rcases lt_trichotomy i j with hij | hij | hij
      · exact (h (x := i) (y := j) hij e).elim
      · exact hij
      · exact (h (x := j) (y := i) hij e.symm).elim
    simpa [tower] using Fintype.card_le_of_injective f inj
  | succ d ih =>
    change Proper (shift n d).line f at h
    simpa [tower] using ih (line_descent (G := shift n d) (f := f) h)

/-- An explicit finite non-colourability threshold for every shift order. -/
theorem shift_obstruction (d k : ℕ) :
    ∃ n : ℕ, ∀ f : (shift n d).V → Finset (Fin k), ¬ Proper (shift n d) f := by
  refine ⟨tower d (2 ^ k) + 1, ?_⟩
  intro f h
  have bad := shift_bound h
  rw [Fintype.card_finset, Fintype.card_fin] at bad
  exact Nat.not_succ_le_self _ bad

end Erdos62
