"""
Coletor e Simulador de Dados do IPCA.
Autor: Luiz Tiago Wilcke
"""

import numpy as np
import pandas as pd
from utils.logger import configurar_logger

logger = configurar_logger(__name__)

class ColetorIPCA:
    def __init__(self, seed=42):
        self.seed = seed
        np.random.seed(seed)
        
    def gerar_serie_simulada(self, n_anos=20):
        """
        Gera uma série temporal simulada do IPCA com características realistas:
        - Sazonalidade
        - Tendência estocástica
        - Choques inflacionários (jumps)
        """
        logger.info(f"Iniciando simulação de IPCA para {n_anos} anos.")
        
        n_meses = n_anos * 12
        datas = pd.date_range(start='2000-01-01', periods=n_meses, freq='M')
        
        # Componente de Tendência (Random Walk com Drift)
        drift = 0.005 # 0.5% ao mês média base
        volatilidade = 0.002
        tendencia = np.cumsum(np.random.normal(drift, volatilidade, n_meses))
        
        # Componente Sazonal (Inflação mais alta no fim/começo de ano)
        sazonalidade = 0.001 * np.sin(2 * np.pi * np.arange(n_meses) / 12)
        
        # Choques (Jumps) - Poisson Process
        lambda_poisson = 0.05 # Probabilidade de choque
        jumps = np.random.poisson(lambda_poisson, n_meses) * np.random.normal(0.01, 0.005, n_meses)
        
        # Série Final
        ipca = tendencia + sazonalidade + jumps
        
        # Garantir que não seja negativo (deflação rara mas possível, vamos limitar a -1%)
        ipca = np.maximum(ipca, -0.01)
        
        df = pd.DataFrame({'Data': datas, 'IPCA': ipca})
        df.set_index('Data', inplace=True)
        
        logger.info("Simulação de IPCA concluída com sucesso.")
        return df
