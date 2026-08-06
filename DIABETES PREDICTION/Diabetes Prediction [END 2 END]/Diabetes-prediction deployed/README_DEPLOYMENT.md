# Deployment Guide

This folder contains the Flask web app for diabetes prediction.

## Recommended free deployment

### Option 1: Render
1. Create a GitHub repository and push the contents of this folder.
2. Go to https://render.com and sign in with GitHub.
3. Create a new **Web Service**.
4. Select your repository.
5. Set the environment:
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app`
6. Deploy the service.

### Option 2: Railway
1. Create a GitHub repo and push this folder.
2. Go to https://railway.app and create a new project.
3. Connect the repository.
4. Set the start command to `gunicorn app:app`.
5. Deploy.

## Notes
- The app uses `gunicorn` in production.
- The `runtime.txt` file locks Python to `python-3.11.8`.
- The app now binds to `0.0.0.0` and runs with `debug=False` in production.

## Local run
```bash
python app.py
```

Then open `http://127.0.0.1:5000`.
