#import joblib

#modelo = joblib.load("modelos_am/kaggle/geral.pkl")

from Extratores.AutoCorrelacao import AutoCorrelacao
from Extratores.Coerencia import Coerencia
from Extratores.DadosEspaciais import DadosEspaciais
from Extratores.DiversidadeLexica import DiversidadeLexica
from Extratores.Gramatica import Gramatica
from Extratores.Leiturabilidade import Leiturabilidade
from Extratores.Mecanica import Mecanica
from Extratores.PosTags import PosTags
from Extratores.SofisticacaoLexica import SofisticacaoLexica


def extrair_geral(texto):

    autocorrelacao = AutoCorrelacao(texto)
    coerencia = Coerencia(texto)
    dados_espaciais = DadosEspaciais(texto)
    diversidade = DiversidadeLexica(texto)
    gramatica = Gramatica(texto)
    leiturabilidade = Leiturabilidade(texto)
    mecanica = Mecanica(texto)
    pos_tags = PosTags(texto)
    autocorrelacao = SofisticacaoLexica(texto)

    
    return (autocorrelacao.extrair() +  
            coerencia.extrair() + 
            dados_espaciais.extrair() + 
            diversidade.extrair() + 
            gramatica.extrair() + 
            leiturabilidade.extrair() + 
            mecanica.extrair() + 
            pos_tags.extrair() + 
            autocorrelacao.extrair())


txt = '''As minhas tintas
era Uma vez umas Menina Que gostaVa Muito de Pintar e desenhar.
fui Para a escola e não leVei as minhas tintas coloridas Por Quê
hoje Não era Artes. Então Não levei as minhas tintas deixei elas
guardada na Minha gaveta. Mais QUando eU voltei... me assUstei,
as Minhas tintas  tudo no chão e eU disse ”meu deUs!!!” Que é
Isso No chão? e agora? eU só tenho essas tintas e
amanhã é artes. eu tive Que ir comprar Mais tintas coloridas
No Mercado bom ai... eu fui  No mercado comPrar Mais...
Cheguei e Perguntei: (tem tinta colorida?) e a moça Disse. Que
não havia tintas coloridas! Eu falei e agora!? Amanhã Nos 
vamos Usar tinta . EnQuanto isso, Mamãe Chegou em casa
e disse o Que é isso No chão? Eu disse, Mãe! Foi a clara Que
fez isso. Por Quê você fez isso clara. me diga Por Quê Que
sua babá Não limPou? Ela disse, ela não viu ainda. então 
a mamãe disse:(Não ela nem ligou de vim aqUi no Quarto?)
A Clara disse: eu Queria muito Umas tintas Para desenhar
tenho Que ir comprar Minhas tintas Mamãe. A mamãe
Me disse PoraVê você não foi comPrar? eU disse  sim
Mais Não tinha então eU fUi mais a mamãe no Shoping e
Comprei la. Eu fiQUei Muito feliz Por comprar as
Minhas tintas coloridas, Então a mamãe disse a Clara então
Né Clara você Não Pode ta derramando, gastando, Pintando
as coisas, Por Quê não Pode ta gastando Nada. Isso é muito
errado ta gastando as coisas. No oUtro dia a mamãe foi
e disse ah tive uma idéia e VoU compra umas tintas Para
á Clara usar Para Pintar A mamãe comprou
e deU a Clara ficou muito feliz e ela gostou
Muito.'''

print(extrair_geral(txt))

