import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Basic
import Mathlib.Data.Finset.Union

/- Finite representatives for testing sets of bounded size. -/
namespace Erdos62.FiniteTests

variable {V : Type}
def Hits (F : Set (Finset V)) (S : Finset V) :=
  ∀ M ∈ F, ∃ t ∈ S, t ∈ M

theorem representatives (k : ℕ) (F : Set (Finset V)) :
    ∃ B : Finset (Finset V), (↑B : Set (Finset V)) ⊆ F ∧
      ∀ S : Finset V, S.card ≤ k → Hits ↑B S → Hits F S := by
  classical
  induction k generalizing F with
  | zero =>
    by_cases h : ∃ M, M ∈ F
    · obtain ⟨M,hm⟩ := h
      refine ⟨{M},by simpa,?_⟩
      intro S hs hit
      obtain ⟨t,ht,_⟩ := hit M (by simp)
      have empty := Finset.card_eq_zero.mp (Nat.eq_zero_of_le_zero hs)
      simp [empty] at ht
    · exact ⟨∅,by simp,fun _ _ _ M hm => False.elim (h ⟨M,hm⟩)⟩
  | succ k ih =>
    by_cases h : ∃ M, M ∈ F
    · obtain ⟨M,hm⟩ := h
      choose B sub good using fun t : V => ih {N ∈ F | t ∉ N}
      refine ⟨insert M (M.biUnion B),?_,?_⟩
      · intro N hn
        rcases Finset.mem_insert.mp hn with rfl | hn
        · exact hm
        obtain ⟨t,_,ht⟩ := Finset.mem_biUnion.mp hn
        exact (sub t ht).1
      intro S hs hit
      obtain ⟨t,ht,tm⟩ := hit M (by simp)
      have reduced : Hits ↑(B t) (S.erase t) := by
        intro N hn
        obtain ⟨u,hu,un⟩ := hit N (Finset.mem_insert_of_mem
          (Finset.mem_biUnion.mpr ⟨t,tm,hn⟩))
        have ne : u ≠ t := fun eq => (sub t hn).2 (eq ▸ un)
        exact ⟨u,Finset.mem_erase.mpr ⟨ne,hu⟩,un⟩
      have small : (S.erase t).card ≤ k := by
        rw [Finset.card_erase_of_mem ht]
        omega
      intro N hn
      by_cases yes : t ∈ N
      · exact ⟨t,ht,yes⟩
      obtain ⟨u,hu,un⟩ := good t _ small reduced N ⟨hn,yes⟩
      exact ⟨u,Finset.mem_of_mem_erase hu,un⟩
    · exact ⟨∅,by simp,fun _ _ _ M hm => False.elim (h ⟨M,hm⟩)⟩

end Erdos62.FiniteTests
