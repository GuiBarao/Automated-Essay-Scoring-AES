from django.shortcuts import render


def login(request):
    return render(request, "usuarios/login.html")


def cadastro(request):
    return render(request, "usuarios/cadastro.html")

def perfil(request):
    return render(request, "usuarios/perfil.html")

def historico(request):
    return render(request, "usuarios/historico.html")