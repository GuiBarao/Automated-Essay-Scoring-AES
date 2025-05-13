from datetime import datetime
from models.TipoModelo import TipoModelo
from models.Extratores.extrator_utils import instancia_extrator, extrair_geral
import joblib

class Texto:

    def __init__(self, id, idUsuario, texto, tipo_modelo, corpus):
        self.id = id
        self.idUsuario = idUsuario
        self.texto = texto
        self.tipo_modelo = tipo_modelo
        self.corpus = corpus
        self.data_hora_submissao = datetime.now()


    def avaliacao(self):
        atributos = self.extrair_atributos()

        caminho_modelo = TipoModelo.caminho(self.tipo_modelo, self.corpus)

        modelo = joblib.load(caminho_modelo)

        return modelo.predict([atributos])

    def extrair_atributos(self):

        if(self.tipo_modelo == None):
            return extrair_geral(self.texto)

        extrator = instancia_extrator(self.tipo_modelo, self.texto)
        return extrator.extrair()

        
        




