"""Case Study 27 - Disaster Tweet Detection. Full pipeline: clean -> train NB & LR -> ROC -> threshold -> errors -> export."""
import re, json, sys, os, html
import numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_curve, roc_auc_score, precision_score, recall_score, f1_score, confusion_matrix

DATA = sys.argv[1] if len(sys.argv) > 1 else "data"
OUT = sys.argv[2] if len(sys.argv) > 2 else "results"
os.makedirs(OUT, exist_ok=True)

# ---------------- 1. CLEANING ----------------
URL = re.compile(r"https?://\S+|www\.\S+")
MENTION = re.compile(r"@\w+")
HASHTAG = re.compile(r"#(\w+)")
EMOJI = re.compile("[\U0001F300-\U0001FAFF\U00002600-\U000027BF\U0001F000-\U0001F2FF️]+")
NONALPHA = re.compile(r"[^a-z0-9\s]")
NEG = {"not", "no", "never", "nobody", "nothing", "none", "without", "cannot", "cant"}

def clean(t):
    t = html.unescape(str(t))            # &amp; -> &
    t = URL.sub(" ", t)                  # rule 1: drop URLs
    t = MENTION.sub(" ", t)              # rule 2: drop @mentions
    t = HASHTAG.sub(r" \1 ", t)          # rule 3: keep hashtag word, drop '#'
    t = EMOJI.sub(" ", t)                # rule 4: drop emojis
    t = t.encode("ascii", "ignore").decode()  # rule 5: drop mojibake / non-ascii
    t = t.lower().replace("n't", " not").replace("'", " ")  # rule 6a: expand "isn't" -> "is not"
    t = NONALPHA.sub(" ", t)             # rule 6: lowercase, strip punctuation
    t = re.sub(r"\s+", " ", t).strip()
    out, k = [], 0                       # rule 7: negation marking, "not danger" -> "not neg_danger"
    for w in t.split():
        if w in NEG: out.append(w); k = 2; continue
        out.append("neg_" + w if k > 0 else w); k -= 1
    return " ".join(out)

def signals(t):  # signal lost by cleaning (kept as a record for discussion)
    t = str(t)
    return dict(n_url=len(URL.findall(t)), n_mention=len(MENTION.findall(t)),
                n_hashtag=len(HASHTAG.findall(t)), n_emoji=len(EMOJI.findall(t)),
                n_excl=t.count("!"), caps_ratio=sum(c.isupper() for c in t) / max(len(t), 1))

train = pd.read_csv(f"{DATA}/train.csv"); test = pd.read_csv(f"{DATA}/test.csv")
train["clean"] = train.text.map(clean); test["clean"] = test.text.map(clean)
sig = pd.DataFrame([signals(t) for t in train.text]); sig["target"] = train.target
sig.groupby("target").mean().round(3).to_csv(f"{OUT}/lost_signal_by_class.csv")
mask = train.text.str.contains(r"http|@|#|&amp;", regex=True)
train[mask].sample(15, random_state=1)[["text", "clean", "target"]].to_csv(f"{OUT}/cleaning_before_after.csv", index=False)

# ---------------- 2. MODELS ----------------
Xtr, Xva, ytr, yva, ttr, tva = train_test_split(train.clean, train.target, train.text,
                                                test_size=0.2, stratify=train.target, random_state=42)
vec = TfidfVectorizer(ngram_range=(1, 2), min_df=2, max_features=6000, sublinear_tf=True)
A, B = vec.fit_transform(Xtr), vec.transform(Xva)
nb = MultinomialNB(alpha=0.5).fit(A, ytr)
lr = LogisticRegression(C=0.5, class_weight="balanced", max_iter=2000).fit(A, ytr)
probs = {"Naive Bayes": nb.predict_proba(B)[:, 1], "Logistic Regression": lr.predict_proba(B)[:, 1]}
probs["Ensemble (NB + LR)"] = (probs["Naive Bayes"] + probs["Logistic Regression"]) / 2  # averaging tempers NB over-confidence

