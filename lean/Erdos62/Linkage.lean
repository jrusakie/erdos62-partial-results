import Erdos62.Defect
import Mathlib.Data.Finset.Prod

/- The parity correction and cut lower bound for prescribed subdivisions.
   Each edge e of the template has endpoints a e, b e. The j-th colour on
   its replacement path is c e j. Disjoint paths have distinct edge slots
   (e,j), even when their first or last vertices coincide. -/
namespace Erdos62.Linkage

theorem increase (target old : ℕ) (large : old ≤ target)
    (parity : target % 2 = old % 2) :
    ∃ r : ℕ, target = old + 2 * r := by
  exact ⟨(target - old) / 2, by omega⟩

theorem path_loss (c : ℕ → Bool) (n : ℕ) (parity : n % 2 = 1)
    (same : c n = c 0) : ∃ j < n, c j = c (j+1) := by
  by_contra h
  exact Defect.odd c n parity same (fun j hj he => h ⟨j,hj,he⟩)

open Finset
variable {E V : Type} [DecidableEq E]

theorem charge (edges : Finset E) (a b : E → V) (col : V → Bool)
    (c : E → ℕ → Bool) (n : ℕ) (parity : n % 2 = 1)
    (start : ∀ e ∈ edges, c e 0 = col (a e))
    (stop : ∀ e ∈ edges, c e n = col (b e)) :
    (edges.filter fun e => col (a e) = col (b e)).card ≤
    ((edges ×ˢ range n).filter fun p => c p.1 p.2 = c p.1 (p.2+1)).card := by
  let losses := (edges ×ˢ range n).filter fun p => c p.1 p.2 = c p.1 (p.2+1)
  have h : (edges.filter fun e => col (a e) = col (b e)) ⊆ losses.image Prod.fst := by
    intro e he
    obtain ⟨mem, eq⟩ := mem_filter.mp he
    obtain ⟨j,hj,hc⟩ := path_loss (c e) n parity (by rw [stop e mem, start e mem, eq])
    exact mem_image.mpr ⟨(e,j), mem_filter.mpr
      ⟨mem_product.mpr ⟨mem,mem_range.mpr hj⟩,hc⟩,rfl⟩
  exact (card_le_card h).trans card_image_le

theorem scale (m bad τ ℓ g M : ℕ) (positive : 0 < ℓ) (nonempty : 0 < m)
    (loss : m ≤ 4 * bad) (transfer : bad ≤ τ) (large : 4 * M < g) :
    M * (ℓ * m) < (ℓ * g) * τ := by
  have ht : 0 < τ := by omega
  have h : M * m < g * τ := by
    calc
      M * m ≤ M * (4 * τ) := Nat.mul_le_mul_left _ (by omega)
      _ = 4 * M * τ := by ac_rfl
      _ < g * τ := Nat.mul_lt_mul_of_pos_right large ht
  calc
    M * (ℓ * m) = ℓ * (M * m) := by ac_rfl
    _ < ℓ * (g * τ) := Nat.mul_lt_mul_of_pos_left h positive
    _ = (ℓ * g) * τ := by ac_rfl
end Erdos62.Linkage
