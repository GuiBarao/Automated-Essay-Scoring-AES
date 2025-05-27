from django.shortcuts import render
from aat.models.Texto import Texto
from django.http import JsonResponse
import json
from django.contrib.auth.models import User
from django.views.decorators.csrf import csrf_exempt


# Create your views here.

def index(request):
    return render(request, "aat\\index.html")

@csrf_exempt 
def submeter_texto(request):
    if(request.method == 'POST'):

        novo_texto = json.loads(request.body).get('texto')

        texto = Texto( texto = novo_texto)

        try:
            avaliacao = texto.avaliacao()
            return JsonResponse({"avaliacao": int(avaliacao)})
        
        except(Exception):
            return JsonResponse({"Status 400" :"Erro na avaliacação"})
    else:
        return JsonResponse({"Erro" : "Método de requisição não permitido"})