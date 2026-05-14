# E-commerce Review Intelligence System

Analyze Amazon product reviews to detect **sentiment**, **fake reviews**, and classify **issue types** (delivery, quality, customer service).

---

## Project Structure

```
review_intelligence/
│
├── README.md               ← You are here
├── requirements.txt        ← Python dependencies
├── setup.py                ← One-time setup (run this first)
├── main.py                 ← Main pipeline entry point
│
├── data_loader.py          ← Load CSV or generate synthetic data
├── preprocessor.py         ← Text cleaning (NLTK + SpaCy)
├── sentiment_analyzer.py   ← VADER + Logistic Regression sentiment
├── fake_review_detector.py ← Random Forest fake review detection
├── issue_classifier.py     ← Naive Bayes issue categorization
├── evaluator.py            ← Metrics + evaluation report
├── visualizer.py           ← All charts and dashboards
│
├── data/
│   └── amazon_reviews.csv  ← Place your dataset here
│
├── models/                 ← Auto-created: saved ML models (.pkl)
│
└── outputs/                ← Auto-created: charts + CSV reports
```

---

## Quick Start

### Step 1 — Install dependencies

```bash
cd review_intelligence
python setup.py
```

This installs all packages, downloads NLTK data, and downloads the SpaCy model.

### Step 2 — Add your dataset (optional)

Download the Amazon Reviews dataset from Kaggle:
https://www.kaggle.com/datasets/snap/amazon-fine-food-reviews

Place the CSV file at:
```
data/amazon_reviews.csv
```

If no CSV is found, the system automatically generates 500 synthetic reviews for testing.

### Step 3 — Run the pipeline

```bash
# Use synthetic data (no CSV needed)
python main.py

# Use your own CSV
python main.py --csv data/amazon_reviews.csv

# Limit rows (faster testing)
python main.py --csv data/amazon_reviews.csv --rows 1000

# Skip chart generation
python main.py --skip-charts
```

---

## Expected CSV Columns

| Column | Description |
|---|---|
| `reviewText` | Full review text |
| `summary` | Review headline/title |
| `overall` | Star rating (1.0 – 5.0) |
| `verified` | True/False — verified purchase |
| `reviewerID` | Reviewer identifier |
| `asin` | Product identifier |

Common Kaggle column names are automatically renamed.

---

## Output Files

All outputs are saved to the `outputs/` directory:

| File | Description |
|---|---|
| `analyzed_reviews.csv` | Full dataset with all predicted columns |
| `evaluation_report.csv` | Accuracy and F1 for each module |
| `1_sentiment_distribution.png` | Positive / Neutral / Negative breakdown |
| `2_rating_distribution.png` | Star rating histogram |
| `3_fake_review_detection.png` | Genuine vs Fake pie + confidence distribution |
| `4_issue_categories.png` | Delivery / Quality / Service breakdown |
| `5_sentiment_rating_heatmap.png` | Sentiment vs star rating crosstab |
| `6_review_length.png` | Review length distribution by sentiment |
| `7_wordcloud.png` | Word cloud from genuine reviews |
| `8_health_scorecard.png` | Product health dashboard with recommendations |

---

## How Each Module Works

### Sentiment Analysis (`sentiment_analyzer.py`)
- **VADER** (Valence Aware Dictionary and sEntiment Reasoner): rule-based scorer using a pre-built sentiment lexicon tuned for social text.
- **Logistic Regression + TF-IDF**: trained on star ratings as proxy labels. Reviews with ≥4 stars → positive; ≤2 stars → negative; 3 stars → neutral.
- **Ensemble**: when both models agree, that label is used. When they disagree, VADER wins (more reliable on short text).

### Fake Review Detection (`fake_review_detector.py`)
Engineered features:
- Review length, exclamation density, ALL CAPS word density
- Unique word ratio (repetitive language = suspicious)
- Unverified purchase + extreme rating combo
- Rating deviation from product average

A **Random Forest** classifier is trained on these features. Falls back to rule-based scoring if insufficient training data.

### Issue Classification (`issue_classifier.py`)
Categories: `delivery`, `quality`, `service`, `positive`, `other`

- **Keyword lexicon**: instant classification using domain keywords
- **Naive Bayes + TF-IDF**: trained classifier for better accuracy
- Falls back to keyword matching if training data is insufficient

---

## Tools Used

| Tool | Purpose |
|---|---|
| `pandas` / `numpy` | Data loading and manipulation |
| `NLTK` | Tokenization, stopwords, VADER sentiment |
| `SpaCy` | Lemmatization (en_core_web_sm) |
| `scikit-learn` | TF-IDF, Logistic Regression, Naive Bayes, Random Forest |
| `matplotlib` / `seaborn` | All charts and visualizations |
| `wordcloud` | Word cloud generation |
| `joblib` | Model serialization |
