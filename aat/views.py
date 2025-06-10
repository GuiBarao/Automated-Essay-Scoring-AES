from django.shortcuts import render
from aat.models.Texto import Texto
from usuarios.models.Perfil import Perfil, Historico
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json

# Create your views here.

def index(request):
    return render(request, "aat\\index.html")

@csrf_exempt 
def submeter_texto(request):
    if(request.method == 'POST'):

        novo_texto = json.loads(request.body).get('texto')
        etiqueta = json.loads(request.body).get('etiqueta')

        try:
            texto = Texto( texto = novo_texto)
            avaliacao = texto.avaliacao()

            if(request.user.is_authenticated):
                
                perfil = Perfil(usuario=request.user)
                registro = Historico(texto=texto,perfil=perfil,
                                     etiqueta=etiqueta,criterio=perfil.modelo, 
                                     corpus=perfil.corpus, avaliacao=avaliacao)

                registro.save()

            return JsonResponse({"avaliacao" : int(avaliacao)})
        
        except(Exception):
            return JsonResponse({"Status 400" :"Erro na avaliacação"})
    else:
        return JsonResponse({"Erro" : "Método de requisição não permitido"})
    