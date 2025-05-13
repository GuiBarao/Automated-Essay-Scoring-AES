from models.Extratores.Extrator import Extrator

class Gramatica(Extrator):


    def extrair(self):
        return [
            self.n_differents_posTags(),
            self.height_treeSentence()
        ]

    #29. number of different PoS tags
    def n_differents_posTags(self):
        tokensPos = self.tokenizado_pos()
        
        posTags = [pos for _, pos in tokensPos]

        set_tags = set(posTags)
        
        return len(set_tags)
    
    #30. height of the tree presenting sentence structure
    def height_treeSentence(self):
        doc = Extrator.pln(self.texto)
        somaAlturas = 0

        for sentenca in doc.sents:

            n_antecessores = [len(list(token.ancestors)) for token in sentenca]
            
            somaAlturas += max(n_antecessores) + 1
            

        return somaAlturas
