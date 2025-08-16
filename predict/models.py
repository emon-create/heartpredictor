
from django.db import models
from django.contrib.auth.models import User

class PredictionLog(models.Model):
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    # Store inputs as JSON string for simplicity
    inputs_json = models.TextField()
    model_type = models.CharField(max_length=20, default='sav')  # 'sav' or 'h5'
    predicted_label = models.IntegerField()
    predicted_proba = models.FloatField(null=True, blank=True)

    def __str__(self):
        return f"Prediction #{self.id} by {self.user} at {self.created_at:%Y-%m-%d %H:%M}"
