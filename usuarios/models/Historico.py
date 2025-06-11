from django.db import models
from django.contrib.auth.models import User


class Historico(models.Model):
    usuario = models.ForeignKey(User, null=False, blank=False, on_delete=models.PROTECT)
    texto = models.TextField(null=False, blank=False)
    etiqueta = models.TextField(null=True, blank=True)
    timeStamp_submissao = models.DateTimeField(auto_now_add=True)
    criterio = models.TextField(null=False, blank=False)
    corpus = models.TextField(null=False, blank=False)
    avaliacao = models.IntegerField(null=False, blank=False)
    