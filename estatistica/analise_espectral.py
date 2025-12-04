"""
Análise Espectral e Decomposição de Wavelets.
Autor: Luiz Tiago Wilcke
"""

import numpy as np
import scipy.signal as signal

def analise_fourier(serie):
    """
    Calcula a Densidade Espectral de Potência (PSD) usando o método de Welch.
    """
    freqs, psd = signal.welch(serie.dropna())
    return freqs, psd

def detectar_ciclos_dominantes(freqs, psd, n=3):
    """
    Identifica as N frequências dominantes no espectro.
    """
    indices = np.argsort(psd)[::-1][:n]
    return freqs[indices], psd[indices]
