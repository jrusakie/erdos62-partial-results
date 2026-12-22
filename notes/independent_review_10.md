# Independent review 10: the opening of Section 8 (why neither half of #62 is settled)

A fresh Claude Opus 5.5 instance reviewed one new passage of `proof.md`: the paragraph "#62 itself is open
here, in both versions" at the start of Section 8, with its two bullets on the negative and the positive
answer. It worked read-only on the uncommitted working tree on top of commit `f16a5d9`. It received the
document, the local copies of the sources the passage cites (Erdős 1987, p. 224; Lambie-Hanson,
arXiv:1902.08177; the Formal Conjectures file) and the paragraph of `RESEARCH.md` on the third-party Lean
disproof, but not our conclusions. It was asked whether each sentence is accurate and not overstated, whether
the cross-references are right, and whether the logic of each "would give" sentence holds. Its report was in
Spanish and follows after the table below, unchanged except that a local file path is shortened to
`proof.md`.

## Verdict

**Minor changes needed; nothing essential wrong.** Nothing in `proof.md` proves either answer, or shows
either consistent, in either version, and every cross-reference is correct. The points concern one
overstatement (which conditions Proposition 4A.15 covers), the weight of the heuristic, and precision.

## What was done

| Point of the report | Action |
|---|---|
| 1. "The local conditions behind it cannot do the same for every $`\mathrm{Sh}_2(N)`$" overstates Proposition 4A.15, which covers the conditions on at most 4 vertices and Rules R, S and T, not the 5-vertex conditions from $`C_5`$. The same in the Section 8 bullet on $`Q^*_{4,\mathrm{Sh}}(2,0110)`$. | Both fixed. The passage now says that for the 5-vertex conditions only random tests suggest this (Remark 4A.16) [heuristic]; the later bullet now says "the hand-proved local conditions". |
| 2. The heuristic "we expect the route through $`n=2`$ to fail" has weak support: every line digraph checked is 3-colourable, and the digraph form is untested; the link to the pair through Theorem B is missing. | Rewritten: Conjecture L would give, by Theorem B, a common 4-chromatic member of $`\mathcal G^{2,0101}`$ and $`\mathcal G^{2,0110}`$; its graph form holds up to level 6 but every line digraph checked is 3-colourable; the digraph form is not tested; "on weak evidence ... [heuristic]". |
| 3. "For $`n\le2`$" should be "$`n,n'\le2`$", and excluding $`\mathcal G^{2,0101}`$ for $`r\ge3`$ also needs $`\mathrm{Age}(\mathrm{Sh}_r(\omega))\subseteq\mathrm{Age}(\mathrm{Sh}_2(\omega))`$. | Now "$`n,n'\le2`$ ... (Section 6; for $`r\ge3`$ also Theorem A′(1))". |
| 4. "Theorem G (which uses Theorem F)": only the part for $`\mathrm{Sh}_2(9)`$ uses Theorem F. | Now "Theorem G (computer-assisted; its part for $`\mathrm{Sh}_2(9)`$ uses Theorem F)". |
| 5. "None of these statements" is far from its antecedent; the trivial pairs are also decided. | Now names the statements $`Q^*_{4,\mathrm{Sh}_r}(n,e)`$ and $`Q^*_4(n,e;n',e')`$ and excepts those that involve a sequential class and those that pair a class with itself. |
| 6. Large girth: "would have given" presumes the unchecked disproof; what is reported disproved is the Formal Conjectures form, which the prediction implies; `RESEARCH.md` is not a citable reference. | Now: the prediction "would give it for the 4-chromatic version, since there are finite 4-chromatic graphs of arbitrarily large girth"; "Others report a Lean disproof of its Formal Conjectures form (`erdos_62.variants.large_girth`, which the prediction implies); we did not check it", with the links added to `sources/README.md`. |
| 7. Lambie-Hanson: "cannot rest on a bound" is vague. | Now: "no bound on the number of vertices of a common 4-chromatic subgraph can be independent of the two graphs, or depend on only one of them". |
| Optional: Theorem C in the positive bullet; for the $`\aleph_0`$ version it is enough that the statement fails for some $`k`$. | Both added. The Theorem C sentence is about proofs of $`Q^*`$, which is what Theorem C says. |

## The report

