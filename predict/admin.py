
from django.contrib import admin
from .models import PredictionLog

@admin.register(PredictionLog)
class PredictionLogAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'created_at', 'model_type', 'predicted_label', 'predicted_proba')
    list_filter = ('model_type', 'created_at')
    search_fields = ('inputs_json',)
