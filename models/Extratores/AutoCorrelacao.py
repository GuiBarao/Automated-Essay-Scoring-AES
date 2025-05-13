from models.Extratores.Extrator import Extrator
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer


class AutoCorrelacao(Extrator):

    def extrair(self):
        return [
            self.morans_I(),
            self.gettis_G(),
            self.gearys_C()
        ]
        
            

    def morans_I (self) :
        janelas = self.janelas_deslizantes()
        vetorizador = TfidfVectorizer()
        matriz = vetorizador.fit_transform(janelas).toarray()
        N, n = matriz.shape
        centroide = np.mean(matriz, axis=0)

        W = np.zeros((N, N))
        for i in range(N):
            if i > 0: W[i, i-1] = 1
            if i < N - 1: W[i, i+1] = 1
        S = np.sum(W)

        numerador_total = 0
        for k in range(n):
            Dk = matriz[:, k]
            Dk_c = centroide[k]

            num_k = np.sum([W[i, j] * (Dk[i] - Dk_c) * (Dk[j] - Dk_c)
                            for i in range(N) for j in range(N)])
            den_k = np.sum((Dk - Dk_c) ** 2)

            if den_k != 0:
                numerador_total += num_k / den_k

            return (N / S) * (1 / n) * numerador_total



    #87. Geary’s C
    def gearys_C(self):
        janelas = self.janelas_deslizantes()
        vetorizador = TfidfVectorizer()
        matriz = vetorizador.fit_transform(janelas).toarray()
        N, n = matriz.shape
        centroide = np.mean(matriz, axis=0)


        W = np.zeros((N, N))
        for i in range(N):
            if i > 0: W[i, i-1] = 1
            if i < N - 1: W[i, i+1] = 1
        S = np.sum(W)

        numerador_total = 0
        for k in range(n):
            Dk = matriz[:, k]
            Dk_c = centroide[k]

            num_k = np.sum([W[i, j] * (Dk[i] - Dk[j]) ** 2
                            for i in range(N) for j in range(N)])
            den_k = np.sum((Dk - Dk_c) ** 2)

            if den_k != 0:
                numerador_total += num_k / den_k

        return ((N - 1) / (2 * S)) * (1 / n) * numerador_total


    #88. Gettis’s G
    def gettis_G(self):
        janelas = self.janelas_deslizantes()
        vetorizador = TfidfVectorizer()
        matriz = vetorizador.fit_transform(janelas).toarray()
        N, n = matriz.shape

       
        W = np.zeros((N, N))
        for i in range(N):
            if i > 0: W[i, i-1] = 1
            if i < N - 1: W[i, i+1] = 1

        soma_G = 0
        for k in range(n):
            Dk = matriz[:, k]
            numerador = np.sum([W[i, j] * Dk[j] for i in range(N) for j in range(N)])
            denominador = np.sum(Dk)

            if denominador != 0:
                soma_G += numerador / denominador

        return soma_G / n