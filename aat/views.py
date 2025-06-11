from django.shortcuts import render
from aat.models.Texto import Texto
from usuarios.models.Historico import Historico
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from aat.models.enums.TipoCorpus import TipoCorpus
from aat.models.enums.TipoModelo import TipoModelo
import json

# Create your views here.

def index(request):
    return render(request, "aat\\index.html")

@csrf_exempt 
def submeter_texto(request):
    if(request.method == 'POST'):

        novo_texto = json.loads(request.body).get('texto')
        etiqueta = json.loads(request.body).get('etiqueta')

        modelo = TipoModelo.GERAL
        corpus = TipoCorpus.FUNDAMENTAL

        try:
            
            texto = Texto( texto = novo_texto, tipoModelo=modelo, corpus=corpus)
           
            avaliacao = texto.avaliacao()
            try:
                if(request.user.is_authenticated):
                    registro = Historico(usuario = request.user,
                                        texto=novo_texto,
                                        etiqueta=etiqueta,criterio=modelo, 
                                        corpus=corpus, avaliacao=avaliacao)
                    registro.save()
            except Exception as e:
                print("Erro ao salvar no histórico: ", e)

            return JsonResponse({"avaliacao" : int(avaliacao)})
            
        
        except(Exception):
            return JsonResponse({"Status 400" :"Erro na avaliacação"})
    else:
        return JsonResponse({"Erro" : "Método de requisição não permitido"})
    