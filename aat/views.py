from django.shortcuts import render
from aat.models.Texto import Texto
from usuarios.models.Perfil import Perfil
from usuarios.models.Historico import Historico
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from aat.models.enums.TipoCorpus import TipoCorpus
from aat.models.enums.TipoModelo import TipoModelo
from django.contrib.auth.decorators import login_required
import json

def index(request):
    return render(request, "aat\\index.html")

@csrf_exempt 
def submeter_texto(request):
    if not request.user.is_authenticated:
        return JsonResponse({"erro": "Usuário não autenticado."}, status=401)
    if(request.method == 'POST'):
        payload = json.loads(request.body.decode())
        novo_texto = payload.get('texto')
        etiqueta = payload.get('etiqueta')

        perfil = Perfil.objects.get(usuario=request.user.id)

        modelo = TipoModelo[perfil.tipoModelo.split('.')[-1]]
        corpus = TipoCorpus[perfil.tipoCorpus.split('.')[-1]]

        try:
            texto = Texto( texto = novo_texto, tipoModelo=modelo, corpus=corpus)
            avaliacao = texto.avaliacao()
            try:
                if request.user.is_authenticated:
                    registro = Historico(usuario = request.user,
                                        texto=novo_texto,
                                        etiqueta=etiqueta,criterio=modelo, 
                                        corpus=corpus, avaliacao=avaliacao)
                    registro.save()
            except Exception as e:
                raise Exception("Erro ao salvar no histórico: ", e)
            return JsonResponse({"avaliacao" : int(avaliacao)})
            
        
        except Exception:
            return JsonResponse({"Status 400" :"Erro na avaliacação"})
    else:
        return JsonResponse({"Erro" : "Método de requisição não permitido"})
    