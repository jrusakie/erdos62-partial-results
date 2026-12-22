import Mathlib.Combinatorics.Pigeonhole
import Mathlib.Data.Fin.Tuple.Basic
import Mathlib.Data.Fintype.BigOperators

/-!
A finite product version of pigeonholing. One colour can itself be
the entire vector of palettes of all phase sets at a given step.
-/
namespace Erdos62

def side (q m : ℕ) : ℕ → ℕ
  | 0 => m
  | t + 1 => max (side q m t) (q ^ (side q m t ^ t) * m + 1)

theorem side_le (q m t : ℕ) : m ≤ side q m t := by
  induction t with
  | zero => exact le_rfl
  | succ t ih => rw [side]; exact le_trans ih (le_max_left _ _)

theorem large_fibre {B : Type} [Fintype B] {m n : ℕ} (f : Fin n → B)
    (h : Fintype.card B * m < n) :
    ∃ (e : Fin m ↪ Fin n) (b : B), ∀ i, f (e i) = b := by
  classical
  obtain ⟨b, hb⟩ := Fintype.exists_lt_card_fiber_of_mul_lt_card f
    (n := m) (by rwa [Fintype.card_fin])
  have c : Fintype.card (Fin m) ≤ Fintype.card {i // f i = b} := by
    rw [Fintype.card_fin, Fintype.card_subtype]
    exact hb.le
  obtain ⟨e⟩ := Function.Embedding.nonempty_of_card_le c
  exact ⟨e.trans (Function.Embedding.subtype _), b, fun i => (e i).property⟩

theorem product_box {B : Type} [Fintype B] (m t : ℕ)
    (f : (Fin t → Fin (side (Fintype.card B) m t)) → B) :
    ∃ (e : Fin t → (Fin m ↪ Fin (side (Fintype.card B) m t))) (b : B),
      ∀ a : Fin t → Fin m, f (fun i => e i (a i)) = b := by
  classical
  let q := Fintype.card B
  induction t with
  | zero =>
    exact ⟨Fin.elim0, f Fin.elim0, fun a => congrArg f (Subsingleton.elim _ _)⟩
  | succ t ih =>
    let l := side q m t
    let L := side q m (t+1)
    have h : l ≤ L := le_max_left _ _
    let F (i : Fin L) (u : Fin t → Fin l) : B :=
      f (Fin.cons (α := fun _ => Fin L) i (fun j => Fin.castLE h (u j)))
    have c : Fintype.card ((Fin t → Fin l) → B) * m < L := by
      rw [Fintype.card_fun, Fintype.card_fun, Fintype.card_fin, Fintype.card_fin]
      exact Nat.lt_of_succ_le (le_max_right _ _)
    obtain ⟨e₀, g, hg⟩ := large_fibre F c
    obtain ⟨e, b, hb⟩ := ih g
    let E : Fin (t + 1) → (Fin m ↪ Fin L) :=
      Fin.cons (α := fun _ => Fin m ↪ Fin L) e₀ (fun i => (e i).trans (Fin.castLEEmb h))
    refine ⟨E, b, ?_⟩
    intro a
    let u : Fin t → Fin l := fun i => e i (a i.succ)
    calc
      _ = F (e₀ (a 0)) u := by
          apply congrArg f
          funext j
          cases j using Fin.cases with
          | zero => rfl
          | succ j => simp [E, u]
      _ = g u := congrFun (hg (a 0)) u
      _ = b := hb (fun i => a i.succ)

end Erdos62
