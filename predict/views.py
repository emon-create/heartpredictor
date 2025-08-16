
import json
from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import RegistrationForm, HeartInputForm
from .models import PredictionLog
from .utils import load_any_model, predict_with_model

def home(request):
    return render(request, 'predict/index.html')

def register_view(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, 'Registration successful. Please log in.')
            return redirect('login')
    else:
        form = RegistrationForm()
    return render(request, 'predict/register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username or password')
    return render(request, 'predict/login.html')

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def dashboard(request):
    logs = PredictionLog.objects.filter(user=request.user).order_by('-created_at')[:20]
    return render(request, 'predict/dashboard.html', {'logs': logs})

@login_required
def predict_view(request):
    model, model_type, err = load_any_model(prefer='sav')
    if err and not model:
        messages.warning(request, f'Could not load ML model automatically: {err}. Using simple rule-based fallback.')
    if request.method == 'POST':
        form = HeartInputForm(request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            # Ordered features matching the form definition
            features = [
                cd['age'],
                int(cd['sex']),
                int(cd['cp']),
                cd['trestbps'],
                cd['chol'],
                int(cd['fbs']),
                int(cd['restecg']),
                cd['thalach'],
                int(cd['exang']),
                cd['oldpeak'],
                int(cd['slope']),
                cd['ca'],
                int(cd['thal']),
            ]
            if model:
                label, proba = predict_with_model(model, model_type, features)
            else:
                # Simple heuristic fallback if no model available
                risk_score = 0
                risk_score += 1 if cd['age'] > 50 else 0
                risk_score += 1 if cd['trestbps'] > 140 else 0
                risk_score += 1 if cd['chol'] > 240 else 0
                risk_score += 1 if cd['exang'] == '1' else 0
                label = 1 if risk_score >= 2 else 0
                proba = min(0.95, 0.25 + 0.2 * risk_score)

            log = PredictionLog.objects.create(
                user=request.user,
                inputs_json=json.dumps(cd),
                model_type=model_type if model else 'heuristic',
                predicted_label=label,
                predicted_proba=proba,
            )
            context = {
                'label': label,
                'proba': round(proba*100, 2),
                'inputs': cd,
                'log': log,
            }
            return render(request, 'predict/result.html', context)
    else:
        form = HeartInputForm()
    return render(request, 'predict/predict_form.html', {'form': form})
