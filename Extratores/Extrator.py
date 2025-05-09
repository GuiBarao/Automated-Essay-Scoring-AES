from abc import ABC, abstractmethod
import spacy

class Extrator(ABC):

    pln = spacy.load("pt_core_news_lg")

    def __init__(self, texto):
        self.texto = texto

    @abstractmethod
    def extrair(self) -> list : pass


    def tokenizado(self, exclui_stopwords = False, exclui_especiais = False, lower = False):
        self.texto = str(self.texto).replace('\n', ' ')
        
        tokensTexto = Extrator.pln(self.texto)

        if exclui_stopwords:
            tokensTexto = [token for token in tokensTexto if not token.is_stop]

        if exclui_especiais:
            tokensTexto = [token for token in tokensTexto if token.is_alpha]

        tokensTexto = [token.text for token in tokensTexto]

        if lower:
            tokensTexto = [token.lower() for token in tokensTexto]

        return tokensTexto
    

    def tokenizado_pos(self):
        tokens = Extrator.pln(self.texto)

        return [(token.text, token.pos_) for token in tokens]
    