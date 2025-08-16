
from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

class RegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')

class HeartInputForm(forms.Form):
    # Common UCI Heart Disease features (you can customize as needed)
    age = forms.IntegerField(min_value=1, max_value=120)
    sex = forms.ChoiceField(choices=[(1,'Male'),(0,'Female')])
    cp = forms.ChoiceField(label="Chest Pain Type", choices=[(0,'Typical angina'),(1,'Atypical angina'),(2,'Non-anginal pain'),(3,'Asymptomatic')])
    trestbps = forms.IntegerField(label="Resting Blood Pressure (mm Hg)", min_value=50, max_value=250)
    chol = forms.IntegerField(label="Serum Cholesterol (mg/dl)", min_value=100, max_value=700)
    fbs = forms.ChoiceField(label="Fasting Blood Sugar > 120 mg/dl", choices=[(1,'True'),(0,'False')])
    restecg = forms.ChoiceField(label="Resting ECG Results", choices=[(0,'Normal'),(1,'ST-T abnormality'),(2,'Left ventricular hypertrophy')])
    thalach = forms.IntegerField(label="Max Heart Rate Achieved", min_value=60, max_value=250)
    exang = forms.ChoiceField(label="Exercise Induced Angina", choices=[(1,'Yes'),(0,'No')])
    oldpeak = forms.FloatField(label="ST depression induced by exercise")
    slope = forms.ChoiceField(label="Slope of peak exercise ST segment", choices=[(0,'Upsloping'),(1,'Flat'),(2,'Downsloping')])
    ca = forms.IntegerField(label="Number of major vessels (0-3) colored by fluoroscopy", min_value=0, max_value=3)
    thal = forms.ChoiceField(label="Thalassemia", choices=[(1,'Normal'),(2,'Fixed defect'),(3,'Reversable defect')])
