import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Prod
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

/- Cross-intersection counting for two sides of a directed path.
   Each endpoint lists at most k*b opposite vertices hit by its marks. -/
namespace Erdos62.CrossLabels
open Finset
variable {V L : Type}

def charged [DecidableEq V] [DecidableEq L] (S : V → Finset L) (T : Finset L) (Y : Finset V) :=
  T.biUnion fun a => Y.filter (fun y => a ∈ S y)

theorem bound (S : V → Finset L) (T : Finset L) (Y : Finset V)
    [DecidableEq V] [DecidableEq L] (k b : ℕ) (ht : T.card ≤ b)
    (hs : ∀ a, (Y.filter fun y => a ∈ S y).card ≤ k) :
    (charged S T Y).card ≤ b*k := by
  classical
  unfold charged
  calc
    _ ≤ ∑ a ∈ T, (Y.filter fun y => a ∈ S y).card := card_biUnion_le
    _ ≤ ∑ _a ∈ T, k := Finset.sum_le_sum (fun a _ => hs a)
    _ = T.card*k := by simp
    _ ≤ b*k := Nat.mul_le_mul_right _ ht

theorem separate (X Y : Finset V) (F : V → Finset V) (m : ℕ)
    (equal : X.card = Y.card) (many : 2*m < X.card)
    (small : ∀ x, (F x).card ≤ m) :
    ∃ x ∈ X, ∃ y ∈ Y, y ∉ F x ∧ x ∉ F y := by
  classical
  let U := X.biUnion fun x => ({x} : Finset V) ×ˢ F x
  let W := Y.biUnion fun y => F y ×ˢ ({y} : Finset V)
  have bu : U.card ≤ X.card*m := by
    refine le_trans card_biUnion_le ?_
    simpa using Finset.sum_le_sum (s := X) (f := fun x => (F x).card)
      (g := fun _ => m) (fun x _ => small x)
  have bw : W.card ≤ Y.card*m := by
    refine le_trans card_biUnion_le ?_
    simpa using Finset.sum_le_sum (s := Y) (f := fun y => (F y).card)
      (g := fun _ => m) (fun y _ => small y)
  by_contra! h
  have sub : X ×ˢ Y ⊆ U ∪ W := by
    intro p hp
    obtain ⟨x,y⟩ := p
    obtain ⟨hx,hy⟩ := mem_product.mp hp
    by_cases e : y ∈ F x
    · exact mem_union_left _ (mem_biUnion.mpr ⟨x,hx,mem_product.mpr ⟨by simp,e⟩⟩)
    · exact mem_union_right _ (mem_biUnion.mpr ⟨y,hy,mem_product.mpr ⟨h x hx y hy e,by simp⟩⟩)
  have tot := le_trans (card_le_card sub) (card_union_le U W)
  rw [card_product, ←equal] at tot
  rw [←equal] at bw
  have hp := Nat.mul_lt_mul_of_pos_left many (show 0 < X.card by omega)
  nlinarith
end Erdos62.CrossLabels
