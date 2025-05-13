from django.urls import path
from aat.views import index

urlpatterns = [
    path('', index)
]