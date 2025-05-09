from Extratores.Extrator import Extrator

class PosTags(Extrator):

    def __init__(self, texto):
        super().__init__(texto)

    def count_of_tag(self, searched_tag):
        tokensPos = self.tokenizado_pos()
        
        posTags = [pos for _, pos in tokensPos]

        count = 0

        for tag in posTags:
            if(tag == searched_tag):
                count+=1

        return count