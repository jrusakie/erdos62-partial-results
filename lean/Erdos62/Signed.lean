import Std

/-! Paths with a prescribed word of signs. The core is obtained by a
finite number of rounds of deleting vertices with finite in- or out-degree. -/
namespace Erdos62.Signed
variable {V K : Type} (E : V → V → Prop)

def Step (s : Bool) (x y : V) : Prop := if s then E x y else E y x

inductive Route (S : V → Prop) (simple : Bool) :
    V → List Bool → V → List V → Prop where
  | nil {x} : S x → Route S simple x [] x [x]
  | cons {x y z s w vs} : S x → Step E s x y → Route S simple y w z vs →
      (simple = true → x ∉ vs) → Route S simple x (s::w) z (x::vs)

def prune (S : V → Prop) (x : V) : Prop :=
  S x ∧ ∀ (s : Bool) (F : List V), ∃ y, S y ∧ Step E s x y ∧ y ∉ F

def core (S : V → Prop) : Nat → V → Prop
  | 0 => S
  | n+1 => prune E (core S n)

variable {E} {S : V → Prop}

theorem shift (E : V → V → Prop) (S : V → Prop) (n : Nat) :
    core E S (n+1) = core E (prune E S) n := by
  induction n with
  | zero => rfl
  | succ n ih => exact congrArg (prune E) ih

theorem down {n : Nat} {x : V} (hx : core E S n x) : S x := by
  induction n with
  | zero => exact hx
  | succ _ ih => exact ih hx.1

theorem fresh (w : List Bool) (x : V) (hx : core E S w.length x)
    (F : List V) (free : x ∉ F) :
    ∃ z vs, Route E S true x w z vs ∧ ∀ u ∈ vs, u ∉ F := by
  induction w generalizing x F with
  | nil =>
    refine ⟨x,[x],.nil hx,?_⟩
    simpa using free
  | cons s w ih =>
    obtain ⟨y,hy,st,good⟩ := hx.2 s (x::F)
    obtain ⟨z,vs,p,q⟩ := ih y hy (x::F) good
    refine ⟨z,x::vs,.cons (down hx) st p (fun _ h => q x h (by simp)),?_⟩
    intro u hu
    rcases List.mem_cons.mp hu with e|e
    · exact e.symm ▸ free
    · exact fun h => q u e (List.mem_cons_of_mem _ h)

theorem forget {x z : V} {w : List Bool} {vs : List V}
    (p : Route E (prune E S) true x w z vs) : Route E S true x w z vs := by
  induction p with
  | nil h => exact .nil h.1
  | cons h st _ a ih => exact .cons h.1 st ih a

theorem lift_eq (loop : ∀ v, ¬ E v v) (S : V → Prop) (w : List Bool) (c d : V → K)
    (eq : ∀ x z vs, Route E S true x w z vs → c x = d z)
    (x z : V) (vs : List V) (p : Route E (core E S w.length) false x w z vs) :
    c x = d z := by
  classical
  induction w generalizing S c x z vs with
  | nil =>
    cases p with
    | nil h => exact eq x x [x] (.nil h)
  | cons s w ih =>
    let T := prune E S
    have e (y : V) : ∃ k : K, ∀ b l, Route E T true y w b l → k = d b := by
      by_cases existsPath : ∃ a r, Route E T true y w a r
      · obtain ⟨a,r,pa⟩ := existsPath
        refine ⟨d a,?_⟩
        intro b l pb
        have hy : T y := by cases pa with
          | nil h => exact h
          | cons h _ _ _ => exact h
        obtain ⟨u,hu,back,avoid⟩ := hy.2 (!s) (r++l)
        have st : Step E s u y := by cases s <;> exact back
        have hr : u ∉ r := fun h => avoid (List.mem_append_left _ h)
        have hl : u ∉ l := fun h => avoid (List.mem_append_right _ h)
        exact (eq u a _ (.cons hu st (forget pa) (fun _ => hr))).symm.trans
          (eq u b _ (.cons hu st (forget pb) (fun _ => hl)))
      · exact ⟨c y,fun b l pb => False.elim (existsPath ⟨b,l,pb⟩)⟩
    let g (y : V) := Classical.choose (e y)
    have hg (y : V) := Classical.choose_spec (e y)
    simp only [List.length_cons,shift E S w.length] at p
    cases p with
    | @cons _ y _ _ _ r hx st tail _ =>
      have hy : core E T w.length y := by cases tail with
        | nil h => exact h
        | cons h _ _ _ => exact h
      have ne : x ≠ y := by
        intro same
        subst y
        apply loop x
        cases s <;> exact st
      obtain ⟨b,l,pb,free⟩ := fresh w y hy [x] (by simp [Ne.symm ne])
      have a : c x = d b := eq x b _ (.cons (down hx).1 st (forget pb)
        (fun _ h => free x h (by simp)))
      exact a.trans ((hg y b l pb).symm.trans (ih T g hg y z r tail))

/-- A periodic word and its one-step shift with the same comparison
bits agree at their first place. Only transitivity, totality and
antisymmetry of the comparison are used. -/
theorem rotation (le : K → K → Prop)
    (tr : ∀ a b c, le a b → le b c → le a c)
    (total : ∀ a b, le a b ∨ le b a)
    (anti : ∀ a b, le a b → le b a → a = b)
    (n : Nat) (pos : 0 < n) (x y : Nat → K)
    (period : x n = x 0)
    (shifted : ∀ i, i < n → x (i+1) = y i)
    (same : ∀ i, i < n → (le (x i) (x (i+1)) ↔ le (y i) (y (i+1)))) :
    x 0 = y 0 := by
  have eq (i : Nat) (h : i < n) : le (x i) (x (i+1)) ↔ le (x 0) (x 1) := by
    induction i with
    | zero => rfl
    | succ i ih =>
      rw [shifted i (by omega), shifted (i+1) h, ← same i (by omega)]
      exact ih (by omega)
  rw [← shifted 0 pos]
  have refl (a : K) : le a a := (total a a).elim id id
  by_cases first : le (x 0) (x 1)
  · have row (j : Nat) (hj : j ≤ n) : le (x 1) (x (j+1)) ∨ n ≤ j := by
      induction j with
      | zero => exact Or.inl (refl _)
      | succ j ih =>
        by_cases h : j+1 < n
        · exact Or.inl (tr _ _ _ ((ih (by omega)).resolve_right (by omega))
            ((eq (j+1) h).mpr first))
        · exact Or.inr (by omega)
    have last := (row (n-1) (by omega)).resolve_right (by omega)
    rw [Nat.sub_add_cancel pos,period] at last
    exact anti _ _ first last
  · have row (j : Nat) (hj : j ≤ n) : le (x (j+1)) (x 1) ∨ n ≤ j := by
      induction j with
      | zero => exact Or.inl (refl _)
      | succ j ih =>
        by_cases h : j+1 < n
        · have rev := (total (x (j+1)) (x (j+1+1))).resolve_left (fun f => first ((eq _ h).mp f))
          exact Or.inl (tr _ _ _ rev ((ih (by omega)).resolve_right (by omega)))
        · exact Or.inr (by omega)
    have last := (row (n-1) (by omega)).resolve_right (by omega)
    rw [Nat.sub_add_cancel pos,period] at last
    exact (first last).elim
end Erdos62.Signed
