from models.Extratores.Extrator import Extrator

class Mecanica(Extrator):

    diretorio_dicionario = "data\\dicionario.txt"


    def extrair(self):
        return [
            self.n_speelChecking_errors(),
            self.n_capitalization_errors()
        ]

    @staticmethod
    def set_dicionario():
        with open (Mecanica.diretorio_dicionario, 'r', encoding='utf-8') as arq:
            lista = arq.readlines()

        palavras = [linha.strip('\n') for linha in lista]

        return set(palavras)

    #65. number of spellchecking errors  
    def n_speelChecking_errors(self):        
        tokens = self.tokenizado(exclui_especiais=True, lower=True)

        cont = 0

        dicionario_set = Mecanica.set_dicionario()
        nomes_proprios = self.nomes_proprios()

        for token in tokens:
            
            if (token not in dicionario_set) and (token not in nomes_proprios):
                cont +=1 

        return cont
        
    #66. number of capitalization errors
    def n_capitalization_errors(self):
        
        sentencas = self.sentences()
        
        count = 0

        nomes_proprios = self.nomes_proprios()

        for sent in sentencas:

            for i, token in enumerate(sent):

                if (str(token).islower()):
                    if (i == 0) or (token in nomes_proprios):
                        count += 1
                else:
                    if (i != 0):
                        count += 1

        return count