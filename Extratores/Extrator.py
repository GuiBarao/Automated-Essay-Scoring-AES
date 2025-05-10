from abc import ABC, abstractmethod
import spacy
import math
    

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
    
    def nomes_proprios(self):
        tokensTexto = Extrator.pln(self.texto)
        nomes = [entidade.text.lower() for entidade in tokensTexto.ents if entidade.label_ == "PER"]
        
        nomes_maisculos_e_minusculos = []

        for nome in nomes:
            nomes_maisculos_e_minusculos.append(nome)
            nomes_maisculos_e_minusculos.append(nome.capitalize())


        return list(set(nomes_maisculos_e_minusculos))
    

    def sentences(self):
        pontos = ['.','!','?']
        sentencas = []
        tokens = self.tokenizado()

        sentenca_aux = []
        for token in tokens:

            if token in pontos:
                sentencas.append(sentenca_aux)
                sentenca_aux = []
            else:
                if token.isalpha():
                    sentenca_aux.append(token)
        
        if len(sentenca_aux) != 0 : 
            sentencas.append(sentenca_aux)

        return sentencas


    def nWordTypes(self):
        return len(set(self.tokenizado(exclui_especiais=True, exclui_stopwords=True)))
    
    def janelas_deslizantes(self):
        
        tokens = self.tokenizado()


        tam_janela = int(len(tokens) * 0.25) + 1
        tam_janela = max(tam_janela, 1)

        #   25          = 10
        #   tam_janela  = passo
        passo = math.ceil((tam_janela*10)/25)

        janelas = []

        inicio = 0 
        
        fim = tam_janela

        while(fim <= len(tokens)):

            janelas.append(tokens[inicio : fim])
            
            inicio += passo
            fim += passo

            if (fim > len(tokens)):

                fim = len(tokens)
                janelas.append(tokens[inicio : fim])
                break
        
        janelas_strings = [' '.join(janela) for janela in janelas]

        return janelas_strings