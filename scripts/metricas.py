import numpy as np

def calcular_eficiencia(
    dbo_entrada,
    dbo_salida
):
    eficiencia = (
        (dbo_entrada - dbo_salida)
        / dbo_entrada
    ) * 100

    return np.round(eficiencia, 2)