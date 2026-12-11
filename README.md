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
paths, read-only emergency-preparation guidance, and a lightweight animated EEE
emblem. The search field only filters what is displayed; the app has no admin
panel, content editor, or user content storage. The emblem uses CSS 3D effects
rather than WebGL, so it avoids an extra graphics dependency and works without
downloading external assets.

The supplied EEE logo is displayed from `assets/eee-logo.png`. Replace that PNG
to use a different logo.

## Updating site content

Make site content and layout changes in `app.py` using VS Code, or edit the
repository files on GitHub with an account that has write access. Update the
logo by replacing `assets/eee-logo.png`. Review and test changes before
committing them; the deployed site does not provide editing or publishing
controls.

The virtual environment is local to this computer and is excluded from Git.
When deploying, install dependencies from `requirements.txt` in the hosting
environment instead of uploading `.venv`.

## Deploy with Streamlit Community Cloud

1. Sign in at [Streamlit Community Cloud](https://share.streamlit.io/) using GitHub.
2. Create an app from `asifali8855-hub/emergency-engineer-web-app`.
3. Select the `main` branch and `app.py` as the app entry point, then deploy.

The service installs the dependencies listed in `requirements.txt`. Keep API
keys and other private values in the deployment platform's secrets settings,
not in the repository.
