import Mathlib.Order.Basic

/- A rank inequality on simple paths can be transferred to walks
   after successively thinning the graph. The thinning hypothesis
   below packages the choice of finitely many cheap predecessors. -/
namespace Erdos62.RankTransfer
variable {V R : Type} [LinearOrder R]
abbrev Graph (V : Type) := V → V → Prop
def Step (G : Graph V) (s : Bool) (x y : V) := if s then G x y else G y x

inductive Trace (G : Graph V) (simple : Bool) :
    V → List Bool → V → List V → Prop where
  | nil (x : V) : Trace G simple x [] x [x]
  | cons {x y z s w L} : Step G s x y → Trace G simple y w z L →
      (simple = true → x ∉ L) → Trace G simple x (s::w) z (x::L)

theorem size {G : Graph V} {x z w L b} (p : Trace G b x w z L) :
    L.length = w.length + 1 := by
  induction p with
  | nil => rfl
  | cons _ _ _ ih => simp [ih]

variable {G H : Graph V}
theorem mono {b x z w L} (p : Trace H b x w z L) (sub : H ≤ G) :
    Trace G b x w z L := by
  induction p with
  | nil => exact .nil _
  | @cons x y _ s _ _ e _ f ih =>
    apply Trace.cons _ ih f
    cases s
    · exact sub y x e
    · exact sub x y e

-- Use an incidence-restricted version, so that isolated vertices in
-- a spanning subgraph do not require any predecessors.
def Starts (G : Graph V) (x : V) := ∃ y, G x y ∨ G y x

theorem starts {x y s} (e : Step G s x y) : Starts G x ∧ Starts G y := by
  cases s
  · exact ⟨⟨y,.inr e⟩,⟨x,.inl e⟩⟩
  · exact ⟨⟨y,.inl e⟩,⟨x,.inr e⟩⟩

def Rich (High : Graph V → Prop) (R : Type) [LinearOrder R] :=
  ∀ (G : Graph V), High G → ∀ (s : Bool) (c : V → R) (n : Nat),
    ∃ H : Graph V, High H ∧ H ≤ G ∧ ∃ g : V → R,
      (∀ x y, Step H s x y → g y ≤ c x) ∧
      (∀ y (L : List V), L.length ≤ n → Starts H y →
        ∃ a, Step G s a y ∧ a ∉ L ∧ c a ≤ g y)

variable {High : Graph V → Prop}
theorem transfer (rich : Rich High R) (hg : High G) (w : List Bool)
    (c d : V → R)
    (strict : ∀ x z L, Starts G x → Trace G true x w z L → d z < c x) :
    ∃ H : Graph V, High H ∧ H ≤ G ∧
      ∀ x z L, Starts H x → Trace H false x w z L → d z < c x := by
  induction w generalizing G c with
  | nil =>
    refine ⟨G,hg,le_rfl,?_⟩
    intro x z L st p
    cases p
    exact strict x x [x] st (.nil _)
  | cons s w ih =>
    obtain ⟨K,hk,kg,g,lower,fresh⟩ := rich G hg s c (w.length+1)
    have suffix : ∀ y z L, Starts K y → Trace K true y w z L → d z < g y := by
      intro y z L st p
      obtain ⟨a,e,free,bound⟩ := fresh y L (Nat.le_of_eq (size p)) st
      exact lt_of_lt_of_le (strict a z (a::L) (starts e).1
        (.cons e (mono p kg) (fun _ => free))) bound
    obtain ⟨H,hh,hk',walk⟩ := ih hk g suffix
    refine ⟨H,hh,le_trans hk' kg,?_⟩
    intro x z L _ p
    cases p with
    | @cons _ y _ _ _ l e tail _ =>
      have f : Step K s x y := by
        cases s
        · exact hk' y x e
        · exact hk' x y e
      exact lt_of_lt_of_le (walk y z l (starts e).2 tail) (lower x y f)

end Erdos62.RankTransfer