> **Pasaje revisado:** `proof.md`, líneas 1589–1612.
>
> **Veredicto: necesita cambios menores.** Lo esencial es correcto. Nada en proof.md prueba ninguna de las dos
> respuestas, ni muestra que sea consistente, en ninguna de las dos versiones: A(1), A(2) y A′(2) son
> condicionales, A(3) es solo un análogo en λ⁺ ≥ ℵ₂ y D cubre pares concretos. Todas las referencias cruzadas
> son correctas.
>
> 1. **Afirmación exagerada (lo más serio).** "But the local conditions behind it cannot do the same for every
>    Sh_2(N) (Proposition 4A.15)".
>    - 4A.15 solo cubre las condiciones sobre ≤4 vértices y (I0), (I2), R, S, T.
>    - Dos de las tres búsquedas de G(3), y la primera prueba de F, usan la 5-admisibilidad (C_5), que 4A.15 no
>      toca.
>    - Que esas condiciones también fallen es solo heurístico (Remark 4A.16, con muestras ≤3-cromáticas), y
>      N=11 sigue abierto.
>    - La §0 (líneas 112–115) lo dice bien. La línea 1637 tiene el mismo problema.
>    - Propuesta: "But the hand-proved conditions behind it (those on at most 4 vertices, and Rules R, S and T)
>      cannot do the same for every Sh_2(N) (Proposition 4A.15); for the 5-vertex conditions from C_5 this is
>      only suggested by random tests (Remark 4A.16) [heuristic]."
>
> 2. **Heurística con poco apoyo.** "Conjecture L, whose graph form holds … (Computation L.4) … So we expect
>    the route through n=2 to fail [heuristic]."
>    - Todos los L(D_H) comprobados son 3-coloreables (L.4, líneas 737–742), y no se conoce ningún miembro
>      4-cromático explícito de la clase.
>    - Para r ≥ 3, la expectativa descansa en la forma dirigida, que nada comprueba.
>    - Falta decir que el par se cierra vía el Teorema B.
>    - Propuesta: "Conjecture L (checked by computer up to level 6, Computation L.4, but only on 3-colourable
>      line digraphs) would put 4-chromatic subgraphs of Sh_2(ω) into G^{2,0110}, hence, by Theorem B, give a
>      common 4-chromatic member of G^{2,0101} and G^{2,0110}; its untested digraph form would do the same for
>      every Sh_r (Proposition A.2). So, on weak evidence, we expect the route through n=2 to fail
>      [heuristic]."
>
> 3. "For n≤2 the only candidates … (Proposition E, Theorem B)." Es correcto, pero debe decir n, n′ ≤ 2.
>    Además, descartar G^{2,0101} con r ≥ 3 requiere Age(Sh_r(ω)) ⊆ Age(Sh_2(ω)).
>    - Propuesta: "For n, n′ ≤ 2 … (Proposition E; Theorem B with Theorem A′(1); Section 6)."
>
> 4. "Theorem G (which uses Theorem F) shows…" Solo G(1) usa F. G(3) descansa en búsquedas SAT sin certificado
>    DRAT.
>    - Propuesta: "Theorem G (computer-assisted; its part for Sh_2(9) uses Theorem F) shows…"
>
> 5. "For n≥3 none of these statements is decided here, except for the sequential classes (Proposition E)."
>    «These statements» queda lejos de su antecedente, y los pares triviales también están decididos.
>    - Propuesta: "For n ≥ 3, none of the statements Q*_{4,Sh_r}(n,e), Q*_4(n,e;n′,e′) is decided here, except
>      those involving a sequential class (Proposition E) and the trivial pairs of a class with itself."
>
> 6. **Gran cintura.** La lógica es correcta. En Er87 el umbral n_G depende de G: se toma el mayor de los dos
>    umbrales y un grafo finito 4-cromático de cintura mayor. La predicción no dice nada de k > 4, así que no da
>    nada obvio para ℵ₀. Hay tres pegas:
>    - «would have given» da por buena una refutación que nadie ha comprobado.
>    - Lo refutado es la forma de Formal Conjectures (H finito, g dependiente de G; 62.lean, líneas 88–103), que
>      se sigue de la predicción.
>    - RESEARCH.md es un registro interno, no una referencia citable.
>    - Propuesta: "…would give it for the 4-chromatic version, since finite 4-chromatic graphs of arbitrarily
>      large girth exist. Others report a Lean disproof of its Formal Conjectures form
>      (`erdos_62.variants.large_girth`), which the prediction implies; we did not check it [ref.]."
>
> 7. **LH20.** La cita es exacta (resumen y Teorema A, p. 2: f_G(k) ≥ f(k) para k ≥ 3, en ZFC, con
>    |G| = 2^ℵ₁). Descarta una cota uniforme, e incluso una que dependa de un solo grafo: el grafo de LH20 no
>    tiene subgrafos 4-cromáticos con menos de f(4) vértices. Pero «rest on a bound» es vago.
>    - Propuesta: "…so no bound on the number of vertices of a common 4-chromatic subgraph can be independent of
>      the two graphs, or depend on only one of them."
>
> **Correcto, sin cambios:**
> - el primer párrafo;
> - la descripción de A y A′;
> - la cita de A(4)/A′(3) (para ℵ₀ dan incluso más: Q*_ω y todo k);
> - L ⇒ Q*_{4,Sh}(2,0110);
> - A.2 con la forma dirigida;
> - la Proposición D.
>
> Omisiones opcionales: el Teorema C(2) en la viñeta positiva, y que para la versión ℵ₀ basta con que falle el
> enunciado para algún k.
