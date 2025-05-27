from django.urls import path
from aat.views import index, submeter_texto

urlpatterns = [
    path('', index),
    path('submeter_texto', submeter_texto)
]