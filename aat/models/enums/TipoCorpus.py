from django.db import models


class TipoCorpus(models.IntegerChoices):
    ENSINO_MEDIO = 0, "Ensino Médio"
    FUNDAMENTAL = 1, "Fundamental"

    @classmethod
    def caminho_corpus(cls, tipoCorpus):
        if(tipoCorpus == TipoCorpus.ENSINO_MEDIO):
            return "modelos_am\\uol\\"
        
        if(tipoCorpus == TipoCorpus.FUNDAMENTAL):
            return "modelos_am\\kaggle\\"
