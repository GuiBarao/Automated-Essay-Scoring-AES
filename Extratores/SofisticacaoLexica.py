from Extratores.Extrator import Extrator
import syllapy

class SofisticacaoLexica(Extrator):

    def __init__(self, texto):
        super().__init__(texto)

    def extrair(self):
        return [
            self.nChar(),
            self.nWords(),
            self.nLongWords(),
            self.nShortWords(),
            self.most_frequent_wordLen(),
            self.average_wordLen(),
            self.nSentences(),
            self.nLongSentences(),
            self.nShortSentences(),
            self.mostFrequent_sentenceLen(),
            self.average_sentenceLen(),
            self.nUniqueWords(),
            self.nStopWords()
        ]

    # 1. number of characters --
    def nChar(self):
        return len(self.texto)
    
    # 2. number of words --
    def nWords(self):
        return len(self.tokenizado(exclui_especiais=True, exclui_stopwords=True))
    
    def nSyllables_eachWord(self): 
        tokens = self.tokenizado(exclui_especiais=True, exclui_stopwords=True)
        contagem_silabas = list(map(syllapy.count, tokens))
        return contagem_silabas

    #3. number of long words --
    def nLongWords(self, min_nSilabas = 4):
        contagem = self.nSyllables_eachWord()
        longas = [c for c in contagem if c >= min_nSilabas]
        return len(longas)
    
    #4. number of short words --
    def nShortWords(self, max_nSilabas = 3):
        contagem = self.nSyllables_eachWord()
        curtas = [c for c in contagem if c <= max_nSilabas]
        return len(curtas)    
    
    def tamanho_palavras(self):
        palavras = self.tokenizado(exclui_especiais=True)
        return [len(word) for word in palavras]

    # 5. most frequent word length
    def most_frequent_wordLen(self):
        tamanhos_palavras = self.tamanho_palavras()
        
        dict_frequencias = {tamanhos_palavras.count(tamanho) : tamanho for tamanho in tamanhos_palavras}

        maior_freq = max(dict_frequencias.keys())
        return dict_frequencias[maior_freq]

    # 6. average word length
    def average_wordLen(self):
        return sum(self.tamanho_palavras()) / self.nWords()
        
    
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

    #7. number of sentences
    def nSentences(self):
        return len(self.sentences())

    #8. number of long sentences
    def nLongSentences(self, nPalavras_minimo = 20):
        frases = self.sentences()
        cont = 0
        for frase in frases:
            if len(frase) >= nPalavras_minimo:
                cont+=1
        
        return cont
    
    #9. number of short sentences
    def nShortSentences(self, nPalavras_maximo = 10):
        frases = self.sentences()
        cont = 0
        for frase in frases:
            if len(frase) <= nPalavras_maximo:
                cont+=1
        
        return cont
    
    #10. most frequent sentence length 
    def mostFrequent_sentenceLen(self):
        frases = self.sentences()


        tamanhos = [len(frase) for frase in frases]
        
        dict_frequencias = {tam : tamanhos.count(tam) for tam in set(tamanhos)}
        mais_frequente = max(dict_frequencias, key=dict_frequencias.get)
        return mais_frequente

    #11. average sentence length
    def average_sentenceLen(self):
        return self.nWords()/len(self.sentences())
    
    #12. number of different words
    def nUniqueWords(self):
        words = self.tokenizado(exclui_especiais=True, exclui_stopwords=True)
        return len(set(words))

    #13. number of stopwords.
    def nStopWords(self):
        tokens = self.tokenizado(exclui_especiais=True)
        tokens_semStop = self.tokenizado(exclui_especiais=True, exclui_stopwords=True)

        return len(tokens) - len(tokens_semStop)
