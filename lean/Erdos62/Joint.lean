import Erdos62.Realize
import Erdos62.Palette
import Erdos62.Box

/-!
Interface between the finite construction and its conclusions. All embedding
maps below are injective. Buffering and choosing labels in the response tree
are done on paper.
-/
namespace Erdos62
variable {G D : Digraph} {N : Type} {k d : ℕ}

def In0110 (G : Digraph) : Prop :=
  ∃ (H : Host) (f : G.V → H.P), H.KS ∧ Function.Injective f ∧
    (∀ v, ∃ p, H.ptr (f v) p) ∧ (∀ ⦃u v⦄, G.edge u v → H.arc (f u) (f v))

theorem Layout.includes {T : Layout} (ok : T.Legal) (atPos : G.V → ℕ)
    (inj : Function.Injective atPos) (pos : ∀ v, atPos v < T.size ∧ ¬ T.node (atPos v))
    (arcs : ∀ ⦃u v⦄, G.edge u v → T.out (atPos u) (atPos v)) : In0110 G := by
  obtain ⟨H, f, hk, inc, placed⟩ := Layout.realization ok
  have real (v : G.V) := placed _ (pos v).1 (pos v).2
  refine ⟨H, f ∘ atPos, hk, ?_, fun v => ⟨_, (real v).1⟩,
    fun u v h => (real u).2 _ (arcs h)⟩
  intro u v eq
  change f (atPos u) = f (atPos v) at eq
  rcases lt_trichotomy (atPos u) (atPos v) with h | h | h
  · exact ((inc _ _ h (pos v).1).ne eq).elim
  · exact inj h
  · exact ((inc _ _ h (pos u).1).ne eq.symm).elim

/-- Shift of order r + 1 on the natural numbers. -/
def InShift (G : Digraph) (r : ℕ) : Prop :=
  ∃ q : G.V → Fin (r + 1) → ℕ, Function.Injective q ∧ (∀ x, StrictMono (q x)) ∧
    ∀ ⦃x y⦄, G.edge x y → ∀ i : Fin r, q x i.succ = q y i.castSucc

/-- Labels for the names can repeat. The two outside tickets must separate
the selected graph vertices at a single time. -/
structure Tickets (G : Digraph) (N : Type) (d : ℕ) where
  src : G.V → N
  dst : G.V → N
  tag : N → Fin (d+1) → ℕ
  join : ∀ ⦃u v⦄, G.edge u v → dst u = src v
  word : G.V → Fin (d+2) → ℕ
  inc : ∀ v, StrictMono (word v)
  first : ∀ v i, word v (Fin.castSucc i) = tag (src v) i
  last : ∀ v i, word v (Fin.succ i) = tag (dst v) i
  fresh : ∀ ⦃u v⦄, tag (dst u) (Fin.last d) = tag (dst v) (Fin.last d) →
    tag (src u) 0 = tag (src v) 0 → u = v

theorem Tickets.includes (a : Tickets G N d) : InShift G (d+1) := by
  refine ⟨a.word, ?_, a.inc, ?_⟩
  · intro u v eq
    apply a.fresh
    · rw [← a.last, ← a.last, eq]
    · rw [← a.first, ← a.first, eq]
  · intro u v h i
    rw [a.last, a.first, a.join h]

/-- Every legal play yields nonempty pools homogeneous in the announced
palettes. An arrow on the template can use any surviving source of its type. -/
def Reserves (T : Responses G N k) (D : Digraph) : Prop :=
  ∀ (P : N → Finset G.V) (S : N → Finset (Fin k)), (∀ x, T.legal x (P x)) →
    ∃ B : D.V → N → Prop,
      (∀ i, ∃ x, B i x) ∧ (∀ i x y, B i x → B i y → S x = S y) ∧
      ∀ ⦃i j⦄, D.edge i j → ∀ y, B j y →
        ∃ (x : N) (w : G.V), B i x ∧ T.below x (P x) (S x) y ∧
          T.pair w x y ∧ ∀ z ∈ P y, G.edge w z

theorem routes_of_reserves {T : Responses G N k} (h : Reserves T D) : T.Routes D := by
  intro P S hp
  obtain ⟨B, nonempty, eq, lift⟩ := h P S hp
  choose r hr using nonempty
  refine ⟨r, ?_⟩
  intro i j e
  obtain ⟨x, w, hx, hw⟩ := lift e _ (hr j)
  exact ⟨x, w, eq i x _ hx (hr i), hw⟩

/-- Conditional certificate theorem. The response tree, its layout,
the tickets and the reserve property are the inputs proved in the paper. -/
theorem joint [Fintype G.V] {n : ℕ} (a : Tickets G N d)
    {T : Layout} (ok : T.Legal) (atPos : G.V → ℕ)
    (inj : Function.Injective atPos) (pos : ∀ v, atPos v < T.size ∧ ¬ T.node (atPos v))
    (arcs : ∀ ⦃u v⦄, G.edge u v → T.out (atPos u) (atPos v))
    (p : Responses G N k) (buf : Reserves p (shift n d))
    (hn : tower d (2 ^ k) < n) :
    In0110 G ∧ InShift G (d+1) ∧ ∀ f : G.V → Fin k, ¬ Proper G f := by
  exact ⟨Layout.includes ok atPos inj pos arcs, a.includes, p.obstruction (routes_of_reserves buf) hn⟩

end Erdos62
