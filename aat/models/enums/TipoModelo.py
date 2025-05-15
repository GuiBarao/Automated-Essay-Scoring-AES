from django.db import models
from .TipoCorpus import TipoCorpus

class TipoModelo(models.IntegerChoices):

    AUTOCORRELACAO = 0, "Autocorrelação"
    COERENCIA = 1, "Coerência"
    DADOS_ESPACIAIS = 2, "Dados Espaciais"
    DIVERSIDADE_LEXICA = 3, "Diversidade Léxica"
    GRAMATICA = 4, "Gramática"
    LEITURABILIDADE = 5, "Leiturabilidade"
    MECANICA = 6, "Mecânica"
    POS_TAGS = 7, "POS-Tags"
    SOFISTICACAO_LEXICA = 8, "Sofisticação Léxica"
    GERAL = 9, "Geral"

    @staticmethod
    def arquivo_modelo(tipoModelo):
        mapa_arquivos = {TipoModelo.AUTOCORRELACAO : "autocorrelacao_espacial.pkl", 
                    TipoModelo.COERENCIA : "coerencia.pkl", 
                    TipoModelo.DADOS_ESPACIAIS : "dados_espaciais.pkl", 
                    TipoModelo.DIVERSIDADE_LEXICA: "diversidade_lexica.pkl",
                    TipoModelo.GRAMATICA: "gramatica.pkl", 
                    TipoModelo.LEITURABILIDADE: "leiturabilidade.pkl", 
                    TipoModelo.MECANICA: "mecanica.pkl", 
                    TipoModelo.POS_TAGS: "pos_tags.pkl", 
                    TipoModelo.SOFISTICACAO_LEXICA: "sofisticacao_lexica.pkl",
                    TipoModelo.GERAL: "geral.pkl"}
        
        return mapa_arquivos[tipoModelo]


    @staticmethod
    def caminho(tipo_modelo, tipo_corpus):

        caminho_corpus = TipoCorpus.caminho_corpus(tipo_corpus)

        return caminho_corpus + "\\" + TipoModelo.arquivo_modelo(tipo_modelo)
