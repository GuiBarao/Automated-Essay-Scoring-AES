from django.shortcuts import render
from aat.models.Texto import Texto
from django.http import JsonResponse
import json
from django.contrib.auth.models import User


# Create your views here.

def index(request):
    return render(request, "aat\\index.html")

def submeter_texto(request):
    if(request.method == 'POST'):

        novo_texto = request.POST.get('texto')

        texto = Texto( texto = novo_texto)

        return JsonResponse({"avaliacao" : texto.avaliacao()})
    else:
        return JsonResponse({"Erro": "Método não permitido"}, status=400)