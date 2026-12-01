# Machine Learning Techniques Applied for Detection of Cyber Attacks (Intrusion Detection System)

A Django-based **Network Intrusion Detection System (IDS)** powered by a pre-trained Machine Learning model on the **NSL-KDD** dataset (`NSL_Dataset/Train.txt` and `NSL_Dataset/Test.txt`). The web application allows users to register, manage their profile, and predict whether network traffic is **Normal** or belongs to an attack category (**DOS**, **PROBE**, **R2L**, or **U2R**), while providing an Admin panel to view registered users and model accuracy comparisons.

---

## Key Features

- **Cyber Attack Prediction (`Predict.html`)**: Accepts network connection features (attack signature, `count`, `dst_host_diff_srv_rate`, `dst_host_same_src_port_rate`, `dst_host_same_srv_rate`, `dst_host_srv_count`, `flag`, `last_flag`, `logged_in`, `same_srv_rate`, `serror_rate`, `service_http`) and classifies traffic using `model.pkl` into:
  - `Normal`
  - `DOS` (Denial of Service)
  - `PROBE` (Surveillance / Probing)
  - `R2L` (Remote to Local)
  - `U2R` (User to Root)
- **Model Accuracy Comparison (`Accuracy.html`)**: Displays evaluation results across multiple classifiers:
  - Random Forest — `98.6%`
  - Decision Tree — `98%`
  - XGBoost — `99%`
  - Extra Tree — `99%`
- **User Portal**: Registration with profile image upload, login, profile viewing, profile editing, and password updates.
- **Admin Dashboard**: Admin login, full registered users list, and accuracy comparison table.
- **Dual Database Support**: Connects to MySQL (`Intrusion` database via `PyMySQL`) when port `3306` is available, and automatically falls back to SQLite (`db.sqlite3`).

---

## Project Documentation & Reports

- [`intrusion.docx`](intrusion.docx) — Project documentation / report.
- [`notebook.ipynb`](notebook.ipynb) — Jupyter Notebook for dataset analysis, preprocessing, training, and model export (`model.pkl`).
- [`pandas_profiling.html`](pandas_profiling.html) — Interactive HTML exploratory data analysis (EDA) report.
- [`corrm.csv`](corrm.csv) & [`num_summary.csv`](num_summary.csv) — Feature correlation matrix and numerical summary outputs.

---

## Repository File Structure

```text
Intrusion/
├── Intrusion/                  # Django project configuration
│   ├── __init__.py
│   ├── settings.py             # Project settings & templates/SQLite config
│   ├── urls.py                 # Root URL routing
│   └── wsgi.py                 # WSGI entry point
├── User/                       # Main Django application
│   ├── migrations/
│   ├── static/
│   │   ├── images/             # UI banner & theme images
│   │   ├── profiles/           # User profile images
│   │   └── style.css           # Application stylesheet
│   ├── templates/              # HTML templates (index, Admin, Login, Register, Predict, Accuracy, etc.)
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py                 # App-level URL routes
│   └── views.py                # Auth, profile, MySQL/SQLite fallback, and ML prediction logic
├── NSL_Dataset/
│   ├── Train.txt               # NSL-KDD training dataset
│   └── Test.txt                # NSL-KDD test dataset
├── corrm.csv                   # Correlation matrix
├── db.sqlite3                  # SQLite database (auto-used if MySQL is unavailable)
├── intrusion.docx              # Project documentation
├── intrusion.sql               # MySQL schema & sample data dump
├── manage.py                   # Django management CLI
├── model.pkl                   # Pre-trained ML model loaded via joblib
├── notebook.ipynb              # ML training & evaluation notebook
├── num_summary.csv             # Numerical feature summary
├── pandas_profiling.html       # Dataset profiling HTML report
├── run.bat                     # Windows startup script
├── .gitignore
└── README.md
```

---

## Quick Start Guide

### 1. Clone the repository
```bash
git clone https://github.com/TRIPUROSUNDAROOBEHERA/Intrusion.git
cd Intrusion
```

### 2. Set up a Python virtual environment & install dependencies
```powershell
python -m venv venv
venv\Scripts\activate
pip install django numpy scikit-learn joblib pymysql
```

### 3. Database setup (Optional MySQL)
- **SQLite (Default fallback):** Works out of the box using `db.sqlite3` if MySQL is not running on port `3306`.
- **MySQL (Optional):** Start MySQL on `127.0.0.1:3306` and import `intrusion.sql` to create the `intrusion` database and `register` table.

### 4. Run the application
- **Windows shortcut:** Double-click or run `run.bat` (starts on `http://127.0.0.1:8000`, or `http://127.0.0.1:8002` if port `8000` is busy).
- **Manual command:**
  ```powershell
  python manage.py runserver
  ```

### 5. Open in browser
- Home page: `http://127.0.0.1:8000/`
- Admin login credentials (configured in `User/views.py`): `admin` / `admin`

---

## Tech Stack

- **Backend:** Python, Django
- **Machine Learning & Data Analysis:** Scikit-learn, NumPy, Joblib, Jupyter Notebook, Pandas Profiling
- **Dataset:** NSL-KDD (`Train.txt` / `Test.txt`)
- **Database:** SQLite (`db.sqlite3`) / MySQL (`intrusion.sql`, `PyMySQL`)
- **Frontend:** HTML, CSS, Django Templates

---

## Author

- **Tripurosundaro Behera**
- GitHub: [@TRIPUROSUNDAROOBEHERA](https://github.com/TRIPUROSUNDAROOBEHERA)
- Repository: [TRIPUROSUNDAROOBEHERA/Intrusion](https://github.com/TRIPUROSUNDAROOBEHERA/Intrusion)
