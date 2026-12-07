# Disaster Tweet Detection for an Emergency Response Cell (Case Study 27)

Foundations of AI, ML & DS + ML Model Building · B.Tech CSE 2023-27, Semester VII

A **recall-first** classifier that flags social-media posts about real emergencies (floods, fires, building collapses) for human verification, plus a web UI for the disaster cell.

**Live demo:** _add your Vercel URL here_

## Result

| Model | AUC | Threshold | Recall | Precision |
|---|---|---|---|---|
| **Naive Bayes (deployed)** | 0.870 | **0.24** | **0.855** | **0.689** |
| Logistic Regression | 0.869 | 0.38 | 0.850 | 0.656 |

At the default threshold of 0.50, Naive Bayes catches only 66.7% of real disasters (precision 87.4%). Lowering it to 0.24 catches 85.5% of them. The cost is an 18.5-point drop in precision, which stays above the 60% floor.

## Repository layout

```
data/          Kaggle "NLP with Disaster Tweets" train.csv / test.csv
notebooks/     01 cleaning · 02 models (NB + LR, ROC, threshold table) · 03 error analysis
reports/       Error_Taxonomy.md · Usage_Policy.md · Presentation_Disaster_Cell.pptx
results/       ROC curve, threshold table, error taxonomy CSVs, Kaggle submission
model/         model.pkl (scikit-learn TF-IDF + NB + LR)
web/           static web app (index.html + model.json), deployed on Vercel
pipeline.py    runs everything end to end and regenerates results/ and the model
```

## Run locally

```bash
pip install -r requirements.txt
python pipeline.py data results      # retrain, regenerate results
cd web && python -m http.server 8000 # open http://localhost:8000
```

To refresh the web model after retraining: `cp results/model.json web/model.json`.

## How the web app works

No backend is needed. The trained model is exported to `web/model.json`, which holds the vocabulary, IDF weights, Naive Bayes log-probabilities and Logistic Regression coefficients. The page loads this file and repeats the Python steps in JavaScript: cleaning, TF-IDF with word pairs and sublinear TF and L2 normalisation, then the classifier. Its scores match scikit-learn exactly. Posts never leave the browser.

Tabs:
- **Classify**: score one post and see the words behind the score.
- **Batch triage**: paste posts or drop a CSV; results are ranked by risk and can be downloaded.
- **Threshold & capacity**: shows recall, precision and alerts per day for each threshold, and suggests the threshold the verification team can handle.
- **Model performance**: ROC curves, model comparison and error categories.
- **How it works**: the method and the usage policy.

## Deploy on Vercel

1. Go to vercel.com → **Add New → Project** → import this GitHub repo.
2. Set **Root Directory** to `web`. Framework preset: **Other**. Leave the build command empty.
3. Click **Deploy**.

## Usage policy (summary)
Emergency response only. Monitoring protests, profiling individuals and any automated action without a human are prohibited. Full policy: `reports/Usage_Policy.md`.
