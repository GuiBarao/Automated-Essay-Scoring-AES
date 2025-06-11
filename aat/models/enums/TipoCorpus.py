from enum import Enum 


class TipoCorpus(Enum):
    ENSINO_MEDIO = 0
    FUNDAMENTAL = 1

    @classmethod
    def caminho_corpus(cls, tipoCorpus):
        if(tipoCorpus == TipoCorpus.ENSINO_MEDIO):
            return "modelos_am\\uol\\"
        
        if(tipoCorpus == TipoCorpus.FUNDAMENTAL):
            return "modelos_am\\kaggle\\"
