#!/usr/bin/env bash
# The optional --fresh flag includes the imported Lean and Mathlib modules.
set -euo pipefail
export LEAN_NUM_THREADS="${LEAN_NUM_THREADS:-1}"
cd "$(dirname "$0")"
python3 -I supplements/check_J.py
cd lean
lean --version
lake build Erdos62
log=$(mktemp)
trap 'rm -f "$log"' EXIT
lake env lean -DautoImplicit=false Check.lean | tee "$log"
python3 - "$log" <<'PY'
import re
import sys

with open(sys.argv[1], encoding="utf-8") as source:
    report = source.read()
    got = re.findall(r"'(.*?)' depends on axioms: \[(.*?)\]", report)
    got.extend((name, "") for name in re.findall(r"'(.*?)' does not depend on any axioms", report))
expected = {
    "Erdos62.Linkage.scale",
    "Erdos62.Linkage.charge",
    "Erdos62.Linkage.path_loss",
    "Erdos62.Linkage.increase",
    "Erdos62.CrossLabels.bound",
    "Erdos62.CrossLabels.separate",
    "Erdos62.Defect.rigid",
    "Erdos62.Defect.alternate",
    "Erdos62.Defect.odd",
    "Erdos62.FiniteTests.representatives",
    "Erdos62.RankTransfer.transfer",
    "Erdos62.line_descent",
    "Erdos62.shift_bound",
    "Erdos62.shift_obstruction",
    "Erdos62.large_fibre",
    "Erdos62.side_le",
    "Erdos62.product_box",
    "Erdos62.Responses.maximal_path",
    "Erdos62.Responses.descent",
    "Erdos62.Responses.obstruction",
    "Erdos62.Host.Cut.mono",
    "Erdos62.Host.Cut.agree",
    "Erdos62.Host.plus_last",
    "Erdos62.Host.star_middle",
    "Erdos62.Host.star_edge",
    "Erdos62.Layout.transport",
    "Erdos62.Layout.Good.witness",
    "Erdos62.Layout.raise",
    "Erdos62.Layout.add_vertex",
    "Erdos62.Layout.add_marker",
    "Erdos62.Layout.build",
    "Erdos62.Layout.realization",
    "Erdos62.Layout.includes",
    "Erdos62.Tickets.includes",
    "Erdos62.routes_of_reserves",
    "Erdos62.joint",
    "Erdos62.Signed.rotation",
    "Erdos62.Signed.lift_eq",
    "Erdos62.CycleBoxes.avoid",
    "Erdos62.CycleBoxes.synchronize",
    "Erdos62.CycleBoxes.columns",
}
if {name for name, _ in got} != expected:
    raise SystemExit("Missing conclusion in the axiom report")
for name, axioms in got:
    if axioms and not set(axioms.split(", ")) <= {"propext", "Classical.choice", "Quot.sound"}:
        raise SystemExit("Unexpected axioms in " + name)
print("Axiom lists checked.")
PY
lake env leanchecker -v Erdos62
echo "Replay of all local modules passed."
if [[ "${1:-}" = --fresh ]]; then
  lake env leanchecker --fresh -v Erdos62
  echo "Transitive replay passed."
fi
