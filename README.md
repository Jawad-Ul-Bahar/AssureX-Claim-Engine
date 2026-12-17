# AssureX Claim Engine — AI Warranty Claim Adjudication Platform

**Jawad Ul Bahar | Full-Stack AI Developer | Python • React • AI Automation | SQL & MongoDB**

🌐 **Live portfolio:** [https://jawad-portfolio-nine.vercel.app](https://jawad-portfolio-nine.vercel.app)

[![GitHub Repository](https://img.shields.io/badge/GitHub-Jawad--Ul--Bahar%2FAssureX--Claim--Engine-blue?logo=github)](https://github.com/Jawad-Ul-Bahar/AssureX-Claim-Engine)
[![Python 3.11+](https://img.shields.io/badge/Python-3.11%20%7C%203.12-green.svg?logo=python)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/Framework-FastAPI-teal.svg?logo=fastapi)](https://fastapi.tiangolo.com/)
[![Tests Passing](https://img.shields.io/badge/Tests-52%2F52%20Passing-brightgreen.svg?logo=pytest)](08%20Test%20Cases%20and%20Results/)
[![License](https://img.shields.io/badge/License-All%20Rights%20Reserved-purple.svg)](02%20Source%20Repository/LICENSE)

---

### 👤 Project Lead & Core Maintainer
**Jawad Ul Bahar**  
*Lead Systems Integration, Dual-Model Decision Fusion Engine, Quality Assurance & Cloud Deployment*  
🔗 **Portfolio Repository:** [https://github.com/Jawad-Ul-Bahar/AssureX-Claim-Engine](https://github.com/Jawad-Ul-Bahar/AssureX-Claim-Engine)

> **Overview:** AssureX Claim Engine is an AI warranty claim validation platform built for the Aptech Techwiz competition. It combines tabular machine learning (XGBoost — 92% accuracy on the project's synthetic test set (207/225; uncertain or policy-violating claims are routed to human review)), a Google Teachable Machine Keras CNN for visual claim cards, deterministic rule-based category policy evaluation, and document OCR with SHA-256 duplicate detection. It is a competition/portfolio system with seeded demo data, designed to show how warranty providers and electronics brands could triage claims faster.

| Metric / Dimension | Specification |
| :--- | :--- |
| **Project Lead** | **Jawad Ul Bahar** |
| **Official Repository** | [https://github.com/Jawad-Ul-Bahar/AssureX-Claim-Engine](https://github.com/Jawad-Ul-Bahar/AssureX-Claim-Engine) |
| **Core Framework** | FastAPI (Python 3.11+) + Jinja2 Glassmorphic UI + SQLAlchemy ORM |
| **AI / ML Pipeline** | XGBoost Tabular Classifier + Google Teachable Machine CNN + Decision Fusion Engine |
| **Document Ops & Anti-Fraud** | PyMuPDF ingestion (EasyOCR optional extra) + SHA-256 Duplicate Receipt Hashing |
| **Test Verification** | 52 Automated Pytest Tests Passing (100% of 11 Mandatory SRS Scenarios) |
| **Event & Theme** | Aptech Techwiz — NextWave AI & ML (AI-Powered Document Ops) |

---

## ▶️ How to Run

This is the exact setup used to verify this project (backend started, health
endpoint OK, **52/52 tests passing**): **Python 3.12.3**, dependencies from
`requirements.txt`, server started with `launch.py` on
`http://127.0.0.1:8000`. Nothing else needs to be installed — no XAMPP, no
database server (SQLite is built in).

### Step 0 — Install Python (one time only)

| Requirement | Exact version |
| :--- | :--- |
| Python | **3.12.x recommended** (verified on 3.12.3); 3.11 also works. Do not use 3.10 or older. |
| Download | https://www.python.org/downloads/ |
| Windows installer | Tick **"Add python.exe to PATH"** before clicking Install. This is the step people miss. |
| Check it worked | Open Command Prompt and run `python --version` — it should print `Python 3.12.x`. |

### Step 1 — Get the code

Either download the ZIP from GitHub (**Code → Download ZIP**) and extract it,
or clone it:

```bash
git clone https://github.com/Jawad-Ul-Bahar/AssureX-Claim-Engine.git
```

### Step 2 — Run it

**Windows (easiest):** open the extracted/cloned folder and double-click
**`run.bat`** in the root folder. It automatically:

1. Checks Python is installed and is version 3.11+ (and tells you exactly
   what to install if not),
2. Creates a virtual environment (`.venv`) inside `02 Source Repository`,
3. Installs all dependencies from `requirements.txt`
   (first run downloads them and can take a few minutes; later runs start fast),
4. Initializes the SQLite database and seeded demo accounts,
5. Starts the server and opens **http://127.0.0.1:8000** in your browser.

To stop the server, press **Ctrl+C** in the black window, or just close it.
Next time, double-click `run.bat` again — no setup repeats.

**Manual (Windows / Linux / macOS):** the same steps `run.bat` performs:

```bash
cd "02 Source Repository"
python -m venv .venv
# Windows:      .venv\Scripts\activate
# Linux/macOS:  source .venv/bin/activate
pip install -r requirements.txt
python -c "from assurex_claim_engine.db.database import init_db; init_db()"
python launch.py
```

Then open **http://127.0.0.1:8000**. Health check:
**http://127.0.0.1:8000/health** should return `"status": "ok"`.

### Step 3 — Log in (demo accounts)

Demo accounts for every role (Administrator, Claim Reviewer, Service Center,
Customer) are seeded automatically on first run. Default passwords are
intentionally **not published in this README** — when running your own copy,
read them in the seed code:
`02 Source Repository/src/assurex_claim_engine/db/database.py` (the `init_db`
function). Change them before any shared or public deployment.

### Optional — Vision CNN + scanned-image OCR extras

The core app runs fully without these: the XGBoost tabular model and PyMuPDF
embedded-text extraction work out of the box. If the vision model is not
installed, claims are decided by the **tabular model + policy rules only**
and the dossier clearly states that the vision model was not installed and
no vision agreement is claimed (policy violations and uncertain claims
still route to manual review). To also enable the Teachable Machine CNN and
scanned-image OCR, install the optional extras into the same environment:

```bash
pip install -r requirements-optional.txt
```

This adds the exact pinned versions verified on Python 3.12.3 —
`tensorflow==2.16.2`, `keras==3.0.5`, `tf-keras==2.16.0` (the legacy
Keras 2 loader the Teachable Machine model needs; Keras 3 alone cannot
deserialize it) and `easyocr==1.7.2` — a large download (500 MB+), so
only install it if you need those two features. `run.bat` asks whether
to install these optional extras on each run (default: No).

### Troubleshooting

| Problem | Fix |
| :--- | :--- |
| `'python' is not recognized` | Python was installed without PATH. Reinstall from python.org and tick **"Add python.exe to PATH"**, then run `run.bat` again. |
| `run.bat` says Python is too old | Install Python **3.12.x** from https://www.python.org/downloads/ (3.11 minimum). |
| Dependency install fails | Check your internet connection and double-click `run.bat` again — it safely resumes. Antivirus/firewall blocking pip is the usual cause. |
| Port 8000 already in use | Close any other AssureX/server window first; `launch.py` also frees the port automatically on Windows. |
| Browser did not open | Wait a few seconds, then open http://127.0.0.1:8000 manually. First start is slower while models load. |
| Vision/OCR features unavailable | Expected without the optional extras — decisions use the tabular model + policy rules only and the dossier says so. Install `requirements-optional.txt` (above) to enable them. |
| Want a fresh database | Stop the server, delete the generated `.db` file inside `02 Source Repository`, and run `run.bat` again — demo data is re-seeded. |
| Run the tests | `pip install pytest>=8.0.0 httpx>=0.27.0` then `python -m pytest tests` inside `02 Source Repository`. |

---

## ☁️ Cloud Deployment (Render.com — Free Tier)

This project ships a [`render.yaml`](render.yaml) for one-click deployment to [Render.com](https://render.com) (free tier).

### Steps to Deploy
1. **Fork** this repository to your GitHub account (or push your clone).
2. Go to [render.com](https://render.com) → **New → Web Service** and connect your repository.
3. Render auto-detects `render.yaml` and pre-fills build/start commands.
4. In **Environment**, confirm `SECRET_KEY` is set (Render generates it automatically via `render.yaml`).
5. Click **Create Web Service** → Render builds and deploys.

### Environment Variables (pre-configured in `render.yaml`)
| Variable | Value | Purpose |
| :--- | :--- | :--- |
| `SECRET_KEY` | *(auto-generated)* | FastAPI session signing key |
| `DISABLE_SQLALCHEMY_CEXT` | `1` | Force SQLAlchemy pure-Python mode |
| `PYTHONPATH` | `src:.` | Python package resolution |
| `OPENBLAS_NUM_THREADS` / `OMP_NUM_THREADS` | `1` | Prevent OOM on 512 MB free tier |

### ⚠️ Free Tier Constraints
- **SQLite database resets on every restart** (ephemeral disk on free tier). Pre-seeded demo data will be re-initialised from scratch; no user-submitted data persists across deploys. For persistence, upgrade to a paid Render plan or migrate to PostgreSQL.
- The service **spins down after 15 minutes of inactivity**. The first request after spin-down may take 30–60 seconds.
- `demo_video.mp4` is not included in the repository (203 MB — too large for GitHub). Host it on YouTube or Google Drive and link it here once published.

---

## 🔑 Demo Accounts

Seeded demo accounts exist for each role (Administrator, Claim Reviewer, Service Center, Customer) so evaluators can walk every workflow locally. Default passwords are intentionally not published here — see the local seed script (`02 Source Repository/seed_demo.py`) when running your own copy, and change them before any shared deployment.

---


## 📸 Screenshots & Demo

**[▶ Watch the full demo video (2:29)](assurex-demo-full.mp4)** — login, a valid claim filled and approved, an invalid claim rejected, a manual-review claim decided by a human reviewer, analytics and audit trail. Tabular model: 92% accuracy on the synthetic test set (207/225); uncertain or policy-violating claims are routed to human review.

| Dashboard | Decision dossier |
| :---: | :---: |
| ![Dashboard](screenshots/01-dashboard.png) | ![Decision dossier](screenshots/04-decision-dossier.png) |
| **Claim form** | **Reviewer queue** |
| ![Claim form](screenshots/03-claim-form.png) | ![Reviewer queue](screenshots/05-reviewer-queue.png) |
| **Products** | **Analytics** |
| ![Products](screenshots/02-products.png) | ![Analytics](screenshots/06-analytics.png) |

## 🏗️ System Architecture & Dual-Model AI

AssureX Claim Engine processes claims using a multi-stage defense-in-depth pipeline:

```
[Document Upload] ──> [OCR Extraction & SHA-256 Hashing]
                                │
       ┌────────────────────────┴────────────────────────┐
       ▼                                                 ▼
[Tabular Record]                              [Claim Summary Card]
       │                                                 │
       ▼                                                 ▼
[XGBoost Classifier]                          [Google Teachable Machine CNN]
(Likely Valid / Invalid / Review)             (Visual Card Classification)
       │                                                 │
       └────────────────────────┬────────────────────────┘
                                ▼
               [Dual-Model Comparison & Consistency]
                                │
               [Warranty Policy Rule Engine (JSON)]
                                │
               [Decision Fusion & Contradiction Engine]
                                │
            ┌───────────────────┼───────────────────┐
            ▼                   ▼                   ▼
    🟢 Likely Valid     🔴 Likely Invalid   🟡 Manual Review
    (Auto-Approve)       (Auto-Reject)       (Reviewer Queue)
```

1. **Document Ingestion & OCR:** Extracts customer details, purchase dates, and serial numbers with PyMuPDF embedded-text extraction; scanned-image OCR via EasyOCR is an optional extra (`pip install -r requirements-optional.txt`). Without the optional extras the app still runs — the vision model reports unavailable and decisions are based on the tabular model + policy rules only, labelled as such on the dossier. SHA-256 receipt hashing prevents duplicate claim fraud.
2. **Tabular Machine Learning Model:** An XGBoost classifier trained on 1,500 balanced records predicts claim validity (`Likely Valid`, `Likely Invalid`, `Manual Review`).
3. **Computer Vision Model (Google Teachable Machine):** Generates standardized visual Claim Summary Cards without decision leakage, classified via a Keras Deep Learning CNN (`keras_model.h5`).
4. **Warranty Policy Engine:** JSON-driven rule validation for coverage windows, proof of purchase, authorized repair history, and excluded damages (liquid spill, unauthorized modification).
5. **Decision Fusion Engine (weighted):** The tabular model is the primary signal and vision is a supporting signal, not a veto — see *Weighted Decision Fusion* below. Strong tabular results (≥ 75%) with passing policy rules decide automatically unless vision strongly contradicts (opposite class at ≥ 80%); policy violations, uncertain tabular results and missing documents always route to a human reviewer.

---

## ⚖️ Weighted Decision Fusion (Vision Supports, Never Vetoes)

The tabular XGBoost model is the primary signal (92% accuracy on the
project's synthetic test set, 207/225). The Teachable Machine vision
model reads a rendered summary card and is materially weaker — on the
225-claim synthetic test set it votes "Manual Review" for the large
majority of claims — so it is treated as a **supporting signal, not a
veto**. Thresholds are configurable in `config/settings.yaml`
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

## 🧪 Automated Testing & SRS Verification

The full pytest suite validates all **11 mandatory SRS scenarios** and core modules:
```bash
cd "02 Source Repository"
pytest tests -v
```

### Verified Test Suite (52/52 Passing):
- [x] **Scenario 1:** Valid Claim (Passed rules, high dual-model confidence)
- [x] **Scenario 2:** Invalid Claim (Excluded damage / liquid spill hard-fail)
- [x] **Scenario 3:** Manual Review (Borderline features / missing receipt)
- [x] **Scenario 4:** Expired Warranty (Claim submission past warranty end date)
- [x] **Scenario 5:** Missing Document Alert (Receipt or serial photo missing)
- [x] **Scenario 6:** Duplicate Claim Detection (Matching document hash or serial)
- [x] **Scenario 7:** Contradictory Timeline (Fault date prior to purchase date)
- [x] **Scenario 8:** Serial Number Mismatch (User serial vs OCR extracted serial)
- [x] **Scenario 9:** Unauthorized Repair (Previous repair by unauthorized center)
- [x] **Scenario 10:** Tricky Boundary Date (Claim filed on exact last day of coverage)
- [x] **Scenario 11:** Model Disagreement (strong vision contradiction routed to Reviewer; weak vision votes recorded, not vetoing — weighted fusion tests in `tests/test_weighted_fusion.py`)
- [x] **Security & RBAC:** Role restrictions, password hashing, session cleanup, vector PDF reporting

---

## 📂 Deliverables Directory Map (16 Modules per Aptech SRS v1.0)

| Folder | Name | Highlights & Key Files |
| :---: | :--- | :--- |
| **01** | `01 Project Report` | Comprehensive documentation, architecture diagrams, database dictionary |
| **02** | `02 Source Repository` | FastAPI codebase, Jinja2 UI, ML models, DB, tests, `run_app.bat` |
| **03** | `03 Common Dataset` | 1,500 balanced synthetic claim records (CSV), 2,550 visual Claim Summary Cards |
| **04** | `04 Python Model Evidence` | Trained XGBoost model (`best_python_model.joblib`), 92% synthetic test accuracy (207/225), classification metrics |
| **05** | `05 Teachable Machine Evidence` | Exported Google Teachable Machine Keras model (`keras_model.h5`), labels, test predictions |
| **06** | `06 Model Comparison` | 30-claim side-by-side comparison table (`comparison_table.csv`), divergence analysis |
| **07** | `07 Warranty Policies` | Configurable JSON rules for Appliances, Electronics, and Automotive; Policy Field Matrix |
| **08** | `08 Test Cases and Results` | Automated pytest results (all mandatory scenarios passing), test logs |
| **09** | `09 Installation Instructions` | Step-by-step installation manual, environment setup, OCR engine configuration |
| **10** | `10 Execution Instructions` | Complete user manual for intake, OCR verification, review routing, and admin reports |
| **11** | `11 GitHub Repository` | Commit history screenshots, contribution matrix, release records |
| **12** | `12 Deployment` | Local launch guide, cloud deployment specs (Docker/PaaS), health check validation |
| **13** | `13 Demonstration Video` | High-definition demonstration video recording script and scene guide |
| **14** | `14 Technical Blog` | Published Blogger article link, offline HTML copy (`index.html`), technical article markdown |
| **15** | `15 AI Usage Declaration` | Signed team verification table, AI tools breakdown (50% AI / 50% human) |
| **16** | `16 Final Submission Checklist` | SRS v1.0 reference specification, complete bullet-by-bullet compliance CSV matrix |

---

## 👥 Contributors & Acknowledgements

Originally developed under the team banner *SFC Karachi Coders* for the Aptech Techwiz competition:

| Name | Role | Primary Technical Contributions |
| :--- | :--- | :--- |
| **Jawad Ul Bahar** | **Project Lead & Integration Architect** | System integration, dual-model comparison fusion engine, 11 mandatory test scenarios, automated pytest test suite, deployment configuration, and repository maintenance |
| **Musab-Al-Mustafa** | Full-Stack Architect | Initial web architecture, UI/UX glassmorphism templates, tabular ML model benchmarking |
| **Abdullah Murshid** | Data Engineer | Synthetic dataset generation (1,500 rows), summary card generator, feature engineering |
| **Abdul Rehman** | Backend Engineer | FastAPI routes, SQLite ORM database schema, OCR pipeline & hash security |
| **Umer Tak** | Vision Specialist | Google Teachable Machine model training, Keras H5 export, visual card classification |

---

*AssureX Claim Engine — led and maintained by Jawad Ul Bahar.*

**Jawad Ul Bahar | Full-Stack AI Developer | Python • React • AI Automation | SQL & MongoDB**
