from models.Extratores.Extrator import Extrator
from models.Extratores.SofisticacaoLexica import SofisticacaoLexica
import math
import pandas as pd

class DiversidadeLexica(Extrator):

    def __init__(self, texto):
        super().__init__(texto)

        #DiversidadeLexica usa atributos da sofisticação léxica em seus atributos.
        self.sofisticacaoLexica = SofisticacaoLexica(texto) 

    def extrair(self):
        return [
                self.typeToken_ratio(),
                self.guiraud_index(),
                self.yule_K(),
                self.hapax_legomena(),
                self.advanced_guiraud()
        ]

    #23. type-token-ratio
    def typeToken_ratio(self):
            return self.sofisticacaoLexica.nWords() / self.nWordTypes()
    
    #24. Guiraud’s index
    def guiraud_index(self):
        return self.nWordTypes() / math.sqrt(self.sofisticacaoLexica.nWords())
    
    #25. Yule’s K
    def yule_K(self):

        tokens = self.tokenizado(exclui_especiais=True, exclui_stopwords=True)
        dict_freq = {token : tokens.count(token) for token in tokens}
        
        maior_freq = max(dict_freq.values())

        Vr = [None]
        i = 1
        while(i <= maior_freq):

            r = list(dict_freq.values()).count(i)
            Vr.append(r)
            i+=1

        somatorio = 0
        for i, freq_Words in enumerate(Vr):
            if i == 0:
                continue

            somatorio += (i * i) * freq_Words

        numerador = somatorio - self.sofisticacaoLexica.nWords()
        
        return math.pow(10,4) * numerador / math.pow(self.sofisticacaoLexica.nWords(), 2)
    
    #27. hapax legomena - number of words occurring only once in a text, 
    def hapax_legomena(self):
        return self.sofisticacaoLexica.nUniqueWords()

    def nAdvanced_wordTypes(self):
        tokens = self.tokenizado(exclui_stopwords=True, exclui_especiais=True, lower=True)

        set_tokens = set(tokens)

        freq = pd.read_csv('data\\frequencias.csv')

        return len(set_tokens) - freq['palavra'].isin(set_tokens).sum()

    #28. advanced Guiraud.
    def advanced_guiraud(self):

        return self.nAdvanced_wordTypes() / math.sqrt(self.sofisticacaoLexica.nWords())
       