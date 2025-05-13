from models.Extratores.AutoCorrelacao import AutoCorrelacao
from models.Extratores.Coerencia import Coerencia
from models.Extratores.DadosEspaciais import DadosEspaciais
from models.Extratores.DiversidadeLexica import DiversidadeLexica
from models.Extratores.Gramatica import Gramatica
from models.Extratores.Leiturabilidade import Leiturabilidade
from models.Extratores.Mecanica import Mecanica
from models.Extratores.PosTags import PosTags
from models.Extratores.SofisticacaoLexica import SofisticacaoLexica
from models.TipoModelo import TipoModelo

def instancia_extrator(tipo_modelo, texto):

    mapa_modelos = {TipoModelo.AUTOCORRELACAO : AutoCorrelacao, 
                    TipoModelo.COERENCIA : Coerencia, 
                    TipoModelo.DADOS_ESPACIAIS : DadosEspaciais, 
                    TipoModelo.DIVERSIDADE_LEXICA: DiversidadeLexica,
                    TipoModelo.GRAMATICA: Gramatica, 
                    TipoModelo.LEITURABILIDADE: Leiturabilidade, 
                    TipoModelo.MECANICA: Mecanica, 
                    TipoModelo.POS_TAGS: PosTags, 
                    TipoModelo.SOFISTICACAO_LEXICA: SofisticacaoLexica}
    
    return mapa_modelos[tipo_modelo](texto)

def extrair_geral(texto):

    autocorrelacao = AutoCorrelacao(texto)
    coerencia = Coerencia(texto)
    dados_espaciais = DadosEspaciais(texto)
    diversidade = DiversidadeLexica(texto)
    gramatica = Gramatica(texto)
    leiturabilidade = Leiturabilidade(texto)
    mecanica = Mecanica(texto)
    pos_tags = PosTags(texto)
    sofisticacao = SofisticacaoLexica(texto)


    return (autocorrelacao.extrair() +  
            coerencia.extrair() + 
            dados_espaciais.extrair() + 
            diversidade.extrair() + 
            gramatica.extrair() + 
            leiturabilidade.extrair() + 
            mecanica.extrair() + 
            pos_tags.extrair() +
            sofisticacao.extrair())
