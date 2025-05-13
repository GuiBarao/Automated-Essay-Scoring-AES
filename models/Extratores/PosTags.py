from models.Extratores.Extrator import Extrator

class PosTags(Extrator):


    def extrair(self):
        return [
                self.n_coordinating_conjunction(),
                self.n_numeral(),
                self.n_determiner(),
                self.n_existencial(),
                self.n_subordinatingConjunction(),
                self.n_adjective(),
                self.n_comparativeAdjective(),
                self.n_superlativeAdjective(),
                self.n_ordinalAdjective_or_numeral(),
                self.n_modalAuxiliary(),
                self.n_singular_or_massCommun_noun(),
                self.n_pluralCommonNoun(),
                self.n_preposition(),
                self.n_participle(),
                self.n_predeterminer(),
                self.n_genitiveMarker(),
                self.n_personalPronoun(),
                self.n_possessivePronoun(),
                self.n_adverb(),
                self.n_comparativeAdverb(),
                self.n_superlativeAdverbs(),
                self.n_preposition_or_infinitive(),
                self.n_verb_baseForm(),
                self.n_verb_pastTense(),
                self.n_verb_gerund(),
                self.n_verb_pastParticiple(),
                self.n_verb_thirdPersonSingPresent(),
                self.n_whDeterminer(),
                self.n_whAdverb(),
                self.n_whPronoun()
        ]


    def count_of_tag(self, searched_tag):
        tokensPos = self.tokenizado_pos()
        
        posTags = [pos for _, pos in tokensPos]

        count = 0

        for tag in posTags:
            if(tag == searched_tag):
                count+=1

        return count
    

    #33. coordinating conjunction #--
    def n_coordinating_conjunction(self):
        return self.count_of_tag("CCONJ")
  
    
    #34. numeral #--
    def n_numeral(self):
        return self.count_of_tag("NUM")

    #35. determiner #--
    def n_determiner(self):
        return self.count_of_tag("DET")
    
    #36. existential there #--
    def n_existencial(self):
        verbos_existenciais = [ "haver", "há", "havia", "houve", "haveria", "haverá", "haja", "houvesse", "houver", "houveram",
                                "existir", "existe", "existia", "existiu", "existirá", "existiria", "exista", "existisse", "existirão",
                                "ter", "tem", "tinha", "teve", "teria", "terá", "tenha", "tivesse", "terão"]
        
        tokens = self.tokenizado(exclui_especiais=True, lower=True)

        count = 0
        for token in tokens:
            if(token in verbos_existenciais):
                count += 1

        return count

    
    #37. preposition/subordinating conjunction  #--
    def n_subordinatingConjunction(self):
        return self.count_of_tag("SCONJ")
    
    #38. adjective #--
    def n_adjective(self):
        return self.count_of_tag("ADJ")


    @staticmethod #--
    def adj_compIgualdade(tokenAnterior, tokenPosterior):
        igualdade_adv1 = ['tão', 'quão', 'assim', 'tanto', 'quase', 'exatamente', 'igualmente']

        igualdade_adv2 = ['quanto', 'como', 'que']

        return (tokenAnterior.lower() in igualdade_adv1) and (tokenPosterior.lower() in igualdade_adv2)

    @staticmethod #--
    def adj_compSuperioridade(tokenAnterior, token):
        irregulares = ['melhor', 'pior', 'maior', 'menor', 'superior', 'inferior']

        return tokenAnterior == 'mais' or token.lower() in irregulares

    @staticmethod #--
    def adj_compInferioridade(tokenAnterior):
        return (tokenAnterior.lower() == "menos")

    #39. comparative adjective #--
    def n_comparativeAdjective(self):

        tokens = Extrator.pln(self.texto)
        
        count = 0
        
        for i, token in enumerate(tokens):

            if (token.pos_ != 'ADJ') or (i == 0) or (i == len(tokens) -1):
                continue

            tokenAnterior = tokens[i-1]
            tokenPosterior = tokens[i+1]


            if (PosTags.adj_compIgualdade(tokenAnterior.text, tokenPosterior.text)):
                count += 1

            elif (PosTags.adj_compSuperioridade(tokenAnterior.text, token.text)):
                count += 1

            elif (PosTags.adj_compInferioridade(tokenAnterior.text)):
                count += 1


        return count

    #40. superlative adjective #--
    def n_superlativeAdjective(self):
        sufixos = ['íssimo', 'íssima', 'íssimos', 'íssimas', 
            'érrimo', 'érrima', 'érrimos', 'érrimas',
            'ílimo', 'ílima', 'ílimo']

        tokens = self.tokenizado_pos()

        count = 0

        for token, tag in tokens:
            if(tag == "ADJ") and (token.lower() in sufixos):
                count += 1 

        return count


    #41. ordinal adjective or numeral #--
    def n_ordinalAdjective_or_numeral(self):

        tokens = Extrator.pln(self.texto)

        count = 0

        for token in tokens:

            if "NumType=" in str(token.morph):
                count += 1

        return count
    
    #42. modal auxiliary #--
    def n_modalAuxiliary(self):

        tokens = Extrator.pln(self.texto)

        modais_lista = ["dever", "ter", "precisar", "haver", "poder", "conseguir",
                        "saber", "querer", "pretender", "convém"]
        
        return len([token.text for token in tokens if token.lemma_.lower() in modais_lista])
    
    #43. singular or mass common noun #--
    def n_singular_or_massCommun_noun(self):
        nomesProprios = self.nomes_proprios()

        tokensPos = self.tokenizado_pos()

        count = 0

        for token, tag in tokensPos:
            if tag == 'NOUN' and token.lower() not in nomesProprios:
                count += 1

        return count
    
    #44. plural common noun #--
    def n_pluralCommonNoun(self):

        tokens = Extrator.pln(self.texto)

        nomesProprios = self.nomes_proprios()

        count = 0

        for token in tokens:
            if token.pos_ == 'NOUN' and 'Plur' in str(token.morph) and token.text not in nomesProprios:
                count += 1
        
        return count

    #45. singular proper noun #--
    def n_singularProperNoun(self):
        tokens = Extrator.pln(self.texto)

        nomesProprios = self.nomes_proprios()

        count = 0
        for token in tokens:
            if token.text in nomesProprios and 'Plur' not in str(token.morph):
                count += 1

        return count
    
    #46. plural proper noun #--
    def n_pluralProperNoun(self):
        tokens = Extrator.pln(self.texto)

        nomesProprios = self.nomes_proprios()

        count = 0
        for token in tokens:
            if token.text in nomesProprios and 'Plur' in str(token.morph):
                count += 1

        return count
    
    #47. preposition #--
    def n_preposition(self):
        return self.count_of_tag("ADP")
    
    #48. participle #--
    def n_participle(self):

        tokens = Extrator.pln(self.texto)

        count = 0
        for token in tokens:
            if token.pos_ == 'VERB' and 'VerbForm=Part' in str(token.morph):
                count += 1

        return count
    

    #49. predeterminer #--
    def n_predeterminer(self):
        tokens = self.tokenizado_pos()

        count = 0
        tagAnterior = None

        for _, tag in tokens:

            if(tag == 'DET') and (tagAnterior == 'DET'):
                count += 1

            tagAnterior = tag  

        return count
    
    #50. genitive marker #--
    def n_genitiveMarker(self):
        tokens = Extrator.pln(self.texto)

        genitives = ["de", "do", "da", "dos", "das"]

        count = 0
        for token in tokens:
            if token.dep_ == 'case' and token.text.lower() in genitives:
                count += 1
        
        return count
    
    #51. personal pronoun
    def n_personalPronoun(self): #--
        return self.count_of_tag("PRON")
    
    #52. possessive pronoun
    def n_possessivePronoun(self): #--
        pronomesPossesivos = ["meu", "minha", "meus", "minhas", "teu", "tua", "teus", "tuas",
        "seu", "sua", "seus", "suas", "nosso", "nossa", "nossos", "nossas",
            "vosso", "vossa", "vossos", "vossas"]
        
        tokens = self.tokenizado(exclui_especiais=True, lower=True)

        count = 0

        for token in tokens:
            if token in pronomesPossesivos:
                count += 1

        return count

    #53. adverb #--
    def n_adverb(self):
        return self.count_of_tag("ADV")
    
    #54. comparative adverb #--
    def n_comparativeAdverb(self):
        termosRegulares = ['mais', 'menos']
        termosIrregulares = ['mais', 'menos', 'melhor', 'pior']

        tokensPos = self.tokenizado_pos()

        tokenAnterior = None
        count = 0

        for token, tag in tokensPos:

            if tag == 'ADV' and tokenAnterior in termosRegulares:
                count += 1
                continue
            elif tag == 'ADV' and token.lower() in termosIrregulares:
                count+=1
            
            tokenAnterior = token.lower()

        return count
    

    #55. superlative adverb
    def n_superlativeAdverbs(self): #--
        sufixos = ['íssimo', 'íssima', 'íssimos', 'íssimas', 
            'érrimo', 'érrima', 'érrimos', 'érrimas',
            'ílimo', 'ílima', 'ílimo']

        tokens = self.tokenizado_pos()

        count = 0

        for token, tag in tokens:
            if(tag == "ADV") and (token.lower() in sufixos):
                count += 1 

        return count

    #56. particle, “to” as preposition or infinitive marker
    def n_preposition_or_infinitive(self): #--
        preposicoes = ["para", "a", "até", "na", "no"]

        tokens = Extrator.pln(self.texto)
        count = 0

        for token in tokens:

            if('VerbForm=Inf' in token.morph):
                count += 1
                continue

            if(token.pos_ == 'ADP') and (token.text.lower() in preposicoes):
                count += 1


        return count
            
    #57. verb - base form #--
    def n_verb_baseForm(self):
        tokens = Extrator.pln(self.texto)
        count = 0

        for token in tokens:

            if('VerbForm=Inf' in token.morph):
                count += 1


        return count

    #58. verb - past tense #--
    def n_verb_pastTense(self):
        tokens = Extrator.pln(self.texto)
        count = 0

        pos_verbs = ['VERB', 'AUX']

        for token in tokens:

            if (token.pos_ in pos_verbs) and ('Tense=Past' in token.morph):
                count += 1


        return count

    #59. verb - gerund/present participle 
    def n_verb_gerund(self): #--
        tokens = Extrator.pln(self.texto)
        count = 0

        pos_verbs = ['VERB', 'AUX']

        for token in tokens:

            if (token.pos_ in pos_verbs) and ('VerbForm=Ger' in token.morph):
                count += 1
                
        return count

    #60. verb - past participle #--
    def n_verb_pastParticiple(self):
        tokens = Extrator.pln(self.texto)
        count = 0

        pos_verbs = ['VERB', 'AUX']

        for token in tokens:

            if (token.pos_ in pos_verbs) and ('VerbForm=Part' in token.morph):
                count += 1


        return count

    #61. verb - 3rd person sing. present #--
    def n_verb_thirdPersonSingPresent(self):
        tokens = Extrator.pln(self.texto)
        count = 0

        pos_verbs = ['VERB', 'AUX']

        for token in tokens:

            if (token.pos_ in pos_verbs) and ('Number=Sing' in token.morph) and ('Person=3' in token.morph) and ('Tense=Pres' in token.morph):
                count += 1

        return count
    
    #62. wh-determiner #--
    def n_whDeterminer(self):
        tokens = Extrator.pln(self.texto)
        count = 0

        whDeterminers = ["que", "qual", "quais"]

        for token in tokens:

            if token.pos_ == 'DET' and token.text.lower() in whDeterminers:
                count += 1

        return count

    #63. wh-pronoun #--
    def n_whPronoun(self):
        tokens = self.tokenizado(lower=True)
        count = 0

        whPronouns = ['quem', 'que', 'qual', 'quais']

        for token in tokens:
            if token in whPronouns:
                count += 1

        return count
    
    #64. wh-adverb #--
    def n_whAdverb(self):
        whAdverbs = ["quando", "onde", "aonde", "donde", "porque", "como", "quão"]

        tokens = self.tokenizado(lower=True)
        count = 0
        for i, token in enumerate(tokens):

            if token in whAdverbs:
                count += 1
            elif i != 0 and token == 'que' and tokens[i-1] == 'por':
                count += 1 

        return count