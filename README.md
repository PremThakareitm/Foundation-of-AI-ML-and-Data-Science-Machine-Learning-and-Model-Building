# Disaster Tweet Detection for an Emergency Response Cell (Case Study 27)

Foundations of AI, ML & DS + ML Model Building · B.Tech CSE 2023-27, Semester VII

A **recall-first** classifier that flags social-media posts about real emergencies (floods, fires, building collapses) for human verification, plus a web UI for the disaster cell.

**Live demo:** _add your Vercel URL here_

## Result

| Model | AUC | Threshold | Recall | Precision |
|---|---|---|---|---|
| Naive Bayes | 0.870 | 0.25 | 0.853 | 0.698 |
| Logistic Regression | 0.865 | 0.43 | 0.853 | 0.664 |
| **Ensemble NB + LR (deployed)** | **0.872** | **0.33** | **0.859** | **0.675** |

At the default threshold of 0.50 the ensemble catches 69.4% of real disasters. At 0.33 it catches 85.9%, and precision falls from 83.6% to 67.5%, staying above the 60% floor.

### Three decision levels
| Level | Rule | Meaning |
|---|---|---|
| 🔴 High-priority alert | score ≥ 0.60 **and** ≥ 1 disaster-leaning word seen in ≥ 20 training tweets | ≥ 90% of these were real on validation |
| 🟠 Low-priority review | score ≥ 0.33 | still checked, so recall is unchanged |
| ⚪ No alert | score < 0.33, or no known words | |

### v2 fixes (after testing)
- **Negation:** `not danger` → `not neg_danger`, and `isn't` → `is not`. Negated words no longer count as disaster evidence.
- **Ensemble:** averaging NB and LR tempers Naive Bayes' over-confidence on short posts.
- **Evidence rule:** rare words cannot raise a top alert on their own. "ocean" appears in only 11 training tweets and "safe" in 7, so "ocean safe not danger" now goes to low-priority review instead of a full alert.
- **Exact browser match:** the JS cleaning now matches Python on all 10,908 train + test tweets, including emoji and garbled characters.
- `tests/sanity_test.py`: 32 hand-written sentences, all passing.

## Deliverables (from the problem statement)

| Required | Where |
|---|---|
| Cleaning Notebook: rules and before/after samples | `notebooks/01_cleaning_notebook.ipynb` |
| Model Notebook: two classifiers, ROC curves, threshold table | `notebooks/02_model_notebook.ipynb` |
| Error Taxonomy: at least 30 errors grouped by cause | `reports/Error_Taxonomy.md`, `notebooks/03_error_analysis.ipynb` |
| Usage Policy: permitted and prohibited uses | `reports/Usage_Policy.md` |
| Presentation: five slides for the disaster cell | `reports/Presentation_Disaster_Cell.pptx` |

## Repository layout

```
data/          Kaggle "NLP with Disaster Tweets" train.csv / test.csv
notebooks/     01 cleaning · 02 models (NB + LR, ROC, threshold table) · 03 error analysis
reports/       Error_Taxonomy.md · Usage_Policy.md · Presentation_Disaster_Cell.pptx
results/       ROC curves, threshold table, cleaning samples, error taxonomy CSVs
model/         model.pkl (scikit-learn TF-IDF + NB + LR)
web/           static web app (index.html + model.json), deployed on Vercel
tests/         sanity_test.py: 32 hand-written sentences the model must handle
pipeline.py    runs everything end to end and regenerates results/ and the model
```

## Run locally

```bash
pip install -r requirements.txt
python pipeline.py data results      # retrain; also writes model/model.pkl and web/model.json
python tests/sanity_test.py          # 32 sanity sentences
cd web && python -m http.server 8000 # open http://localhost:8000
```


## How the web app works

No backend is needed. The trained model is exported to `web/model.json`, which holds the vocabulary, IDF weights, document frequencies, Naive Bayes log-probabilities and Logistic Regression coefficients. The page loads this file and repeats the Python steps in JavaScript: cleaning with negation marking, TF-IDF with word pairs and sublinear TF and L2 normalisation, then the ensemble average and the decision level. Its scores match scikit-learn to within 0.00001 on all 10,908 tweets. Posts never leave the browser.

Tabs:
- **Classify**: score one post and see the words behind the score.
- **Batch triage**: paste posts or drop a CSV; results are ranked by risk and can be downloaded.
- **Threshold & capacity**: shows recall, precision and alerts per day for each threshold, and suggests the threshold the verification team can handle.
- **Model performance**: ROC curves, model comparison and error categories.
- **How it works**: the method and the usage policy.


## Usage policy (summary)
Emergency response only. Monitoring protests, profiling individuals and any automated action without a human are prohibited. Full policy: `reports/Usage_Policy.md`.
