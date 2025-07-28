from django.http import HttpResponse, JsonResponse
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login as logar_request
from django.contrib.auth.decorators import login_required
from usuarios.models.Perfil import Perfil
from aat.models.enums.TipoCorpus import TipoCorpus
from aat.models.enums.TipoModelo import TipoModelo
from usuarios.models.Historico import Historico
from django.utils.timezone import localtime

def login(request):
    if request.method == "GET":
        return render(request, 'usuarios/login.html')
    elif request.method == "POST":
        nome_usuario = request.POST.get("nome_usuario")
        senha = request.POST.get("senha")

        usuario = authenticate(username = nome_usuario, password = senha)

        if usuario:
            logar_request(request, usuario)
            return redirect("home")
        else:
            return HttpResponse("Email ou senha inválidos.")
    else:
        return HttpResponse(404)



def cadastro(request):
    if request.method == 'GET':
        return render(request, "usuarios/cadastro.html")
    elif request.method == 'POST':
        nome_usuario = request.POST.get('nome_usuario')
        senha = request.POST.get('senha')
        
        usuario_cadastrado = User.objects.filter(username=nome_usuario).first()

        if usuario_cadastrado:
            return HttpResponse("Nome de usuário já cadastrado")
        
        novo_usuario = User.objects.create_user(username=nome_usuario, password=senha)
        novo_usuario.save()

        novo_perfil = Perfil(usuario=novo_usuario, tipoModelo= TipoModelo.GERAL, tipoCorpus=TipoCorpus.FUNDAMENTAL)
        novo_perfil.save()
        return HttpResponse("Usuário cadastrado com  sucesso.")
        
        
@login_required(login_url='login')
def perfil(request):
    perfil = Perfil.objects.get(usuario=request.user.id)
    return render(request, "usuarios/perfil.html", {
        "tipoModelo" : perfil.tipoModelo,
        "tipoCorpus" : perfil.tipoCorpus,
        "nomeUsuario": perfil.usuario,
        "dataRegistro": request.user.date_joined
    })


@login_required(login_url='login')
def historico(request):
    if request.method == "GET":
        return render(request, "usuarios/historico.html")

    else:
        return HttpResponse(404)


@login_required(login_url='login')
def get_historico(request):
    if(request.method == "GET"):
        textos = Historico.objects.filter(usuario=request.user.id)

        textos_ordenados = textos.order_by("timeStamp_submissao")
        textos_ordenados = textos_ordenados.reverse()
       

        return JsonResponse([{"texto": txt.texto,
          "etiqueta": txt.etiqueta,
          "timeStamp_submissao": localtime(txt.timeStamp_submissao).strftime("%d/%m/%Y %H:%M"),
          "criterio": txt.criterio,
          "corpus": txt.corpus,
          "avaliacao": txt.avaliacao} for txt in textos_ordenados], safe=False)
    else:
        return HttpResponse(404)

def ajustar_criterios(request):
    if(request.method == "POST"):
        criterioRequest = request.POST.get("criterio")
       
        perfil = Perfil.objects.get(usuario=request.user.id)
   
        perfil.tipoModelo = TipoModelo(int(criterioRequest))
        
        perfil.save()

        return redirect("perfil")
    
def ajustar_corpus(request):
        if(request.method == "POST"):
            corpusRequest = request.POST.get("corpus")
            
            perfil = Perfil.objects.get(usuario=request.user.id)
            
            perfil.tipoCorpus = TipoCorpus(int(corpusRequest))
            
            perfil.save()

            return redirect("perfil")