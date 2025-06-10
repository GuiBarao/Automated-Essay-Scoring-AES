from django.db import models
from django.contrib.auth.models import User
from aat.models.enums.TipoCorpus import TipoCorpus
from aat.models.enums.TipoModelo import TipoModelo

from aat.models.Texto import Texto

class Perfil(models.Model):
    
    usuario = models.OneToOneField(User, null=False, blank=False, on_delete=models.PROTECT)
    modelo = models.IntegerField(choices=TipoModelo, default=TipoModelo.GERAL)
    corpus = models.IntegerField(choices=TipoCorpus, default=TipoCorpus.FUNDAMENTAL)


class Historico(models.Model):
    texto = models.ForeignKey(Texto, null=False, blank=False, on_delete=models.PROTECT)
    perfil = models.ForeignKey(Perfil, null=False, blank= False, on_delete=models.PROTECT)
    etiqueta = models.TextField()
    timeStamp_submissao = models.DateTimeField(auto_now_add=True)
    criterio = models.TextField(null=False, blank=False)
    corpus = models.TextField(null=False, blank=False)
    avaliacao = models.IntegerField(null=False, blank=False)
    