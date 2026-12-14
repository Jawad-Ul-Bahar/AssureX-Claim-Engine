# AssureX Claim Engine - AI-Powered Warranty Adjudication Platform

> **Project Name:** AssureX Claim Engine  
> **Theme:** AI-Powered Document Ops  
> **Category:** NextWave AI and ML  
> **Version:** 1.0.0  

---

## 🚀 Overview

**AssureX Claim Engine** is an enterprise-grade AI-powered warranty claim validation and adjudication platform. It automates complex claim processing for manufacturers and service centers by combining:
1. **Python Tabular Machine Learning** (XGBoost — 92% accuracy on the project's synthetic test set, 207/225)
2. **Computer Vision Claim Summary Card Classifier** (Google Teachable Machine - Keras/TensorFlow)
3. **Configurable Warranty Business Rule Engine** (JSON category policies)
4. **Document OCR & SHA-256 Hashing Engine** (EasyOCR / Tesseract / Hash Security)
5. **Dual-Model Comparison & Decision Fusion Engine**

Claims are classified into three distinct categories:
- 🟢 **Likely Valid** (Auto-Approval Candidate)
- 🔴 **Likely Invalid** (Auto-Rejection Candidate)
- 🟡 **Manual Review Required** (Flagged for Reviewer Queue)

---

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[User / Service Center] -->|Submit Claim & Upload Files| B[Web Application Interface]
    B --> C[OCR & Document Parser]
    C -->|Extract Data & SHA-256 Hash| D[Data Pre-processing Engine]
    
    D -->|Tabular Record| E[Python ML Classification Model]
    D -->|Render Visual Card| F[Claim Summary Card Generator]
    F -->|Visual Image| G[Google Teachable Machine Classifier]
    
    E -->|Class + Probabilities| H[Dual-Model Comparison & Consistency Engine]
    G -->|Class + Probabilities| H
    
    D --> I[Configurable Warranty Business Rule Engine]
    C --> J[Contradiction & Duplicate Detector]
    
    H --> K[Final Decision Fusion Engine]
    I --> K
    J --> K
    
    K -->|Likely Valid / Likely Invalid / Manual Review| L[Claim Adjudication & Audit Trail]
    L -->|Dashboard / Reviewer Queue| M[Adjudication Dossier & Override Modal]
```

---

## 🛠️ Technology Stack & Dependencies

- **Frontend & Web Framework:** FastAPI, Jinja2, HTML5, Vanilla CSS3 (Dark Glassmorphic UI), FontAwesome 6
- **Backend & Database:** Python 3.12.3 (verified; 3.11+ works), SQLAlchemy ORM, SQLite (`database/assurex.db`), Uvicorn
- **Machine Learning & Vision:** Scikit-Learn, TensorFlow, Keras, Joblib, Pandas, NumPy, Pillow (PIL)
- **Document Processing:** EasyOCR / Tesseract, Regex, SHA-256 Hash Engine

---

## ⚡ One-Click Execution (Windows)
Double-click `run_app.bat` in this directory (or project root). It will automatically set thread safety flags, launch the Uvicorn web server, and open `http://127.0.0.1:8000` in your default browser.

---

## 💻 Manual Setup & Execution Guide

### 1. Prerequisites
Install **Python 3.12.3** (verified version; 3.11+ works) from https://www.python.org/downloads/ — on Windows tick **"Add python.exe to PATH"**.

### 2. Setup Environment
```bash
# Clone the repository
git clone https://github.com/Jawad-Ul-Bahar/AssureX-Claim-Engine.git
cd AssureX-Claim-Engine/"02 Source Repository"

# Activate virtual environment
.venv\Scripts\activate   # Windows
# source .venv/bin/activate # Linux/Mac

# Install dependencies
pip install -r requirements.txt

# Optional extras — Teachable Machine vision CNN + scanned-image OCR.
# Exact pinned versions verified on Python 3.12.3:
#   tensorflow==2.16.2  keras==3.0.5  tf-keras==2.16.0  easyocr==1.7.2
# (tf-keras is the legacy Keras 2 loader the Teachable Machine .h5
# model needs.) The core app runs without these: decisions then use
# the tabular model + policy rules only and the dossier says so.
pip install -r requirements-optional.txt
```

### 3. Initialize Database & Seed Data
```bash
python src/assurex_claim_engine/db/database.py
```

### 4. Generate Synthetic Dataset & Visual Claim Summary Cards
```bash
# Generates 1,500 structured claims (500 Valid, 500 Invalid, 500 Manual Review)
python dataset_generator/generate_dataset.py

# Renders 2,550 visual Claim Summary Card images (including 2+ training variations)
python dataset_generator/generate_summary_cards.py
```

### 5. Train Tabular ML & Vision Classifier Models
```bash
# Train & benchmark Random Forest, XGBoost, LightGBM
python src/assurex_claim_engine/models/tabular_model.py

# Vision Model is trained on Google Teachable Machine website and exported as Keras .h5
# (Files placed in GTM Models/ directory)
```

### 6. Run Web Application Server
```bash
python -m uvicorn src.assurex_claim_engine.web.app:app --host 127.0.0.1 --port 8000 --reload
```
Open your browser and navigate to: **`http://127.0.0.1:8000`**

---

## 🔑 Demo Accounts

Demo accounts for every role (Administrator, Claim Reviewer, Service
Center, Customer) are seeded automatically on first run. Default
passwords are intentionally **not published in this README** — when
running your own copy, read them in the seed code
(`src/assurex_claim_engine/db/database.py`, the `init_db` function).
Change them before any shared or public deployment.

---

## 🧪 Automated Testing & Verification

Run the full pytest suite (**52 tests**, covering all **11 mandatory SRS scenarios**, the vision-unavailable fallback, and weighted fusion in `tests/test_weighted_fusion.py`):
```bash
pytest tests/
```

### Mandatory Scenario Coverage Checklist
- [x] **Scenario 1:** Valid Claim (Passed rules, high dual-model confidence)
- [x] **Scenario 2:** Invalid Claim (Excluded damage / liquid spill)
- [x] **Scenario 3:** Manual Review (Borderline features / missing receipt)
- [x] **Scenario 4:** Expired Warranty (Claim submission past warranty end date)
- [x] **Scenario 5:** Missing Document Alert (Receipt or serial photo missing)
- [x] **Scenario 6:** Duplicate Claim Detection (Matching document hash or serial)
- [x] **Scenario 7:** Contradictory Timeline (Fault date prior to purchase date)
- [x] **Scenario 8:** Serial Number Mismatch (User serial vs OCR extracted serial)
- [x] **Scenario 9:** Unauthorized Repair (Previous repair by unauthorized center)
- [x] **Scenario 10:** Tricky Boundary Date (Claim filed on exact last day of coverage)
- [x] **Scenario 11:** Model Disagreement (strong vision contradiction routed to Reviewer; weak vision votes recorded, not vetoing)

---

## ⚖️ Weighted Decision Fusion (Vision Supports, Never Vetoes)

The tabular XGBoost model is the primary signal (92% accuracy on the
project's synthetic test set, 207/225). The Teachable Machine vision
model reads a rendered summary card and is materially weaker — on the
225-claim synthetic test set it votes "Manual Review" for the large
majority of claims — so it is treated as a **supporting signal, not a
veto**. Thresholds are configurable in `config/settings.yaml` in this folder
(`tabular_strong_threshold`, `vision_strong_contradiction_threshold`,
`uncertainty_threshold`):

| Rule | Outcome |
| :--- | :--- |
| Hard policy fail, warning, duplicate, contradiction, or manual-review policy trigger | **Manual Review Required** — always, regardless of either model |
| Tabular predicts "Manual Review", or tabular confidence < 60% | **Manual Review Required** |
| Vision predicts the opposite decisive class (Valid vs Invalid) at ≥ 80% confidence | **Manual Review Required** (strong contradiction). A vision "Manual Review" vote is an abstention, never a contradiction |
| Strong tabular (≥ 75%) + policy pass + no strong vision contradiction | **Likely Valid / Likely Invalid**; any vision disagreement is recorded honestly on the dossier |
| Moderate tabular (60–75%) | Decides only when vision agrees with the tabular class; otherwise **Manual Review Required** |

Verified live with TensorFlow installed: a strong Valid claim
(tabular 79.7%, vision "Manual Review" 62.7%) → **Likely Valid**; a
strong Invalid claim (tabular 96.5%, vision "Manual Review" 68.5%) →
**Likely Invalid**; a claim with a missing mandatory document →
**Manual Review Required**. Across the full 225-claim synthetic test
set the fusion auto-decides 88 claims (64 Likely Valid, 24 Likely
Invalid) and routes 137 to manual review — neither everything nor
nothing is automated.

---

## 📊 Deliverables & Reports

- 📄 **Requirements Breakdown & Roadmap:** [`PROJECT_REQUIREMENTS_AND_ROADMAP.md`](PROJECT_REQUIREMENTS_AND_ROADMAP.md)
- 📈 **30-Claim Model Comparison Report:** [`reports/model_comparison_report.md`](reports/model_comparison_report.md)
- 📝 **AI Tool Usage Declaration:** [`AI_USAGE.md`](AI_USAGE.md)

---
*AssureX Claim Engine v1.0.0 - Built for Aptech Technical Evaluation.*
