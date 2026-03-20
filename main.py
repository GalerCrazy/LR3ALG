import numpy as np
from lib import *
from Class import MAI

#альтернативы
alternatives = ["МАИ", "ВШЭ", "ТПУ"]
alternatives_len= len(alternatives)
#критерии
criteria = ["Академическая репутация", "Сложность обучения", "Общежитие", "Внеучебная активность", "Связи с предприятиями", "Стоимость обучения"]
criteria_len = len(criteria)
#Матрица критериев

C = np.array([
             [1,     7,     1/5,   1/9,   1,     3], #Академическая репутация
             [1/7,   1,     1/7,   3,     1/9,   5], #Сложность обучения
             [5,     7,     1,     9,     1,     5], #Общежитие
             [9,     1/3,   1/9,   1,     1/7,   1/3], #Внеучебная активность
             [1,     9,     1,     7,     1,     3], #Связи с предприятиями
             [1/3,   1/5,   1/5,   3,     1/3,   1]]) #Стоимость обучения

C = np.transpose(C) #Перепутал

#Матрицы критериев альтернатив

Reputation = np.array([[1,3,1],
                       [1/3,1,1/7],
                       [1,7,1]])

Difficult = np.array([  [1,7,1],
                        [1/7,1,1/3],
                        [1,1/3,1]])

Dormitory = np.array([  [1,1/5,5],
                        [5,1,9],
                        [1/5,1/9,1]])

Activity = np.array([[1,5,7],
                    [1/5,1,3],
                    [1/7,1/3,1]])

Connections = np.array([[1,1/3,7],
                        [3,1,9],
                        [7,1/9,1]])

Cost = np.array([[1,5,1/5],
                [1/5,1,1/9],
                [5,9,1]])

#Реализация нормализации (пункт 6)
Criterias = [Reputation, Difficult, Dormitory, Activity, Connections, Cost]
# Начало теста класса
a = MAI(Criterias,C)
a.make_decision()
# Конец теста класса
Criterias = [normalize(x) for x in Criterias]
NormC = normalize(C)
# Составление матрицы альтернатив (пункт 7)
Criterias = np.array(Criterias)
# Находим решение (пункт 8)
print(NormC @ Criterias)