import Erdos62.Amalgam

/-!
A finite layout is indexed from 0. Positions are either name markers or
vertices. For each earlier ancestor we keep track of the initial segment
of its path that has already been traversed.
-/
namespace Erdos62

structure Layout where
  size : ℕ
  node : ℕ → Prop
  own : ℕ → ℕ
  anc : ℕ → ℕ → Prop
  past : ℕ → ℕ → ℕ → Prop
  out : ℕ → ℕ → Prop
  before : ∀ {a x}, anc a x → a < x
  earlier : ∀ {a x z}, anc a x → past a x z → z < x

namespace Layout
open Host

variable (T : Layout)

/-- A request for a vertex at marker a. In the nonempty case the last
target witnesses that all other targets belong to the earlier history. -/
def Request (n a : ℕ) (D : ℕ → Prop) : Prop :=
  T.node a ∧ a < n ∧ (∀ z, D z → z < n) ∧
  ((∀ z, ¬ D z) ∨ ∃ y, y < n ∧ ¬ T.node y ∧ T.anc a (T.own y) ∧
    ∀ z, D z → z = y ∨ T.past a (T.own y) z)

structure Legal : Prop where
  root : T.node 0
  next : ∀ {x}, 0 < x → x < T.size → T.node x →
    ∃ b, T.Request x b (T.past b x) ∧
      ∀ a, T.anc a x → a = b ∨ (T.anc a b ∧ ∀ z, T.past a x z → T.past a b z)
  vertex : ∀ {x}, x < T.size → ¬ T.node x → T.Request x (T.own x) (T.out x)

variable {H K : Host}

/-- Arcs point towards the smaller endpoint in the host order. -/
def Hits (H : Host) (u v : H.P) : Prop := H.arc u v ∧ v < u

def Covers (H : Host) (f : ℕ → H.P) (u : H.P) (D : ℕ → Prop) : Prop :=
  ∀ z, D z → Hits H u (f z)

def Full (H : Host) (f : ℕ → H.P) (x : ℕ) (v : H.P) : Prop :=
  H.ptr v (f x) ∧ f x < v ∧
    ∀ (a : ℕ) (_h : T.anc a x), ∃ u,
      Full H f a u ∧ Hits H u v ∧ Covers H f u (T.past a x)
termination_by x
decreasing_by exact T.before _h

/-- Only indices at most x matter to fullness at x. This is the
simultaneous transport and restriction lemma used at both cuts. -/
theorem transport (e : Map H K) {f : ℕ → H.P} {g : ℕ → K.P} {x : ℕ} {v : H.P}
    (h : T.Full H f x v) (eq : ∀ i, i ≤ x → e.f (f i) = g i) :
    T.Full K g x (e.f v) := by
  induction x using Nat.strong_induction_on generalizing v with
  | h x ih =>
    rw [Full] at h ⊢
    obtain ⟨hp, hl, hw⟩ := h
    refine ⟨eq x le_rfl ▸ e.ptr hp, eq x le_rfl ▸ e.mono hl, ?_⟩
    intro a ha
    obtain ⟨u, hu, ⟨huv, hvu⟩, hprev⟩ := hw a ha
    refine ⟨e.f u, ih a (T.before ha) hu (fun i hi => eq i (hi.trans (T.before ha).le)),
      ⟨e.arc huv, e.mono hvu⟩, ?_⟩
    intro z hz
    obtain ⟨he, he'⟩ := hprev z hz
    rw [← eq z (T.earlier ha hz).le]
    exact ⟨e.arc he, e.mono he'⟩

structure Good (H : Host) (f : ℕ → H.P) (n : ℕ) : Prop where
  inc : ∀ {i j}, i < j → j < n → f i < f j
  nonempty : ∀ {x}, x < n → T.node x → ∃ v, T.Full H f x v
  placed : ∀ {y}, y < n → ¬ T.node y →
    T.Full H f (T.own y) (f y) ∧ Covers H f (f y) (T.out y)

variable {T} {n a : ℕ} {D : ℕ → Prop} {f : ℕ → H.P} {g : ℕ → K.P}

theorem Good.lift (ok : T.Legal) (h : T.Good H f n) (hn : n ≤ T.size)
    (e : Map H K) (eq : ∀ i, i < n → e.f (f i) = g i) : T.Good K g n := by
  constructor
  · intro i j ij jn
    rw [← eq i (ij.trans jn), ← eq j jn]
    exact e.mono (h.inc ij jn)
  · intro x hx hx'
    obtain ⟨v, hv⟩ := h.nonempty hx hx'
    exact ⟨e.f v, T.transport e hv fun i hi => eq i (lt_of_le_of_lt hi hx)⟩
  · intro y hy hy'
    obtain ⟨hf, hp⟩ := h.placed hy hy'
    obtain ⟨_, ay, earlier, _⟩ := ok.vertex (lt_of_lt_of_le hy hn) hy'
    rw [← eq y hy]
    refine ⟨T.transport e hf (fun i hi => eq i (lt_of_le_of_lt hi (ay.trans hy))), ?_⟩
    intro z hz
    rw [← eq z ((earlier z hz).trans hy)]
    exact ⟨e.arc (hp z hz).1, e.mono (hp z hz).2⟩

theorem Good.witness (h : T.Good H f n) (r : T.Request n a D) :
    ∃ v, T.Full H f a v ∧ Covers H f v D := by
  obtain ⟨na, an, _, none | ⟨y, yn, ny, ay, prev⟩⟩ := r
  · obtain ⟨v, hv⟩ := h.nonempty an na
    exact ⟨v, hv, fun z hz => (none z hz).elim⟩
  · have full := (h.placed yn ny).1
    rw [Full] at full
    obtain ⟨u, hu, ha, hp⟩ := full.2.2 a ay
    refine ⟨u, hu, ?_⟩
    intro z hz
    rcases prev z hz with rfl | past
    · exact ha
    · exact hp z past

/-- Duplicating the suffix at the witness itself keeps its pointer and
all requested earlier neighbours in the shared initial segment. -/
theorem raise (ok : T.Legal) (hn : n ≤ T.size) (k : H.KS)
    (h : T.Good H f n) (r : T.Request n a D) :
    ∃ (K : Host) (g : ℕ → K.P) (w : K.P), K.KS ∧ T.Good K g n ∧
      (∀ i, i < n → g i < w) ∧ T.Full K g a w ∧ Covers K g w D := by
  obtain ⟨v, hv, cover⟩ := h.witness r
  let s : Cut H := ⟨v, none⟩
  let g := (s.map false).f ∘ f
  refine ⟨s.double, g, s.copy true v, k.plus v, h.lift ok hn (s.map false)
    (fun _ _ => rfl), fun i _ => plus_last v (f i), ?_, ?_⟩
  · apply T.transport (s.map true) hv
    intro i hi
    have low : f a < v := by rw [Full] at hv; exact hv.2.1
    apply s.agree
    rcases lt_or_eq_of_le hi with ha | rfl
    · exact lt_trans (h.inc ha r.2.1) low
    · exact low
  · intro z hz
    obtain ⟨ha, lt⟩ := cover z hz
    change Hits s.double (s.copy true v) (s.copy false (f z))
    rw [← s.agree lt]
    exact ⟨(s.map true).arc ha, s.mono true lt⟩

end Layout
end Erdos62
