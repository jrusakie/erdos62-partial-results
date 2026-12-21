"""Merge the classes found by the networkx pass (step5_crosscheck.py) and compare with the data files."""
import pickle, json
from ks import canonical_form
a = pickle.load(open('crosscheck_le5.pkl','rb')); p0 = pickle.load(open('crosscheck_part0.pkl','rb')); p1 = pickle.load(open('crosscheck_part1.pkl','rb'))
s5 = set(a['found']); s6 = set(p0['found']) | set(p1['found'])
import os
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'data', '')  # the repository's data/
def certs(fn):
    out=set()
    for e in json.load(open(D+fn)):
        es=[tuple(x) for x in e['edges']]; n=1+max(max(x) for x in es); out.add(canonical_form(n,es))
    return out
d5, d6 = certs('line_cores_L5.json'), certs('line_cores_L6.json')
print("networkx pass: classes at levels<=5:", len(s5), "| at level 6:", len(s6), "| new at level 6:", len(s6 - s5))
print("networkx pass vs data: levels<=5 == L5 file:", s5 == d5, "| new level-6 == L6 file:", (s6 - s5) == d6)
print("mismatches:", len(a['mism']) + len(p0['mism']) + len(p1['mism']), "| children checked:", p0['nstruct'] + p1['nstruct'])
