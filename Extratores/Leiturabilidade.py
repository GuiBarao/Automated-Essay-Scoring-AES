from Extratores.Extrator import Extrator
import pandas as pd
import math
from Extratores.SofisticacaoLexica import SofisticacaoLexica
from Extratores.PosTags import PosTags

class Leiturabilidade (Extrator):

    def __init__(self, texto):
        super().__init__(texto)

        #Leiturabilidade usa atributos da sofisticação léxica e contagem de pos tags em seus atributos
        self.sofisticacaoLexica = SofisticacaoLexica(texto) 
        self.posTags = PosTags(texto)


    def extrair(self):
        return [
            self.gunningFog(),
            self.flesch_readindEase(),
            self.flesch_kincaid(),
            self.dale_chall(),
            self.automated_readabilityIndex(),
            self.simple_gobbledygook(),
            self.lix(),
            self.word_variationIndex(),
            self.nominal_ratio()

        ]


    def nComplexWords(self):
        tokens = self.tokenizado(exclui_stopwords=True, exclui_especiais=True, lower=True)

        freq = pd.read_csv('data\\frequencias.csv')

        return self.sofisticacaoLexica.nWords() - freq['palavra'].isin(tokens).sum()

    #14. Gunning Fog index
    def gunningFog(self):
        return 0.4 * ((self.sofisticacaoLexica.nWords() / self.sofisticacaoLexica.nSentences()()) + 100 * (self.nComplexWords() / self.sofisticacaoLexica.nWords()))
        
    #15. Flesch reading ease
    def flesch_readindEase(self):
        return 226 - 1.04 * (self.sofisticacaoLexica.nWords() / self.sofisticacaoLexica.nSentences()()) - 72 * (sum(self.sofisticacaoLexica.nSyllables_eachWord()()) / self.sofisticacaoLexica.nWords())
    
    #16. Flesch Kincaid grade level,
    def flesch_kincaid(self):
        return 0.36 * (self.sofisticacaoLexica.nWords() / self.sofisticacaoLexica.nSentences()()) + 10.4 * (sum(self.sofisticacaoLexica.nSyllables_eachWord()()) / self.sofisticacaoLexica.nWords()) - 18
        
    #17. Dale-Chall readability formula
    def dale_chall(self):
        percent_ComplexWords = (self.nComplexWords() / self.sofisticacaoLexica.nWords()) * 100
        return (0.1579 * percent_ComplexWords) + (0.0496 * self.sofisticacaoLexica.average_sentenceLen()) + 3.6365

    def nLetters(self):
        text = self.texto
        return sum(c.isalpha() for c in text)

    #18. automated readability index
    def automated_readabilityIndex(self):
        return (4.6 * (self.sofisticacaoLexica.nLetters() / self.sofisticacaoLexica.nWords()) + 
                0.44 * (self.sofisticacaoLexica.nWords() / self.sofisticacaoLexica.nSentences()()) - 20)

    #19. simple measure of Gobbledygook 
    #adaptado
    def simple_gobbledygook(self):
        return math.sqrt(1.043 * (30 * self.nComplexWords() / self.sofisticacaoLexica.nSentences()()) + 3.1291)

    #20. LIX
    def lix(self):
        return ((self.nComplexWords() / self.sofisticacaoLexica.nWords()) * 100) + self.sofisticacaoLexica.average_sentenceLen()
    
    def nWordTypes(self):
        return len(set(self.tokenizado(exclui_especiais=True, exclui_stopwords=True)))

    #21. word variation index
    def word_variationIndex(self):

        numerador = math.log(self.sofisticacaoLexica.nWords(), 10)
        denominador = math.log(2 - math.log(self.sofisticacaoLexica.nUniqueWords(), 10) / math.log(self.sofisticacaoLexica.nWords(), 10), 10)

        return 0 if denominador == 0 else numerador / denominador
        

    def n_substantivos(self):
        return self.posTags.count_of_tag("NOUN")

    def n_pronomes(self):
        return self.posTags.count_of_tag("PRON")
    
    def n_verbos(self):
        return self.posTags.count_of_tag("VERB")
    
    #22. nominal ratio
    def nominal_ratio(self):
        substantivos = self.posTags.n_substantivos()
        preposicoes = self.posTags.n_preposition()
        participios = self.posTags.n_participle()
        pronomes = self.posTags.n_pronomes()
        adverbios = self.posTags.n_adverb()
        verbos = self.posTags.n_verbos()

        try:
            return (substantivos + preposicoes + participios) / (pronomes + adverbios + verbos)
        except:
            return 0