import Erdos62.Shift

/-!
The response tree is specified by its legal paths and by a relation describing
which *later* names occur below each option. The hypothesis on branches is
purely combinatorial. It quantifies over all announcements, including false
ones. No edge colouring appears in that hypothesis.
-/
namespace Erdos62

structure Responses (G : Digraph) (N : Type) (k : ℕ) where
  legal : N → Finset G.V → Prop
  below : N → Finset G.V → Finset (Fin k) → N → Prop
  pair : G.V → N → N → Prop
  empty : ∀ x, legal x ∅
  extend : ∀ [DecidableEq G.V], ∀ {x y P S w}, legal x P → P.card < k → below x P S y →
    pair w x y → legal x (insert w P)

namespace Responses
variable {G D : Digraph} {N : Type} {k : ℕ} (T : Responses G N k)

/-- Route each arrow on the small template to an incoming vertex for the
destination's chosen path. The earlier name may vary with the arrow. -/
def Routes (D : Digraph) : Prop :=
  ∀ (P : N → Finset G.V) (S : N → Finset (Fin k)), (∀ x, T.legal x (P x)) →
    ∃ r : D.V → N, ∀ ⦃i j⦄, D.edge i j →
      ∃ (x : N) (w : G.V), S x = S (r i) ∧ T.below x (P x) (S x) (r j) ∧
        T.pair w x (r j) ∧ ∀ z ∈ P (r j), G.edge w z

theorem maximal_path [Fintype G.V] (f : G.V → Fin k) (x : N) :
    ∃ P, T.legal x P ∧ ∀ ⦃y w⦄, T.below x P (P.image f) y →
      T.pair w x y → f w ∈ P.image f := by
  classical
  let L : Finset (Finset G.V) :=
    Finset.univ.filter fun P => T.legal x P ∧ P.card = (P.image f).card
  have hn : L.Nonempty := by
    refine ⟨∅, ?_⟩
    simp [L, T.empty]
  obtain ⟨P, hp, m⟩ := Finset.exists_max_image L Finset.card hn
  obtain ⟨hl, he⟩ := (Finset.mem_filter.mp hp).2
  refine ⟨P, hl, ?_⟩
  intro y w hbt hw
  by_contra nf
  have nw : w ∉ P := fun hw' => nf (Finset.mem_image_of_mem f hw')
  have bound := Finset.card_le_univ (insert (f w) (P.image f))
  rw [Finset.card_insert_of_notMem nf, Fintype.card_fin] at bound
  have lt : P.card < k := by rw [he]; exact bound
  have good : insert w P ∈ L := by
    refine Finset.mem_filter.mpr ⟨Finset.mem_univ _, T.extend hl lt hbt hw, ?_⟩
    rw [Finset.card_insert_of_notMem nw, Finset.image_insert, Finset.card_insert_of_notMem nf, he]
  exact (Nat.not_succ_le_self _) (by
    simpa only [Finset.card_insert_of_notMem nw] using m _ good)

/-- A colouring of the large graph yields a palette colouring of the template. -/
theorem descent [Fintype G.V] (rt : T.Routes D) {f : G.V → Fin k}
    (hf : Proper G f) : ∃ g : D.V → Finset (Fin k), Proper D g := by
  choose P hP hc using T.maximal_path f
  let S : N → Finset (Fin k) := fun x => (P x).image f
  obtain ⟨r, hr⟩ := rt P S hP
  refine ⟨S ∘ r, ?_⟩
  intro i j e eq
  obtain ⟨x, w, hx, hb, hw, adj⟩ := hr e
  have mem : f w ∈ S x := hc x hb hw
  change S (r i) = S (r j) at eq
  rw [hx, eq] at mem
  obtain ⟨z, hz, he⟩ := Finset.mem_image.mp mem
  exact hf (adj z hz) he.symm

theorem obstruction [Fintype G.V] {n d : ℕ}
    (rt : T.Routes (shift n d)) (hn : tower d (2 ^ k) < n) :
    ∀ f : G.V → Fin k, ¬ Proper G f := by
  intro f hf
  obtain ⟨g, hg⟩ := T.descent rt hf
  have b := shift_bound hg
  rw [Fintype.card_finset, Fintype.card_fin] at b
  exact Nat.not_lt_of_ge b hn

end Responses
end Erdos62
