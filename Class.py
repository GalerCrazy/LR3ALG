from lib import *
import numpy as np

class MAI:
    def __init__(self, Criterias, C):
        self.Criterias = Criterias
        self.C = C

    def make_decision(self):
        #Нормализация критериев
        NormCriterias = [normalize(x) for x in self.Criterias]
        #Нормализация матрицы отношений
        NormC = normalize(self.C)
        NormCriterias = np.array(NormCriterias)
        result = NormC @ NormCriterias #векторное произведение
        print(result)
        return result #Решение