from django.db import models
from django.contrib.auth.models import User

class Perfil(models.Model):

    usuario = models.OneToOneField(User, null=False, blank=False, on_delete=models.PROTECT)
    tipoModelo = models.CharField(null=False, blank=False)
    tipoCorpus = models.CharField(null=False, blank=False)