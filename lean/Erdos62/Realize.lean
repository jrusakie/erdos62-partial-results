import Erdos62.Layout

/-!
The realization theorem for 0110. The order and all requested incidences
are preserved. The host can have extra graph edges.
-/
namespace Erdos62.Layout
open Host

variable {T : Layout} {n a : ℕ} {H : Host} {f : ℕ → H.P}

def append (f : ℕ → H.P) (n : ℕ) (v : H.P) (i : ℕ) := if i < n then f i else v

theorem make_full {x : ℕ} {u : H.P} (hp : H.ptr u (f x)) (hl : f x < u)
    (w : ∀ a, T.anc a x → ∃ z, T.Full H f a z ∧ Hits H z u ∧ Covers H f z (T.past a x)) :
    T.Full H f x u := by
  rw [Full]
  exact ⟨hp, hl, w⟩

theorem Good.extend (h : T.Good H f n) (lt : ∀ i, i < n → f i < f n)
    (named : T.node n → ∃ v, T.Full H f n v)
    (real : ¬ T.node n → T.Full H f (T.own n) (f n) ∧ Covers H f (f n) (T.out n)) :
    T.Good H f (n+1) := by
  constructor
  · intro i j ij js
    rcases lt_or_eq_of_le (Nat.le_of_lt_succ js) with jn | rfl
    · exact h.inc ij jn
    · exact lt i ij
  · intro x hx xn
    rcases lt_or_eq_of_le (Nat.le_of_lt_succ hx) with xlt | rfl
    · exact h.nonempty xlt xn
    · exact named xn
  · intro y hy yn
    rcases lt_or_eq_of_le (Nat.le_of_lt_succ hy) with ylt | rfl
    · exact h.placed ylt yn
    · exact real yn

def identity (H : Host) : Map H H where
  f := id
  mono := strictMono_id
  ptr h := h
  arc h := h

theorem add_vertex (ok : T.Legal) (hn : n < T.size) (nv : ¬ T.node n)
    (k : H.KS) (h : T.Good H f n) :
    ∃ (K : Host) (g : ℕ → K.P), K.KS ∧ T.Good K g (n+1) := by
  have r := ok.vertex hn nv
  obtain ⟨K, g, w, hk, hg, last, full, cov⟩ := raise ok hn.le k h r
  let j := append (H := K) g n w
  have prev (i : ℕ) (hi : i < n) : j i = g i := by simp [j, append, hi]
  have top : j n = w := by simp [j, append]
  have old : T.Good K j n := hg.lift ok hn.le (identity K)
    (fun i hi => (prev i hi).symm)
  refine ⟨K, j, hk, old.extend ?_ (fun a => (nv a).elim) ?_⟩
  · intro i hi
    rw [prev i hi, top]
    exact last i hi
  · intro _
    rw [top]
    refine ⟨T.transport (identity K) full
      (fun i hi => (prev i (lt_of_le_of_lt hi r.2.1)).symm), ?_⟩
    intro z hz
    rw [prev z (r.2.2.1 z hz)]
    exact cov z hz

