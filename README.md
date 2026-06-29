<div align="center">

# 🛡️ VulnScanner

### A web application vulnerability scanner with a live web dashboard

*Detects the most common OWASP web vulnerabilities, visualises the results, and exports a professional PDF report.*

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.0-000000?logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![Tests](https://img.shields.io/badge/tests-pytest-0A9EDC?logo=pytest&logoColor=white)](#-testing)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Status](https://img.shields.io/badge/status-educational-success.svg)](#-disclaimer)

</div>

---

## 📖 Overview

**VulnScanner** is an end-to-end web security toolkit built for an Information Security course. It is made of three parts that work together to demonstrate a complete *attack → detect → report* workflow:

| Component | What it does |
|-----------|--------------|
| 🎯 **Mock Vulnerable Website** | A Flask app seeded with **intentional** vulnerabilities to act as a safe, legal target. |
| 🔍 **Scanner Engine** | A pure-Python engine that crawls a target and probes it for 10 classes of vulnerability, reporting findings with severity ratings. |
| 🖥️ **Web Dashboard** | A polished web UI that runs the scanner, streams live progress, charts the results, and exports a PDF report. |

> The scanner is **target-agnostic** — point it at any URL you are authorised to test, not just the bundled mock site.

---

## ✨ Features

- **9 vulnerability checks** — SQL Injection, Reflected & Stored XSS, CSRF, IDOR, Open Redirect, insecure Cookie flags, missing Security Headers, HTTPS/HSTS, and brute-force Rate Limiting.
- **🕷️ Automatic crawler** — spiders the target (same domain) to discover links and forms, then probes whatever it finds, so coverage isn't limited to a hardcoded endpoint list.
- **💾 Persistent scan history** — completed scans are stored in SQLite and survive restarts, browsable from a dedicated history page.
- **📤 Multi-format export** — download any report as **PDF**, **JSON**, or **CSV**.
- **Severity scoring** — every finding is rated `HIGH` / `MEDIUM` / `LOW` / `INFO`.
- **Live web dashboard** — real-time progress bar, expandable findings, and interactive doughnut charts (Chart.js).
- **CLI mode** — run a full scan from the terminal with a clean tabular report.
- **Actionable remediation** — each vulnerability ships with a concrete fix recommendation.
- **Thread-safe scan engine** — concurrent scans with bounded in-memory state.
- **Tested** — automated `pytest` suite (16 tests) covering the detection logic and crawler.

---

## 🖼️ Screenshots

> _Add screenshots/GIFs here to make the project pop for reviewers._

| Scan input | Results dashboard |
|------------|-------------------|
| `docs/screenshot-home.png` | `docs/screenshot-results.png` |

---

## 🏗️ Architecture

```
                ┌───────────────────────────┐
                │   Web Dashboard (8080)    │   Flask + Chart.js + ReportLab
                │   scanner_web/app.py      │
                └─────────────┬─────────────┘
                              │ imports
                              ▼
                ┌───────────────────────────┐
                │   Scanner Engine          │   requests + prettytable
                │   scanner/scanner.py      │
                └─────────────┬─────────────┘
                              │ HTTP probes
                              ▼
                ┌───────────────────────────┐
                │   Target Website (5000)   │   any authorised URL —
                │   mock_website/app.py     │   bundled mock site by default
                └───────────────────────────┘
```

---

## 🧰 Tech Stack

- **Language:** Python 3.10+
- **Web framework:** Flask 3
- **HTTP client:** Requests
- **Reporting:** ReportLab (PDF), PrettyTable (CLI)
- **Frontend:** Vanilla JS, Chart.js, custom CSS
- **Testing:** pytest

---

## 🚀 Getting Started

### 1. Prerequisites

- Python **3.10 or newer**
- `pip` and (recommended) a virtual environment

### 2. Installation

```bash
# Clone the repository
git clone <your-repo-url>
cd Project

# Create and activate a virtual environment
python -m venv venv
source venv/bin/activate        # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Run it

Open **two terminals**.

**Terminal 1 — start the target (mock vulnerable site):**

```bash
python run_website.py          # serves http://127.0.0.1:5000
```

**Terminal 2 — start the web dashboard:**

```bash
python run_web_scanner.py      # open http://127.0.0.1:8080
```

Enter `localhost:5000` in the dashboard and hit **Scan Now**.

#### Prefer the command line?

```bash
python run_scanner.py                       # scans http://127.0.0.1:5000 by default
python run_scanner.py http://example.com    # scan any authorised target
```

---

## 🔬 Vulnerability Coverage

| # | Vulnerability | Where it's tested | Severity |
|---|---------------|-------------------|----------|
| 1 | SQL Injection | `/login`, `/search` + crawled forms | 🔴 High |
| 2 | Reflected XSS | `/search` + crawled forms | 🔴 High |
| 3 | Stored XSS | `/comments` | 🔴 High |
| 4 | IDOR | `/profile/<id>`, `/api/user/<id>` | 🔴 High |
| 5 | Missing HTTPS / HSTS | site-wide | 🔴 High |
| 6 | Missing CSRF protection | all forms | 🟠 Medium |
| 7 | Missing Security Headers | site-wide | 🟠 Medium |
| 8 | Insecure Cookie flags | site-wide | 🟠 Medium |
| 9 | Open Redirect | `/redirect` (+ common params) | 🟠 Medium |
| 10 | No Rate Limiting | `/login` | 🟠 Medium |

> Endpoints are also **auto-discovered** by the built-in crawler — the scanner probes forms it finds, not just the ones listed above.

---

## 🧪 Testing

```bash
pip install -r requirements-dev.txt
pytest -v
```

The suite mocks HTTP responses so it runs offline and without a live target.

---

## 📁 Project Structure

```
Project/
├── mock_website/            # Intentionally vulnerable target app
│   ├── app.py
│   └── templates/
├── scanner/                 # Core scanning engine
│   └── scanner.py
├── scanner_web/             # Web dashboard (Flask + Chart.js + PDF/JSON/CSV export)
│   ├── app.py
│   ├── storage.py           # SQLite persistence for scan history
│   └── templates/
├── tests/                   # Automated pytest suite
│   └── test_scanner.py
├── run_website.py           # Launch the mock target  (port 5000)
├── run_web_scanner.py       # Launch the web dashboard (port 8080)
├── run_scanner.py           # Launch the CLI scanner
├── requirements.txt
├── requirements-dev.txt
└── README.md
```

---

## 🗺️ Roadmap

- [x] Persist scan history to a database (SQLite)
- [x] Auto-crawler for endpoint/form discovery
- [x] Multi-format export (PDF / JSON / CSV)
- [x] Open Redirect & insecure-cookie checks
- [ ] Add authenticated-scan support (session/cookie injection)
- [ ] Expand checks (SSRF, directory traversal)
- [ ] Dockerise the full stack with `docker-compose`
- [ ] CI pipeline (GitHub Actions) running the test suite

---

## ⚠️ Disclaimer

This project is for **educational purposes only**.

- The bundled `mock_website` is **deliberately insecure** — never deploy it to a public server.
- Only scan systems you **own** or have **explicit written permission** to test. Unauthorised scanning may be illegal.
- The authors accept no liability for misuse.

---

## 👥 Authors

Built for an **Information Security** course by:

- **Areesha Tahir**
- **Hadia Imran Raja**
- **Zainab Tariq**

---

## 📄 License

Released under the [MIT License](LICENSE).
