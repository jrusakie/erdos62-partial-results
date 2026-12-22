import Mathlib.Data.Prod.Lex
import Mathlib.Order.Monotone.Basic
import Mathlib.Data.Fintype.Basic

/-!
Komjáth–Shelah amalgamation for 0110. The ordered points are distinct
from the subset serving as graph vertices. A vertex is represented by
a pointer pair. The two relations below are defined by direct image,
so there is no assumption of closure under arbitrary extensions.
-/
namespace Erdos62

structure Host where
  P : Type
  order : LinearOrder P
  ptr : P → P → Prop
  arc : P → P → Prop

attribute [instance] Host.order

namespace Host

def base : Host where
  P := Fin 2
  order := inferInstance
  ptr x p := x = 1 ∧ p = 0
  arc _ _ := False

variable {H : Host}

structure Cut (H : Host) where
  start : H.P
  pivot : Option H.P

namespace Cut

variable (s : Cut H)

/-- The shared block is zero. For a star the remaining blocks are
A₀, A₁, T₁, T₀ in that order. For a sum only A₀ and A₁ occur. -/
def rank (b : Bool) (x : H.P) : ℕ :=
  if x < s.start then 0 else
    match s.pivot with
    | none => if b then 2 else 1
    | some y => if x < y then (if b then 2 else 1) else (if b then 3 else 4)

abbrev Q := {p : ℕ ×ₗ H.P // ∃ b, (ofLex p).1 = s.rank b (ofLex p).2}

def copy (b : Bool) (x : H.P) : s.Q :=
  ⟨toLex (s.rank b x, x), b, rfl⟩

theorem mono (b : Bool) : StrictMono (s.copy b) := by
  intro x y h
  apply Subtype.mk_lt_mk.mpr
  apply Prod.Lex.lt_iff'.mpr
  refine ⟨?_, fun _ => h⟩
  change s.rank b x ≤ s.rank b y
  cases b <;> unfold rank <;> cases s.pivot <;> simp only <;>
    split_ifs <;> first | decide | exact (by have := lt_trans h ‹_›; contradiction)

theorem agree {x : H.P} (hx : x < s.start) : s.copy true x = s.copy false x := by
  apply Subtype.ext
  change toLex (s.rank true x, x) = toLex (s.rank false x, x)
  simp [rank, hx]

def liftRel (r : H.P → H.P → Prop) (x y : s.Q) : Prop :=
  ∃ (b : Bool) (u v : H.P), r u v ∧ x = s.copy b u ∧ y = s.copy b v

def double : Host where
  P := s.Q
  order := inferInstance
  ptr := s.liftRel H.ptr
  arc x y := s.liftRel H.arc x y ∨
    ∃ z, s.pivot = some z ∧ x = s.copy false z ∧ y = s.copy true z

end Cut

inductive KS : Host → Prop
  | start : KS base
  | plus {H : Host} (h : KS H) (q : H.P) : KS (Cut.mk q none).double
  | star {H : Host} (h : KS H) {y p : H.P} (v : H.ptr y p) :
    KS (Cut.mk p (some y)).double

structure Map (H K : Host) where
  f : H.P → K.P
  mono : StrictMono f
  ptr : ∀ {x y}, H.ptr x y → K.ptr (f x) (f y)
  arc : ∀ {x y}, H.arc x y → K.arc (f x) (f y)

def Cut.map (s : Cut H) (b : Bool) : Map H s.double where
  f := s.copy b
  mono := s.mono b
  ptr := fun h => ⟨b, _, _, h, rfl, rfl⟩
  arc := fun h => Or.inl ⟨b, _, _, h, rfl, rfl⟩

theorem plus_last (q x : H.P) :
    (Cut.mk q none).copy false x < (Cut.mk q none).copy true q := by
  apply Subtype.mk_lt_mk.mpr
  apply Prod.Lex.lt_iff.mpr
  left
  change (Cut.mk q none).rank false x < (Cut.mk q none).rank true q
  simp [Cut.rank]
  split <;> decide

theorem star_middle {p y x : H.P} (hp : p < y) (hx : x < y) :
    (Cut.mk p (some y)).copy false x < (Cut.mk p (some y)).copy true p := by
  apply Subtype.mk_lt_mk.mpr
  apply Prod.Lex.lt_iff.mpr
  left
  change (Cut.mk p (some y)).rank false x < (Cut.mk p (some y)).rank true p
  simp [Cut.rank, hp, hx]
  split <;> decide

theorem star_edge {p y : H.P} (hp : p < y) :
    let s : Cut H := ⟨p, some y⟩
    s.double.arc (s.copy false y) (s.copy true y) ∧ s.copy true y < s.copy false y := by
  refine ⟨Or.inr ⟨y, rfl, rfl, rfl⟩, ?_⟩
  apply Subtype.mk_lt_mk.mpr
  apply Prod.Lex.lt_iff.mpr
  left
  change (Cut.mk p (some y)).rank true y < (Cut.mk p (some y)).rank false y
  simp [Cut.rank, not_lt.mpr hp.le]

end Host
end Erdos62
