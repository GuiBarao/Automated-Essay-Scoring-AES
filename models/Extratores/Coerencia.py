from models.Extratores.Extrator import Extrator
import math
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity, euclidean_distances


class Coerencia(Extrator):
    
    def extrair(self):
        return [
            self.averageDistance_neighboringPoints(tipo_distancia="cos"),
            self.averageDistance_neighboringPoints(tipo_distancia="euclid"),

            self.minDistance_neighboringPoints(tipo_distancia="cos"),
            self.maxDistance_neighboringPoints(tipo_distancia="cos"),
            self.quotientDistance_neighboringPoints(tipo_distancia="cos"),

            self.minDistance_neighboringPoints(tipo_distancia="euclid"),
            self.maxDistance_neighboringPoints(tipo_distancia="euclid"),
            self.quotientDistance_neighboringPoints(tipo_distancia="euclid"),


            self.averageDistance_anyTwoPoints(tipo_distancia="cos"),
            self.averageDistance_anyTwoPoints(tipo_distancia="euclid"),


            self.maxDifference_anyTwoPoints(tipo_distancia="cos"),
            self.maxDifference_anyTwoPoints(tipo_distancia="euclid"),


            self.clarkEvan_distance_nearestNeighbor(tipo_distancia="cos"),
            self.clarkEvan_distance_nearestNeighbor(tipo_distancia="euclid"),

            self.average_distance_nearestNeighbor(tipo_distancia="cos"),
            self.average_distance_nearestNeighbor(tipo_distancia="euclid"),

            self.cumulative_frequency_distribution(tipo_distancia="cos"),
            self.cumulative_frequency_distribution(tipo_distancia="euclid")
        ]


    def similaridade_cosseno(self, texto1, texto2):
        vetorizador = TfidfVectorizer()
        try:
            matriz = vetorizador.fit_transform([texto1,texto2])
        except(ValueError):
            return None
        similaridade = cosine_similarity(matriz[0:1], matriz[1:2])
        return float(similaridade[0][0])

    def distancia_euclid(self, texto1, texto2):
        vetorizador = TfidfVectorizer()
        try:
            matriz = vetorizador.fit_transform([texto1,texto2])
        except(ValueError):
            return None
        distancias = euclidean_distances(matriz[0:1], matriz[1:2])
        return float(distancias[0][0])



    def distancias_pontosVizinhos(self, tipo_distancia = "cos"):
        distancias = []
        janelas = self.janelas_deslizantes()

        for i, janela in enumerate(janelas):

            if(i == 0):
                continue
            
            if(tipo_distancia == "cos"):
                similaridade = self.similaridade_cosseno(janelas[i-1], janela)
                
                if(similaridade): 
                    distancia = 1 - similaridade
                else:
                    distancia = 0

            elif(tipo_distancia == "euclid"):
                distancia = self.distancia_euclid(janelas[i-1], janela)
                if(not distancia): 
                    distancia = 0


            else:
                raise ValueError

            distancias.append(distancia)

        return distancias
    
    #73. average distance between neighboring points, Cos / Euclid
    def averageDistance_neighboringPoints(self, tipo_distancia = "cos"):
        distancias = self.distancias_pontosVizinhos(tipo_distancia= tipo_distancia)
        return sum(distancias)/len(distancias)
    


    #74. minimum and maximum distance between neighboring points and their quotient
    def minDistance_neighboringPoints(self, tipo_distancia = "cos"):
        distancias = self.distancias_pontosVizinhos(tipo_distancia=tipo_distancia)
        return min(distancias)
    
    #74. minimum and maximum distance between neighboring points and their quotient
    def maxDistance_neighboringPoints(self, tipo_distancia = "cos"):
        distancias = self.distancias_pontosVizinhos(tipo_distancia=tipo_distancia)
        return max(distancias)
    
    #74. minimum and maximum distance between neighboring points and their quotient
    def quotientDistance_neighboringPoints(self, tipo_distancia = "cos"):
        menor = self.minDistance_neighboringPoints(tipo_distancia=tipo_distancia)
        maior = self.maxDistance_neighboringPoints(tipo_distancia=tipo_distancia)

        if(menor == 0):
            return 0

        return maior/menor
    


    def distancias_qualquerPontos(self, tipo_distancia = "cos"):

        janelas = self.janelas_deslizantes()

        distancias = []

        for i, janela in enumerate(janelas):

            for j in range(i+1, len(janelas)):

                if(tipo_distancia == "cos"):
                    similaridade = (self.similaridade_cosseno(janela, janelas[j]))
                    if(similaridade): 
                        distancia = 1 - similaridade
                    else:
                        distancia = 0

                elif(tipo_distancia == "euclid"):
                    distancia = self.distancia_euclid(janela, janelas[j])
                    if(not distancia): 
                        distancia = 0
                
                else:
                    raise ValueError
                
                distancias.append(distancia)

        return distancias

    #75. average distance between any two points
    def averageDistance_anyTwoPoints(self, tipo_distancia = "cos"):
        distancias = self.distancias_qualquerPontos(tipo_distancia=tipo_distancia)
        return sum(distancias) / len(distancias)
    
    

    #76. maximum difference between any two points
    def maxDifference_anyTwoPoints(self, tipo_distancia = "cos"):
        distancias = self.distancias_qualquerPontos(tipo_distancia=tipo_distancia)
        return max(distancias)
    

    def distances_nearestNeighbors(self, tipo_distancia = "cos"):

        if tipo_distancia == "cos":
            distancias = self.distancias_pontosVizinhos(tipo_distancia=tipo_distancia)
        elif tipo_distancia == "euclid": 
            distancias = self.distancias_pontosVizinhos(tipo_distancia=tipo_distancia)
        else:
            raise ValueError
        
        distancia_primeiros_vizinhos = distancias[0]
        distancia_ultimos_vizinhos = distancias[-1]

        vizinhos_maisProximos = [distancia_primeiros_vizinhos, distancia_ultimos_vizinhos]

        for i, distancia in enumerate(distancias):
            
            if (i == len(distancias) -1 ):
                continue

            if (distancia < distancias[i+1]):
                vizinhos_maisProximos.append(distancia)
            else:
                vizinhos_maisProximos.append(distancias[i+1])
        
        return vizinhos_maisProximos

         
    #77. Clark and Evan’s distance to the nearest neighbor
    def clarkEvan_distance_nearestNeighbor(self, tipo_distancia = "cos"):
        r = self.distances_nearestNeighbors(tipo_distancia=tipo_distancia)

        N = len(self.janelas_deslizantes())
        
        somatorio = 0
        for i in range(N):
            somatorio += r[i]

        return somatorio / (N / (1 / (2 * math.sqrt(N))))




    #78. average distance to the nearest neighbor
    def average_distance_nearestNeighbor(self, tipo_distancia = "cos"):
        vizinhos_mais_proximos = self.distances_nearestNeighbors(tipo_distancia=tipo_distancia)

        return sum(vizinhos_mais_proximos)/len(vizinhos_mais_proximos)
            

    #79. cumulative frequency distribution
    def cumulative_frequency_distribution(self, tipo_distancia = "cos"):
        distancia_media = self.average_distance_nearestNeighbor(tipo_distancia = tipo_distancia)
        distancias_vizinhos_mais_proximos = self.distances_nearestNeighbors(tipo_distancia = tipo_distancia)

        cont = 0
        
        for distancia in distancias_vizinhos_mais_proximos:

        

            if distancia <= distancia_media:
                
                cont += 1

        return cont / len(distancias_vizinhos_mais_proximos)