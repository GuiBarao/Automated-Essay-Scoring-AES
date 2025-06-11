from .enums.TipoModelo import TipoModelo
from .Extratores.extrator_utils import instancia_extrator, extrair_geral
import joblib

class Texto():

    def __init__(self, texto, corpus, tipoModelo):
    
        self.texto = texto
        self.corpus = corpus
        self.tipoModelo = tipoModelo
 

    def avaliacao(self):
        
        atributos = self.extrair_atributos()
     

        caminho_modelo = TipoModelo.caminho(tipo_modelo=self.tipoModelo, tipo_corpus=self.corpus)
  
        modelo = joblib.load(caminho_modelo)
  
        return modelo.predict([atributos])[0]

    def extrair_atributos(self):

        if(self.tipoModelo == TipoModelo.GERAL):
           return extrair_geral(self.texto)

        extrator = instancia_extrator(self.tipoModelo, self.texto)
        return extrator.extrair()

        
'''
from aat.models.Texto import Texto
from aat.models.Usuario import Usuario
from aat.models.enums.TipoModelo import TipoModelo                                                                                                                    
from aat.models.enums.TipoCorpus import TipoCorpus                                                                                          
txt = Texto(usuario = Usuario.objects.get(id=0), texto = "SinopseChapeuzinho Vermelho Use-a com carinho. Como sua avó estava doente, Chapeuzinho Vermelho pensou em levar uma cesta repleta de guloseimas. Mas, para chegar lá, ela precisa atravessar um bosque cheio de distrações e perigos, tomando cuidado para não se perder.") 
'''