theorem add_marker (ok : T.Legal) (hn : n < T.size) (np : 0 < n) (mn : T.node n)
    (k : H.KS) (h : T.Good H f n) :
    ∃ (L : Host) (j : ℕ → L.P), L.KS ∧ T.Good L j (n+1) := by
  obtain ⟨b, r, trail⟩ := ok.next np hn mn
  obtain ⟨K, g, y, hk, hg, last, full, cov⟩ := raise ok hn.le k h r
  let s : Cut K := ⟨g b, some y⟩
  let j := append (H := s.double) ((s.map false).f ∘ g) n (s.copy true (g b))
  have prev (i : ℕ) (hi : i < n) : j i = s.copy false (g i) := by simp [j, append, hi]; rfl
  have top : j n = s.copy true (g b) := by simp [j, append]; rfl
  have bn := r.2.1
  have old : T.Good s.double j n := hg.lift ok hn.le (s.map false)
    (fun i hi => (prev i hi).symm)
  have parts := full
  rw [Full] at parts
  obtain ⟨py, low, witness⟩ := parts
  have shared (i : ℕ) (hi : i < b) : s.copy true (g i) = j i := by
    rw [prev i (hi.trans bn)]
    exact s.agree (hg.inc hi bn)
  refine ⟨s.double, j, hk.star py, old.extend ?_ ?_ (fun h' => (h' mn).elim)⟩
  · intro i hi
    rw [prev i hi, top]
    exact star_middle low (last i hi)
  · intro _
    refine ⟨s.copy true y, ?_⟩
    refine make_full (H := s.double) ?_ ?_ ?_
    · rw [top]; exact (s.map true).ptr py
    · rw [top]; exact s.mono true low
    intro a ha
    rcases trail a ha with rfl | ⟨ab, past⟩
    · refine ⟨s.copy false y, T.transport (s.map false) full
        (fun i hi => (prev i (lt_of_le_of_lt hi bn)).symm), star_edge low, ?_⟩
      intro z hz
      rw [prev z (r.2.2.1 z hz)]
      exact ⟨(s.map false).arc (cov z hz).1, s.mono false (cov z hz).2⟩
    · obtain ⟨u, fu, ⟨e, l⟩, cu⟩ := witness a ab
      refine ⟨s.copy true u, T.transport (s.map true) fu
        (fun i hi => shared i (lt_of_le_of_lt hi (T.before ab))),
        ⟨(s.map true).arc e, s.mono true l⟩, ?_⟩
      intro z hz
      have hz' := past z hz
      rw [← shared z (T.earlier ab hz')]
      exact ⟨(s.map true).arc (cu z hz').1, s.mono true (cu z hz').2⟩

theorem initial (ok : T.Legal) : T.Good base (fun _ => (0 : Fin 2)) 1 := by
  constructor
  · intro i j ij j1
    omega
  · intro x hx _
    have ex : x = 0 := by omega
    subst x
    refine ⟨(1 : Fin 2), ?_⟩
    refine make_full (H := base) ⟨rfl, rfl⟩ (show (0 : Fin 2) < 1 by decide) ?_
    intro a h
    exact (Nat.not_lt_zero _ (T.before h)).elim
  · intro y hy h
    have ey : y = 0 := by omega
    subst y
    exact (h ok.root).elim

theorem build (ok : T.Legal) (hn : n ≤ T.size) :
    ∃ (K : Host) (g : ℕ → K.P), K.KS ∧ T.Good K g n := by
  induction n with
  | zero =>
    exact ⟨base, fun _ => (0 : Fin 2), KS.start,
      ⟨fun _ h => (Nat.not_lt_zero _ h).elim, fun h => (Nat.not_lt_zero _ h).elim,
        fun h => (Nat.not_lt_zero _ h).elim⟩⟩
  | succ n ih =>
    by_cases np : 0 < n
    · obtain ⟨H, f, hk, good⟩ := ih (Nat.le_of_succ_le hn)
      by_cases nd : T.node n
      · exact add_marker ok hn np nd hk good
      · exact add_vertex ok hn nd hk good
    · have eq : n = 0 := by omega
      subst n
      exact ⟨base, _, KS.start, initial ok⟩

/-- A legal plan embeds into a genuine iterated amalgamation from the base. -/
theorem realization (ok : T.Legal) :
    ∃ (H : Host) (g : ℕ → H.P), H.KS ∧
      (∀ i j, i < j → j < T.size → g i < g j) ∧
      ∀ y, y < T.size → ¬ T.node y →
        H.ptr (g y) (g (T.own y)) ∧ ∀ z, T.out y z → H.arc (g y) (g z) := by
  obtain ⟨H, g, hk, good⟩ := build ok le_rfl
  refine ⟨H, g, hk, fun _ _ ij js => good.inc ij js, ?_⟩
  intro y hy ny
  obtain ⟨full, cov⟩ := good.placed hy ny
  rw [Full] at full
  exact ⟨full.1, fun z hz => (cov z hz).1⟩

end Erdos62.Layout
