from django.urls import path
from .views import AnalyzeQueryView

urlpatterns = [
    path('analyze_query/', AnalyzeQueryView.as_view(), name='analyze_query'),
]
