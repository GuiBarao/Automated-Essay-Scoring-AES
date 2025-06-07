from django.http import HttpResponse
from django.shortcuts import render
from django.contrib.auth.models import User



def login(request):
    return render(request, "usuarios/login.html")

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
        return HttpResponse("Usuário cadastrado com sucesso.")
        
        

def perfil(request):
    return render(request, "usuarios/perfil.html")

def historico(request):
    return render(request, "usuarios/historico.html")