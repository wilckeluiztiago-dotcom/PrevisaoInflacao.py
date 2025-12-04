"""
Biblioteca Matemática para o Modelo STHEML.
Implementa funções de cálculo fracionário e dinâmica caótica.
Autor: Luiz Tiago Wilcke
"""

import numpy as np
from scipy.special import gamma

def diferenca_fracionaria(serie, d, threshold=1e-5):
    """
    Aplica o operador de diferença fracionária (1-L)^d em uma série temporal.
    
    A expansão binomial é dada por:
    (1-L)^d = sum_{k=0}^{inf} pi_k * L^k
    
    Onde pi_k = pi_{k-1} * (k - 1 - d) / k
    """
    n = len(serie)
    pesos = [1.0]
    k = 1
    
    # Calcular pesos até que fiquem insignificantes
    while True:
        w = -pesos[-1] * (d - k + 1) / k
        if abs(w) < threshold and k > 100:
            break
        pesos.append(w)
        k += 1
        
    pesos = np.array(pesos)
    nova_serie = np.zeros(n)
    
    # Convolução
    for i in range(n):
        # Janela de dados disponíveis
        window_size = min(i + 1, len(pesos))
        nova_serie[i] = np.dot(pesos[:window_size], serie[i::-1][:window_size])
        
    return nova_serie

def mapa_logistico_acoplado(x, r=3.99, epsilon=0.1):
    """
    Mapa Logístico Acoplado (Coupled Map Lattice).
    x_{n+1} = (1-epsilon) * f(x_n) + epsilon * f(x_{vizinho})
    
    Aqui simplificado para um mapa logístico com ruído para injetar caos.
    """
    f_x = r * x * (1 - x)
    return f_x

def heston_volatility(v_prev, kappa, theta, xi, dt, dW):
    """
    Processo de Volatilidade Estocástica de Heston (Discretizado).
    dv_t = kappa * (theta - v_t) * dt + xi * sqrt(v_t) * dW_t
    """
    # Garantir positividade (Full Truncation Scheme)
    v_curr = v_prev + kappa * (theta - max(0, v_prev)) * dt + xi * np.sqrt(max(0, v_prev)) * dW
    return max(0, v_curr)
