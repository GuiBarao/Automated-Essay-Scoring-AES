from django.urls import path
from usuarios.views import login, cadastro, perfil, historico

urlpatterns = [
    path('login/', login, name="login"),
    path('cadastro/', cadastro, name="cadastro"),
    path('perfil/', perfil, name="perfil"),
    path('perfil/historico/', historico, name="historico")
]