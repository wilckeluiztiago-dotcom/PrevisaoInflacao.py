"""
Coletor e Simulador de Dados da Taxa Selic.
Autor: Luiz Tiago Wilcke
"""

import numpy as np
import pandas as pd
from utils.logger import configurar_logger

logger = configurar_logger(__name__)

class ColetorJuros:
    def __init__(self, seed=44):
        self.seed = seed
        np.random.seed(seed)
        
    def gerar_serie_simulada(self, ipca_series):
        """
        Gera a série da Selic baseada numa Regra de Taylor modificada.
        Selic = r* + IPCA + 0.5(IPCA - Meta) + 0.5(Hiato)
        """
        logger.info("Calculando Taxa Selic simulada via Regra de Taylor.")
        
        n = len(ipca_series)
        datas = ipca_series.index
        ipca_anualizado = ipca_series['IPCA'] * 12 # Simplificação
        
        meta_inflacao = 0.045 # 4.5%
        juro_real_neutro = 0.04 # 4%
        
        # Hiato do produto (simulado como ruído autocorrelacionado)
        hiato = np.zeros(n)
        for t in range(1, n):
            hiato[t] = 0.9 * hiato[t-1] + np.random.normal(0, 0.01)
            
        selic = juro_real_neutro + ipca_anualizado + \
                0.5 * (ipca_anualizado - meta_inflacao) + \
                0.5 * hiato
                
        # Suavização (Banco Central não muda juros bruscamente todo mês)
        selic_suavizada = pd.Series(selic).rolling(window=3).mean().fillna(method='bfill')
        
        df = pd.DataFrame({'Data': datas, 'Selic': selic_suavizada})
        df.set_index('Data', inplace=True)
        
        return df