plt.figure(figsize=(6, 5))
for name, p in probs.items():
    fpr, tpr, _ = roc_curve(yva, p); plt.plot(fpr, tpr, label=f"{name} (AUC={roc_auc_score(yva, p):.3f})")
plt.plot([0, 1], [0, 1], "k--", lw=0.8); plt.xlabel("False positive rate"); plt.ylabel("Recall (TPR)")
plt.title("ROC - disaster tweets (validation)"); plt.legend(); plt.tight_layout(); plt.savefig(f"{OUT}/roc_curves.png", dpi=150)

rows = []
for name, p in probs.items():
    for th in np.round(np.arange(0.10, 0.91, 0.05), 2):
        pr = (p >= th).astype(int); tn, fp, fn, tp = confusion_matrix(yva, pr).ravel()
        rows.append(dict(model=name, threshold=th, recall=round(recall_score(yva, pr), 3),
                         precision=round(precision_score(yva, pr, zero_division=0), 3),
                         f1=round(f1_score(yva, pr), 3), TP=tp, FN=fn, FP=fp, TN=tn,
                         alerts_per_1000=round(1000 * (tp + fp) / len(pr))))
tt = pd.DataFrame(rows); tt.to_csv(f"{OUT}/threshold_table.csv", index=False)

# Recommendation: highest threshold reaching recall >= 0.85 while precision >= 0.60 floor
RECALL_TARGET, PREC_FLOOR = 0.85, 0.60
best = {}
for name, p in probs.items():
    ths = np.arange(0.05, 0.95, 0.01); cand = []
    for th in ths:
        pr = (p >= th).astype(int); r, pc = recall_score(yva, pr), precision_score(yva, pr, zero_division=0)
        if r >= RECALL_TARGET and pc >= PREC_FLOOR: cand.append((th, r, pc))
    best[name] = max(cand, key=lambda x: x[0]) if cand else None
summary = {n: {"auc": round(roc_auc_score(yva, p), 4),
               "default_0.5": {"recall": round(recall_score(yva, p >= .5), 3), "precision": round(precision_score(yva, p >= .5), 3)},
               "recommended": None if best[n] is None else {"threshold": round(best[n][0], 2), "recall": round(best[n][1], 3), "precision": round(best[n][2], 3)}}
           for n, p in probs.items()}
json.dump(summary, open(f"{OUT}/model_summary.json", "w"), indent=2); print(json.dumps(summary, indent=2))

# ---------------- 3. ERROR TAXONOMY (deployed model @ recommended threshold) ----------------
DEPLOY = "Ensemble (NB + LR)"  # best AUC + fewest false alarms on hand-written sanity tests (tests/sanity_test.py)
# High-priority cut-off: lowest threshold where >= 90% of alerts are real. Between TH and HI = "review" queue.
HI = round(min(t for t in np.arange(0.30, 0.95, 0.01) if precision_score(yva, probs[DEPLOY] >= t) >= 0.90), 2); print("high-priority cut-off:", HI)
TH = summary[DEPLOY]["recommended"]["threshold"]; print("deployed:", DEPLOY, TH)
p = probs[DEPLOY]
err = pd.DataFrame({"text": tva.values, "clean": Xva.values, "true": yva.values, "prob": p})
err["pred"] = (err.prob >= TH).astype(int)
err = err[err.true != err.pred].copy(); err["type"] = np.where(err.true == 1, "FN", "FP")
FIG = r"\b(song|album|music|track|game|player|team|lit|dance|outfit|hair|mixtape|look|looks|love|my heart|crush|feels|bomb(?:ed)?\b.*(?:test|exam))"
SARC = r"(lol|lmao|haha|lmfao|smh|jk|omg|\bxd\b|😂|🤣|😭|/s\b)"
NEWS = r"(news|breaking|report|reports|says|police|officials|via|update|killed|dead|\bat least\b|http)"
FIRST = r"\b(i|we|my|our|me|us)\b.*\b(see|saw|hear|heard|smell|outside|here|near|house|street|stuck|trapped|evacuat)"
HIST = r"\b(19\d\d|20[01]\d|anniversary|years ago|hiroshima|remember)\b"
HYPE = r"\b(movie|film|book|novel|episode|trailer|zombie|apocalypse|video game|minecraft|fortnite|batman|marvel)\b"
def cat(r):
    t = r.text.lower()
    if r.type == "FP":
        if re.search(SARC, t, re.I): return "Sarcasm / joke"
        if re.search(HYPE, t): return "Fiction / entertainment"
        if re.search(FIG, t): return "Metaphor / figurative use"
        if re.search(HIST, t): return "Historical / anniversary mention"
        if re.search(NEWS, t): return "News about non-emergency / ambiguous headline"
        return "Disaster keyword out of context"
    else:
        if len(r.clean.split()) <= 6: return "Too short / little context"
        if re.search(FIRST, t): return "First-hand report, informal wording"
        if re.search(HIST, t): return "Historical disaster reference"
        if re.search(NEWS, t): return "News report with uncommon vocabulary"
        if re.search(SARC + "|" + FIG, t, re.I): return "Real event described casually/figuratively"
        return "Rare disaster vocabulary / possible label noise"
