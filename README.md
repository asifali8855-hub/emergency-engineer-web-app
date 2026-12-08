# Emergency Engineer Experts

The initial Streamlit foundation for the Emergency Engineer Experts (EEE)
engineering and emergency-learning portal.

## Run locally

Open a terminal in this project folder, then activate the project virtual
environment in PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install the project's Python packages:

```powershell
python -m pip install -r requirements.txt
```

Start the app:

```powershell
python -m streamlit run app.py
```

Streamlit prints a local URL in the terminal, usually
`http://localhost:8501`.

## Current stage

The current page provides a Streamlit entry point, dark engineering theme,
responsive landing page, searchable learning disciplines, suggested learning
paths, and a lightweight animated EEE emblem. The emblem uses CSS 3D effects
rather than WebGL, so it avoids an extra graphics dependency and works without
downloading external assets.

The supplied EEE logo is displayed from `assets/eee-logo.png`. Replace that PNG
to use a different logo. Authentication, database-backed content, file management,
and GitHub publishing are not implemented yet.

The virtual environment is local to this computer and is excluded from Git.
When deploying, install dependencies from `requirements.txt` in the hosting
environment instead of uploading `.venv`.
