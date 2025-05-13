from models.Extratores.Extrator import Extrator
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from scipy.spatial.distance import pdist, squareform
from models.Extratores.Coerencia import Coerencia

class DadosEspaciais(Extrator):

    def __init__(self, texto):
        super().__init__(texto)
        self.conteudo = Coerencia(texto)

    def extrair(self):
        return [
                self.averageEuclideanDistance_betweenCentroidAndEachPoint(),

                self.minimalEuclideanDistance_betweenCentroidAndEachPoint(),
                self.maximalEuclideanDistance_betweenCentroidAndEachPoint(),
                self.coefficientEuclideanDistance_betweenCentroidAndEachPoint(),

                self.standard_distance(),
                self.relative_distance(),
                self.determinant_distance_matrix()

        ]
    
    def centroid_index(self):
        janelas = self.janelas_deslizantes()
        indice_centroid = int(len(janelas) / 2)

        if(len(janelas) % 2 != 0):
            indice_centroid += 1

        return indice_centroid

        
    def distanceBetween_eachPoint_andCentroid (self, tipo_distancia="euclid"):
        
        janelas = self.janelas_deslizantes()
        indexCentroid = self.centroid_index()

        centroid = janelas[indexCentroid]
        

        distancias = []
        
        for i, janela in enumerate(janelas):

            if i == indexCentroid:
                continue

            distancia = self.conteudo.distancia_euclid(centroid, janela)
            if(not distancia):
                distancia = 0

            distancias.append(distancia)


        return distancias
    
    #81. average Euclidean distance between the centroid and each point
    def averageEuclideanDistance_betweenCentroidAndEachPoint(self):
        distancias_anyPoint_centroid = self.distanceBetween_eachPoint_andCentroid()
        return sum(distancias_anyPoint_centroid)/len(distancias_anyPoint_centroid)

    
    #82. Minimal and maximal Euclidean distance between the centroid and each point and their coefficient
    def minimalEuclideanDistance_betweenCentroidAndEachPoint(self):
        distancias = self.distanceBetween_eachPoint_andCentroid()
        return min(distancias)    
    
    #82. Minimal and maximal Euclidean distance between the centroid and each point and their coefficient
    def maximalEuclideanDistance_betweenCentroidAndEachPoint(self):
        distancias = self.distanceBetween_eachPoint_andCentroid()
        return max(distancias)  
    
    #82. Minimal and maximal Euclidean distance between the centroid and each point and their coefficient
    def coefficientEuclideanDistance_betweenCentroidAndEachPoint(self):
        min = self.minimalEuclideanDistance_betweenCentroidAndEachPoint()
        max = self.maximalEuclideanDistance_betweenCentroidAndEachPoint()

        if(not min):
           return 0

        return max/min
    
    #83. standard distance
    def standard_distance(self):
        janelas = self.janelas_deslizantes()
        N = len(janelas)
        
        vetorizador = TfidfVectorizer()
        matriz = vetorizador.fit_transform(janelas).toarray() 

        centroide = np.mean(matriz, axis=0)                    
        distancias = np.linalg.norm(matriz - centroide, axis=1)  
        sd = np.sqrt(np.sum(distancias ** 2) / N)

        return sd
    
    #84. relative distance
    def relative_distance(self):
        dMax = self.maximalEuclideanDistance_betweenCentroidAndEachPoint()
        sd = self.standard_distance()

        return sd/dMax; 


    #85. the determinant of the distance matrix.
    def determinant_distance_matrix(self):
        janelas = self.janelas_deslizantes()
        vetorizador = TfidfVectorizer()
        matriz = vetorizador.fit_transform(janelas).toarray()

        dist_matrix = squareform(pdist(matriz, metric='euclidean'))

        det = np.abs(np.linalg.det(dist_matrix))

        return det   