"""
Testes de Raiz Unitária e Estacionariedade.
Autor: Luiz Tiago Wilcke
"""

import pandas as pd
from statsmodels.tsa.stattools import adfuller, kpss

def teste_adf(serie):
    """
    Augmented Dickey-Fuller Test.
    H0: A série tem raiz unitária (não estacionária).
    """
    result = adfuller(serie.dropna())
    return {
        'ADF Statistic': result[0],
        'p-value': result[1],
        'Critical Values': result[4],
        'Is Stationary (5%)': result[1] < 0.05
    }

def teste_kpss(serie):
    """
    Kwiatkowski-Phillips-Schmidt-Shin Test.
    H0: A série é estacionária.
    """
    # Usar 'c' para stationarity around a constant (default)
    result = kpss(serie.dropna(), regression='c', nlags="auto")
    return {
        'KPSS Statistic': result[0],
        'p-value': result[1],
        'Critical Values': result[3],
        'Is Stationary (5%)': result[1] > 0.05
    }
