"""
Coletor e Simulador de Dados de Câmbio (USD/BRL).
Autor: Luiz Tiago Wilcke
"""

import numpy as np
import pandas as pd
from utils.logger import configurar_logger

logger = configurar_logger(__name__)

class ColetorCambio:
    def __init__(self, seed=43):
        self.seed = seed
        np.random.seed(seed)
        
    def gerar_serie_simulada(self, n_anos=20):
        """
        Gera uma série simulada de Câmbio usando Movimento Browniano Geométrico.
        dS_t = mu * S_t * dt + sigma * S_t * dW_t
        """
        logger.info("Gerando série simulada de Câmbio (USD/BRL).")
        
        n_meses = n_anos * 12
        datas = pd.date_range(start='2000-01-01', periods=n_meses, freq='M')
        
        dt = 1/12
        mu = 0.05 # Tendência de desvalorização anual do Real
        sigma = 0.15 # Volatilidade anual
        
        S0 = 2.0 # Preço inicial em 2000
        
        cambio = np.zeros(n_meses)
        cambio[0] = S0
        
        for t in range(1, n_meses):
            dW = np.random.normal(0, np.sqrt(dt))
            dS = mu * cambio[t-1] * dt + sigma * cambio[t-1] * dW
            cambio[t] = cambio[t-1] + dS
            
        df = pd.DataFrame({'Data': datas, 'USD_BRL': cambio})
        df.set_index('Data', inplace=True)
        
        logger.info("Série de Câmbio gerada.")
        return df
