from django.db import models

from .enums.TipoModelo import TipoModelo
from .Usuario import Usuario
from .Extratores.extrator_utils import instancia_extrator, extrair_geral
import joblib

class Texto(models.Model):

    usuario = models.ForeignKey(Usuario, null=False, blank=False, on_delete=models.PROTECT)
    texto = models.TextField(null=False, blank=False)
    data_hora_submissao = models.DateTimeField(auto_now_add=True)


    def avaliacao(self):
        atributos = self.extrair_atributos()

        caminho_modelo = TipoModelo.caminho(self.usuario.modelo, self.usuario.corpus)

        modelo = joblib.load(caminho_modelo)

        return modelo.predict([atributos])

    def extrair_atributos(self):

        if(self.usuario.modelo == TipoModelo.GERAL):
            return extrair_geral(self.texto)

        extrator = instancia_extrator(self.usuario.modelo, self.texto)
        return extrator.extrair()

        
'''
from aat.models.Texto import Texto
from aat.models.Usuario import Usuario
from aat.models.enums.TipoModelo import TipoModelo                                                                                                                    
from aat.models.enums.TipoCorpus import TipoCorpus                                                                                          
txt = Texto(usuario = Usuario.objects.get(id=0), texto = "SinopseChapeuzinho Vermelho Use-a com carinho. Como sua avó estava doente, Chapeuzinho Vermelho pensou em levar uma cesta repleta de guloseimas. Mas, para chegar lá, ela precisa atravessar um bosque cheio de distrações e perigos, tomando cuidado para não se perder.") 
'''

