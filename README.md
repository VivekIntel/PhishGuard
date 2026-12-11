# PhishGuard — Threat Intel & ML Phishing URL Analyzer

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-Web%20Framework-000000?style=for-the-badge&logo=flask&logoColor=white)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-Gradient%20Boosting-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![Accuracy](https://img.shields.io/badge/Test%20Accuracy-97.4%25-10B981?style=for-the-badge)

**PhishGuard** is a machine learning-powered web application that inspects URLs in real time to detect phishing and malicious websites. Instead of relying on static blocklists—which fail against newly registered zero-day phishing domains—PhishGuard extracts **30 lexical, WHOIS/DNS, and HTML DOM signals** and evaluates them using a **Gradient Boosting Classifier**.

---

## Table of Contents
- [Overview](#overview)
- [System Architecture](#system-architecture)
- [Feature Engineering (30 Signals)](#feature-engineering-30-signals)
- [Model Benchmarks & Evaluation](#model-benchmarks--evaluation)
- [Live Testing Screenshots](#live-testing-screenshots)
- [Project Structure](#project-structure)
- [Installation & Local Setup](#installation--local-setup)
- [Key Findings & Future Scope](#key-findings--future-scope)
- [Author](#author)

---

## Overview

Phishing attacks rely on visually and semantically deceptive URLs to steal credentials, session tokens, and financial data. Traditional signature-based filters lag behind fast-flux domains and short-lived phishing kits.

PhishGuard approaches URL triage like an automated threat-intel pipeline:
1. Accepts a raw URL via a lightweight Flask web interface.
2. Runs real-time lexical, domain/WHOIS, and webpage DOM inspection (`feature.py`).
3. Encodes 30 structured signals (`-1`, `0`, `1`) into a feature vector.
4. Scores the vector with a serialized **Gradient Boosting Classifier** (`pickle/model.pkl`) to output a clear safety probability and actionable warning.

---

## System Architecture

![PhishGuard System Architecture](architecture_diagram.png)

---

## Feature Engineering (30 Signals)

Every submitted URL is analyzed across four core threat-intelligence categories:

| Category | Extracted Indicators |
| :--- | :--- |
| **Address Bar & Lexical** | IP address in URL, URL length, URL shortening services, `@` symbol, double-slash redirects (`//`), prefix/suffix hyphens (`-`), subdomain depth, HTTPS token checks, non-standard ports |
| **Domain & WHOIS/DNS** | Domain registration length, domain age, DNS record availability, Google indexing status, external traffic signals, PageRank indicators |
| **HTML & DOM Behavior** | Suspicious `iframe` redressing, anchor URL domain mismatch (`AnchorURL`), external form handlers (`SFH`), `mailto:` submission, right-click disabling, status bar spoofing, redirect count |
| **External & Trust Signals** | SSL/HTTPS validity, favicon domain mismatch, links pointing to external domains, statistical threat reports |

> **Top Predictive Signals:** Feature importance analysis across the 11,054-URL dataset (`phishing.csv`) confirms that **HTTPS**, **AnchorURL**, and **WebsiteTraffic** carry the strongest discriminative weight for separating legitimate domains from phishing infrastructure.

---

## Model Benchmarks & Evaluation

Ten supervised machine learning classifiers were trained and evaluated on the labeled dataset. **Gradient Boosting Classifier** achieved the highest overall accuracy and F1-score and was selected for production inference.

| Rank | ML Model | Accuracy | F1-Score | Recall | Precision |
| :---: | :--- | :---: | :---: | :---: | :---: |
| **1** | **Gradient Boosting Classifier (Selected)** | **97.4%** | **97.7%** | **99.4%** | **98.6%** |
| 2 | CatBoost Classifier | 97.2% | 97.5% | 99.4% | 98.9% |
| 3 | XGBoost Classifier | 96.9% | 97.3% | 99.3% | 98.4% |
| 4 | Multi-layer Perceptron (MLP) | 96.9% | 97.3% | 99.5% | 98.1% |
| 5 | Random Forest | 96.7% | 97.1% | 99.3% | 99.0% |
| 6 | Support Vector Machine (SVM) | 96.4% | 96.8% | 98.0% | 96.5% |
| 7 | Decision Tree | 96.0% | 96.4% | 99.1% | 99.3% |
| 8 | K-Nearest Neighbors (KNN) | 95.6% | 96.1% | 99.1% | 98.9% |
| 9 | Logistic Regression | 93.4% | 94.1% | 94.3% | 92.7% |
| 10 | Naive Bayes Classifier | 60.5% | 45.4% | 29.2% | 99.7% |

---

## Live Testing Screenshots

### Legitimate / Safe URL Verification
![Safe URL Test](Screenshots/displaying%20a%20Safe%20URL.png)

### Malicious / Suspicious URL Verification
![Unsafe URL Test](Screenshots/displaying%20unsafe%20URL.png)

---

## Project Structure

```text
PhishGuard/
├── app.py                        # Flask web server & real-time inference route
├── feature.py                    # 30-feature lexical, WHOIS/DNS & HTML DOM extractor
├── train_model.py                # Model training & pickle serialization script
├── Phishing URL Detection.ipynb  # EDA, feature importance & 10-model benchmark notebook
├── phishing.csv                  # Labeled URL dataset (11,054 samples)
├── pickle/
│   └── model.pkl                 # Trained Gradient Boosting Classifier
├── templates/
│   └── index.html                # Web UI template
├── static/
│   └── styles.css                # Frontend styling
├── Screenshots/                  # Verified browser test captures
├── architecture_diagram.png      # End-to-end system architecture diagram
├── requirements.txt              # Python dependencies
└── Procfile                      # Deployment process config
```

---

## Installation & Local Setup

### Prerequisites
- Python **3.10+**
- `pip` and `git`

### Steps

1. **Clone the repository**
   ```bash
   git clone [https://github.com/VivekIntel/PhishGuard.git](https://github.com/VivekIntel/PhishGuard.git)
   cd PhishGuard
   ```

2. **Create and activate a virtual environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate        # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **(Optional) Retrain the model locally**
   ```bash
   python train_model.py
   ```

5. **Start the Flask application**
   ```bash
   python app.py
   ```

6. Open your browser and navigate to:
   ```text
   [http://127.0.0.1:5000](http://127.0.0.1:5000)
   ```

---

## Key Findings & Future Scope

### Key Takeaways
- Ensemble tree models (Gradient Boosting, CatBoost, XGBoost) significantly outperform linear and probabilistic baselines on structured URL threat features.
- Combining lexical URL heuristics with live WHOIS/DNS and HTML DOM inspection catches deceptive links even when the domain is not yet listed on public blocklists.
- High recall (**99.4%**) minimizes false negatives, reducing the risk of users visiting credential-harvesting pages.

### Planned Enhancements
- **Threat-Intel API Enrichment:** Cross-verify flagged domains with VirusTotal, PhishTank, and AbuseIPDB feeds.
- **REST API & Browser Extension:** Expose a JSON `/api/scan` endpoint for automated SOC triage and real-time Chrome/Firefox link protection.
- **Explainable Verdicts:** Display top contributing risk signals directly in the UI alongside the safety score.

---

## Author

**Vivek Kumar** — Cybersecurity & OSINT Researcher  
GitHub: [@VivekIntel](https://github.com/VivekIntel)
