from django.db import models
from .enums.TipoCorpus import TipoCorpus
from .enums.TipoModelo import TipoModelo

class Usuario(models.Model):
    
    email = models.CharField(max_length=100, blank=False, null=False)
    senha = models.CharField(max_length=25, blank=False, null=False)
    modelo = models.IntegerField(choices=TipoModelo)
    corpus = models.IntegerField(choices=TipoCorpus)

    def submeter_texto(self, texto):
        pass