
# Heart Disease Predict Using Machine Learning (Django)

## Features
- Load ML model from `.sav` (scikit-learn) or `.h5` (Keras) — `.sav` preferred
- Registration, Login, Logout (Django auth)
- Predict form, result page, and per-user dashboard with recent predictions
- Bootstrap UI + simple CSS
- SQLite database

## Project Structure
```
heartpredictor/
  manage.py
  heartpredictor/
    settings.py, urls.py, wsgi.py, asgi.py
  predict/
    apps.py, models.py, views.py, urls.py, forms.py, utils.py
    migrations/
    ml_models/
      heart_model.sav
      heart_model.h5   (placeholder)
    templates/predict/
      base.html, index.html, predict_form.html, result.html, register.html, login.html, dashboard.html
    static/css/style.css
  requirements.txt
```

## Quick Start

1. **Create & activate virtualenv (recommended)**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # Windows: .venv\Scripts\activate
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Apply migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

4. **Create superuser (optional, for admin panel)**
   ```bash
   python manage.py createsuperuser
   ```

5. **Run server**
   ```bash
   python manage.py runserver
   ```

6. Open: http://127.0.0.1:8000/

## Using Your Own Model
- Replace `predict/ml_models/heart_model.sav` with your trained scikit-learn pipeline saved by `joblib.dump(model, path)`.
- Or replace `predict/ml_models/heart_model.h5` with a Keras model. Install TensorFlow and the app will attempt to load the `.h5` model if `.sav` isn't found.

## Input Feature Order (13 features)
1. age
2. sex (1=Male, 0=Female)
3. cp (0-3)
4. trestbps
5. chol
6. fbs (1/0)
7. restecg (0-2)
8. thalach
9. exang (1/0)
10. oldpeak (float)
11. slope (0-2)
12. ca (0-3)
13. thal (1-3)

## Notes
- If neither `.sav` nor `.h5` loads, the app uses a simple heuristic fallback to generate a rough risk estimate.
- Timezone is set to Asia/Dhaka.
- Static files are served from `predict/static` in development.
