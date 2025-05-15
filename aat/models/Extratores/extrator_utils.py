from .AutoCorrelacao import AutoCorrelacao
from .Coerencia import Coerencia
from .DadosEspaciais import DadosEspaciais
from .DiversidadeLexica import DiversidadeLexica
from .Gramatica import Gramatica
from .Leiturabilidade import Leiturabilidade
from .Mecanica import Mecanica
from .PosTags import PosTags
from .SofisticacaoLexica import SofisticacaoLexica
from ..enums.TipoModelo import TipoModelo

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
