import Mathlib.Order.Filter.Ultrafilter.Basic
import Mathlib.Order.Filter.AtTopBot.Basic
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.Sets
import Mathlib.Data.Finset.Lattice.Union
import Mathlib.Data.Finset.Prod

/-! Synchronizing a sequence of finite boxes with a final graph.
The breadth-first-search property of that graph is an explicit hypothesis.
The families of admissible boxes can vary with the index. -/
namespace Erdos62.CycleBoxes
open Filter
variable {A B C : Type}

def Ramsey (R : ℕ → Set (Finset A)) : Prop :=
  ∀ (I : Type) [Fintype I] [Nonempty I], ∀ N : ℕ, ∃ n ≥ N,
    ∀ c : A → I, ∃ s ∈ R n, ∃ i, ∀ x ∈ s, c x = i

/-- The positive subsets of a layer cannot be covered by countably many
small subsets. Each positive subset supplies cycles from its root paths. -/
def Layer (T : ℕ → Set (Finset B)) (D : Type) (b : B → C) : Prop :=
  ∃ (i : C) (N : ℕ) (Y : Set B) (P : B → Finset B) (large : Set B → Prop),
    (∀ y ∈ Y, ∀ z ∈ P y, b z = i) ∧
    (∀ f : Y → D, ∃ d, large {y | ∃ h : y ∈ Y, f ⟨y,h⟩ = d}) ∧
    (∀ W, large W → W.Nonempty) ∧
    ∀ W, large W → ∀ n ≥ N, ∃ t ∈ T n, ∀ z ∈ t, ∃ y ∈ W, z ∈ P y

variable [Fintype C] [Nonempty C] {R : ℕ → Set (Finset A)} {T : ℕ → Set (Finset B)}

/-- A coherent finite column pattern. Only finite restrictions are realized. -/
theorem columns (h : Ramsey R) (c : ℕ → A → B → C) :
    ∃ b : B → C, ∀ (N : ℕ) (F : Finset B), ∃ n ≥ N, ∃ s ∈ R n,
      ∀ y ∈ F, ∀ x ∈ s, c n x y = b y := by
  classical
  let J := ℕ × Finset B
  have one (j : J) : ∃ n ≥ j.1, ∃ s ∈ R n, ∃ v : B → C,
      ∀ y ∈ j.2, ∀ x ∈ s, c n x y = v y := by
    obtain ⟨n,hn,r⟩ := h (↥j.2 → C) j.1
    obtain ⟨s,hs,i,hi⟩ := r (fun x y => c n x y)
    refine ⟨n,hn,s,hs,fun y => if hy : y ∈ j.2 then i ⟨y,hy⟩ else Classical.arbitrary C,?_⟩
    intro y hy x hx
    simpa [hy] using congrFun (hi x hx) (⟨y,hy⟩ : ↥j.2)
  choose n hn s hs v hv using one
  let u := Ultrafilter.of (atTop : Filter J)
  have pick (y : B) : ∃ i, ∀ᶠ j in (u : Filter J), v j y = i := by
    apply Ultrafilter.eventually_exists_iff.mp
    exact Eventually.of_forall fun j => ⟨v j y,rfl⟩
  choose b hb using pick
  refine ⟨b,?_⟩
  intro N F
  have big : ∀ᶠ j in (u : Filter J), (N,F) ≤ j :=
    (eventually_ge_atTop (N,F)).filter_mono (Ultrafilter.of_le _)
  have agree : ∀ᶠ j in (u : Filter J), ∀ y ∈ F, v j y = b y :=
    (eventually_all_finset F).mpr fun y _ => hb y
  obtain ⟨j,hj,he⟩ := (big.and agree).exists
  exact ⟨n j, le_trans hj.1 (hn j), s j, hs j, fun y hy x hx =>
    (hv j y (hj.2 hy) x hx).trans (he y hy)⟩

theorem synchronize (h : Ramsey R) (g : ∀ b : B → C, Layer T (ℕ × Finset A) b)
    (c : ℕ → A → B → C) :
    ∃ n, ∃ s ∈ R n, ∃ t ∈ T n, ∃ i, ∀ x ∈ s, ∀ y ∈ t, c n x y = i := by
  classical
  obtain ⟨b,hb⟩ := columns h c
  obtain ⟨i,N,Y,P,large,mono,fibre,positive,cycles⟩ := g b
  have one (y : Y) : ∃ d : ℕ × Finset A, N ≤ d.1 ∧ d.2 ∈ R d.1 ∧
      ∀ z ∈ P y, ∀ x ∈ d.2, c d.1 x z = i := by
    obtain ⟨n,hn,s,hs,eq⟩ := hb N (P y)
    exact ⟨(n,s),hn,hs,fun z hz x hx =>
      (eq z hz x hx).trans (mono y y.property z hz)⟩
  choose f hf using one
  obtain ⟨d,hd⟩ := fibre f
  let W := {y | ∃ h : y ∈ Y, f ⟨y,h⟩ = d}
  have good (y : B) (hy : y ∈ W) : N ≤ d.1 ∧ d.2 ∈ R d.1 ∧
      ∀ z ∈ P y, ∀ x ∈ d.2, c d.1 x z = i := by
    obtain ⟨hy,e⟩ := hy
    rw [← e]
    exact hf ⟨y,hy⟩
  obtain ⟨w,hw⟩ := positive W hd
  obtain ⟨t,ht,ht'⟩ := cycles W hd d.1 (good w hw).1
  refine ⟨d.1,d.2,(good w hw).2.1,t,ht,i,?_⟩
  intro x hx z hz
  obtain ⟨y,hy,pz⟩ := ht' z hz
  exact (good y hy).2.2 z pz x hx

/-- Each index in I gives a test that can be enforced by an extension.
X is the type of legal finite extensions. D describes the colouring on
the fixed matching. No global selection of colourings is required. -/
theorem avoid {I X D : Type} (ok : X → D → Prop)
    (passes : I → D → Prop)
    (live : ∀ F, ∃ d, ok F d)
    (force : ∀ i F, ∃ G, ∀ d, ok G d → ok F d ∧ passes i d)
    (start : X) (s : Finset I) : ∃ d, ∀ i ∈ s, passes i d := by
  classical
  have grow (t : Finset I) : ∃ F, ∀ d, ok F d → ∀ i ∈ t, passes i d := by
    induction t using Finset.induction_on with
    | empty => exact ⟨start,by simp⟩
    | @insert i t _ ih =>
      obtain ⟨F,hF⟩ := ih
      obtain ⟨G,hG⟩ := force i F
      refine ⟨G,?_⟩
      intro d hd j hj
      rcases Finset.mem_insert.mp hj with e|e
      · subst j
        exact (hG d hd).2
      · exact hF d (hG d hd).1 j e
  obtain ⟨F,hF⟩ := grow s
  obtain ⟨d,hd⟩ := live F
  exact ⟨d,hF d hd⟩
end Erdos62.CycleBoxes