err["category"] = err.apply(cat, axis=1)
err.sort_values(["type", "category"]).to_csv(f"{OUT}/error_taxonomy_all.csv", index=False)
counts = err.groupby(["type", "category"]).size().rename("count").reset_index().sort_values(["type", "count"], ascending=[True, False])
counts.to_csv(f"{OUT}/error_taxonomy_counts.csv", index=False); print(counts.to_string(index=False))
sample = pd.concat([g.sample(min(len(g), 4), random_state=0) for _, g in err.groupby(["type", "category"])])
sample[["type", "category", "prob", "text"]].to_csv(f"{OUT}/error_taxonomy_sample40.csv", index=False)

# ---------------- 4. REFIT ON ALL + EXPORT ----------------
vec_f = TfidfVectorizer(ngram_range=(1, 2), min_df=2, max_features=6000, sublinear_tf=True)
Af = vec_f.fit_transform(train.clean)
nb_f = MultinomialNB(alpha=0.5).fit(Af, train.target)
lr_f = LogisticRegression(C=0.5, class_weight="balanced", max_iter=2000).fit(Af, train.target)
Tt = vec_f.transform(test.clean)
pd.DataFrame({"id": test.id, "target": ((nb_f.predict_proba(Tt)[:, 1] + lr_f.predict_proba(Tt)[:, 1]) / 2 >= TH).astype(int)}).to_csv(f"{OUT}/submission.csv", index=False)
vocab = vec_f.get_feature_names_out().tolist()
# Evidence rule: a high-priority alert needs >= 1 disaster-leaning term seen in >= MIN_DF training tweets
MIN_DF = 20
doc_freq = np.round((len(train) + 1) / np.exp(vec_f.idf_ - 1) - 1).astype(int)
model = {"vocab": vocab, "idf": np.round(vec_f.idf_, 5).tolist(), "df": doc_freq.tolist(), "min_df": MIN_DF,
         "lr": {"coef": np.round(lr_f.coef_[0], 5).tolist(), "intercept": float(lr_f.intercept_[0])},
         "nb": {"logp": np.round(nb_f.feature_log_prob_, 5).tolist(), "prior": nb_f.class_log_prior_.tolist()},
         "summary": summary, "review_band": [TH, HI], "high": HI, "errors": counts.to_dict("records"), "deployed": DEPLOY, "threshold": TH, "thresholds": tt.to_dict("records")}
json.dump(model, open(f"{OUT}/model.json", "w"), default=lambda o: o.item() if hasattr(o, "item") else str(o))
import pickle; pickle.dump({"vec": vec_f, "nb": nb_f, "lr": lr_f, "deployed": DEPLOY, "threshold": TH, "high": HI, "min_df": MIN_DF}, open(f"{OUT}/model.pkl", "wb"))
print("done; threshold", TH)
