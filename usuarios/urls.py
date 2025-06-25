from django.urls import path
from usuarios.views import login, cadastro, perfil, historico, get_historico, ajustar_criterios, ajustar_corpus

urlpatterns = [
    path('login/', login, name="login"),
    path('cadastro/', cadastro, name="cadastro"),
    path('perfil/', perfil, name="perfil"),
    path('perfil/historico/', historico, name="historico"),
    path("perfil/historico/get_historico/", get_historico, name="get_historico"),
    path("ajustar_criterios", ajustar_criterios, name="ajustar_criterios"),   
    path("ajustar_corpus", ajustar_corpus, name="ajustar_corpus")   
]