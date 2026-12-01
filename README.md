# 🛡️ Intrusion — Machine Learning Techniques Applied for Detection of Cyber Attacks

A full-stack **Network Intrusion Detection System (IDS)** web application built with **Python**, **Django**, and **Scikit-learn** using the **NSL-KDD** dataset.

---

## 🌟 Key Features

- **Multi-Role Portal Access:**
  - 👨‍💼 **Administrator:** Admin login (`Admin.html`), registered user directory (`Viewusers.html`), and model accuracy overview (`Accuracy.html`).
  - 👤 **User:** Account registration with profile image upload, login, profile viewing & editing, password management, and real-time intrusion prediction (`Predict.html`).
- **Cyber Attack Prediction:** Classifies network traffic using the pre-trained ML model (`model.pkl`) across 12 input connection features into **Normal**, **DOS**, **PROBE**, **R2L**, or **U2R**.
- **Model Accuracy Comparison:** Displays classifier evaluation results for **Random Forest** (`98.6%`), **Decision Tree** (`98%`), **XGBoost** (`99%`), and **Extra Tree** (`99%`).
- **Dual Database Support:** Automatically connects to **MySQL** (`Intrusion` database via `PyMySQL`) when port `3306` is active, and falls back to **SQLite** (`db.sqlite3`) seamlessly.

---

## 📄 Project Documentation & Presentation

Direct links to the project documentation, notebook, and analysis reports:

| Document / Report | Description | Format | Direct Link |
| :--- | :--- | :---: | :---: |
| **Project Documentation** | Detailed project documentation, architecture, and workflow | DOCX | [📄 View / Download (DOCX)](intrusion.docx) |
| **ML Training Notebook** | Dataset preprocessing, analysis, training, and `model.pkl` export | IPYNB | [📓 Open Notebook (IPYNB)](notebook.ipynb) |
| **Dataset EDA Report** | Interactive exploratory data analysis and profiling report | HTML | [📊 View EDA Report (HTML)](pandas_profiling.html) |
| **Correlation & Summary** | Feature correlation matrix and numerical summary tables | CSV | [📈 corrm.csv](corrm.csv) / [num_summary.csv](num_summary.csv) |

---

## 📁 Repository File Structure

```text
Intrusion/
├── Intrusion/                  # Django Core Configuration
│   ├── __init__.py
│   ├── settings.py             # Global project settings & SQLite/template config
│   ├── urls.py                 # Main URL router
│   └── wsgi.py                 # WSGI entry point
├── User/                       # Main Application Package
│   ├── migrations/             # Django migrations directory
│   ├── static/                 # Static assets (CSS, banner images, user profiles)
│   │   ├── images/             # UI banner and theme images
│   │   ├── profiles/           # User profile pictures
│   │   └── style.css           # Application stylesheet
│   ├── templates/              # HTML templates (Admin, User, Predict, Accuracy, etc.)
│   ├── admin.py                # Django Admin registrations
│   ├── apps.py                 # App configuration
│   ├── models.py               # Data models module
│   ├── tests.py                # Application tests module
│   ├── urls.py                 # Application routes mapping
│   └── views.py                # Auth, profile, MySQL/SQLite fallback, and ML prediction logic
├── NSL_Dataset/                # NSL-KDD Dataset
│   ├── Train.txt               # Training dataset
│   └── Test.txt                # Testing dataset
├── manage.py                   # Django administrative script
├── run.bat                     # One-click startup script for Windows
├── model.pkl                   # Pre-trained ML model loaded via joblib
├── db.sqlite3                  # Local SQLite database fallback
├── intrusion.sql               # MySQL database schema & sample data dump
├── intrusion.docx              # Project documentation
├── notebook.ipynb              # ML training & evaluation notebook
├── pandas_profiling.html       # Dataset profiling HTML report
├── corrm.csv                   # Feature correlation matrix
├── num_summary.csv             # Numerical feature summary
├── .gitignore                  # Git ignore rules
└── README.md                   # Project overview & quick start guide
```

---

## 🚀 Quick Start Guide

### 1. Prerequisites

- Python 3.12+ installed
- Git installed
- *(Optional)* MySQL server on port `3306` (if not running, SQLite `db.sqlite3` is used automatically)

### 2. Clone the Repository

```bash
git clone https://github.com/TRIPUROSUNDAROOBEHERA/Intrusion.git
cd Intrusion
```

### 3. Create & Activate Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install django numpy scikit-learn joblib pymysql
```

### 5. Database Setup

- **SQLite (Default fallback):** Ready to use out of the box with `db.sqlite3` when MySQL is not running on `127.0.0.1:3306`.
- **MySQL (Optional):** Start MySQL on port `3306` and import `intrusion.sql` to create the `intrusion` database and `register` table.

### 6. Launch the Development Server

```bash
python manage.py runserver
```

Open your browser and navigate to `http://127.0.0.1:8000/`. *(Admin credentials configured in `User/views.py`: `admin` / `admin`.)*

*(Alternatively on Windows, simply double-click `run.bat` to start on `http://127.0.0.1:8000` or `http://127.0.0.1:8002`.)*

---

## 🛠️ Tech Stack

- **Backend:** Python, Django 6.1
- **Database:** SQLite3 / MySQL compatible (`intrusion.sql`)
- **Frontend:** HTML, CSS, Django Templates
- **Libraries & ML:** Scikit-learn, NumPy, Joblib, PyMySQL, Jupyter Notebook, Pandas Profiling
- **Dataset:** NSL-KDD (`Train.txt` / `Test.txt`)

---

## 👤 Author

- Tripurosundaro Behera
- GitHub: [@TRIPUROSUNDAROOBEHERA](https://github.com/TRIPUROSUNDAROOBEHERA)
- Repository: [TRIPUROSUNDAROOBEHERA/Intrusion](https://github.com/TRIPUROSUNDAROOBEHERA/Intrusion)
