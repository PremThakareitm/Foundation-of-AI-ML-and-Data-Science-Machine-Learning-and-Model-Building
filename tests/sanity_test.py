"""Sanity test: hand-written sentences the model should get right. Run: python tests/sanity_test.py"""
import os, pickle, sys
sys.argv = ["x"]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from suite import SUITE
src = open(os.path.join(HERE, "..", "pipeline.py")).read()
exec(src.split("# ---------------- 1. CLEANING ----------------")[1].split("def signals")[0].join(["import re, html\n", ""]) if False else
     "import re, html\n" + src.split("import re, json, sys, os, html")[0] + src.split("# ---------------- 1. CLEANING ----------------")[1].split("def signals")[0])
m = pickle.load(open(os.path.join(HERE, "..", "model", "model.pkl"), "rb"))
X = m["vec"].transform([clean(t) for t, _ in SUITE])
p = (m["nb"].predict_proba(X)[:, 1] + m["lr"].predict_proba(X)[:, 1]) / 2
lo, hi = m["threshold"], m["high"]
ok = 0
import numpy as np
df = np.round((7613 + 1) / np.exp(m["vec"].idf_ - 1) - 1); coef = m["lr"].coef_[0]
strong = [any(df[j] >= m["min_df"] and coef[j] > 0 for j in X[i].indices) for i in range(X.shape[0])]
for (t, e), s, st in zip(SUITE, p, strong):
    tier = "ALERT" if s >= hi and st else "REVIEW" if s >= lo else "none"
    good = (e == 1 and s >= lo) or (e == 0 and tier != "ALERT")   # disasters must reach the queue; non-disasters must not be top-priority
    ok += good; print(f"{'ok ' if good else 'BAD'} {s:.2f} {tier:6} {t}")
print(f"\n{ok}/{len(SUITE)} passed"); sys.exit(0 if ok >= len(SUITE) - 3 else 1)
