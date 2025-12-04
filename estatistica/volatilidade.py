"""
Modelagem de Volatilidade (GARCH).
Autor: Luiz Tiago Wilcke
"""

import numpy as np
# Em um ambiente real, usariamos 'arch' package.
# Aqui vamos implementar um GARCH(1,1) simples manualmente para evitar dependências externas complexas
# ou usar uma aproximação EWMA se necessário.

class GARCH_Simples:
    def __init__(self, omega=0.00001, alpha=0.1, beta=0.8):
        self.omega = omega
        self.alpha = alpha
        self.beta = beta
        
    def fit_predict(self, retornos):
        """
        Calcula a variância condicional sigma^2_t.
        sigma^2_t = omega + alpha * r_{t-1}^2 + beta * sigma^2_{t-1}
        """
        n = len(retornos)
        sigma2 = np.zeros(n)
        # Inicialização com variância incondicional
        sigma2[0] = np.var(retornos)
        
        for t in range(1, n):
            sigma2[t] = self.omega + self.alpha * retornos[t-1]**2 + self.beta * sigma2[t-1]
            
        return np.sqrt(sigma2) # Retorna volatilidade (desvio padrão)
