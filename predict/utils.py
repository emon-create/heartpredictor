
import json
import os
import numpy as np

MODEL_DIR = os.path.join(os.path.dirname(__file__), 'ml_models')

def _load_sav_model():
    try:
        import joblib
    except Exception as e:
        return None, f'joblib not available: {e}'
    path = os.path.join(MODEL_DIR, 'heart_model.sav')
    if not os.path.exists(path):
        return None, f'.sav model not found at {path}'
    try:
        model = joblib.load(path)
        return model, None
    except Exception as e:
        return None, f'Failed to load .sav model: {e}'

def _load_h5_model():
    # Optional
    try:
        from tensorflow.keras.models import load_model
    except Exception as e:
        return None, f'tensorflow not available: {e}'
    path = os.path.join(MODEL_DIR, 'heart_model.h5')
    if not os.path.exists(path):
        return None, f'.h5 model not found at {path}'
    try:
        model = load_model(path)
        return model, None
    except Exception as e:
        return None, f'Failed to load .h5 model: {e}'

def load_any_model(prefer='sav'):
    # Try preferred, then fallback
    errors = []
    if prefer == 'sav':
        m, err = _load_sav_model()
        if m is not None: return m, 'sav', None
        errors.append(err)
        m, err = _load_h5_model()
        if m is not None: return m, 'h5', None
        errors.append(err)
    else:
        m, err = _load_h5_model()
        if m is not None: return m, 'h5', None
        errors.append(err)
        m, err = _load_sav_model()
        if m is not None: return m, 'sav', None
        errors.append(err)
    return None, None, '; '.join([e for e in errors if e])

def predict_with_model(model, model_type, features_list):
    X = np.array([features_list], dtype=float)
    if model_type == 'sav':
        # scikit-learn style
        if hasattr(model, 'predict_proba'):
            proba = float(model.predict_proba(X)[0,1])
        else:
            # fallback: sigmoid on decision_function if available
            if hasattr(model, 'decision_function'):
                import math
                z = float(model.decision_function(X)[0])
                proba = 1/(1+math.exp(-z))
            else:
                proba = 0.5
        label = int(model.predict(X)[0])
        return label, proba
    elif model_type == 'h5':
        # Keras expects float32
        proba = float(model.predict(X.astype('float32'), verbose=0)[0][0])
        label = 1 if proba >= 0.5 else 0
        return label, proba
    else:
        raise ValueError('Unknown model type')
