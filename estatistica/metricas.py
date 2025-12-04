"""
Módulo de Métricas de Avaliação de Alta Precisão.
Autor: Luiz Tiago Wilcke
"""

import numpy as np
from sklearn.metrics import mean_squared_error, mean_absolute_error

def calcular_metricas(y_true, y_pred):
    """
    Calcula métricas de erro com alta precisão.
    Retorna um dicionário.
    """
    rmse = np.sqrt(mean_squared_error(y_true, y_pred))
    mae = mean_absolute_error(y_true, y_pred)
    
    # MAPE (Mean Absolute Percentage Error)
    # Evitar divisão por zero
    mask = y_true != 0
    mape = np.mean(np.abs((y_true[mask] - y_pred[mask]) / y_true[mask]))
    
    # Theil's U Statistic (U2)
    # Mede a qualidade em relação a um modelo Naive (Random Walk)
    # U < 1: Melhor que Naive
    numerator = np.sqrt(np.mean((y_true - y_pred)**2))
    denominator = np.sqrt(np.mean(y_true**2)) + np.sqrt(np.mean(y_pred**2))
    theil_u = numerator / denominator
    
    return {
        'RMSE': rmse,
        'MAE': mae,
        'MAPE': mape,
        'Theil_U': theil_u
    }
