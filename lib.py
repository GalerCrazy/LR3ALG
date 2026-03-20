import numpy as np

def normalize(matrix):
    # Нормализация по столбцам, где axis задаёт ориентировку по столбцам
    col_sums = matrix.sum(axis=0)
    norm_matrix = matrix / col_sums
    # Вектор приоритетов – среднее по строкам. Аксиз соотв.
    priorities = norm_matrix.mean(axis=1)
    return priorities

# Оказалась не нужна
# def NormAltMatrixConstruction(array):
#     ResultMatrix = np.zeros((6,3))
#     for i in range(6):
#         temparray = [array[i][0][-1],array[i][1][-1],array[i][2][-1]]
#         ResultMatrix[i] = temparray
#     return ResultMatrix