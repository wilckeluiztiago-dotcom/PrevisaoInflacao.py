"""
Processador de Dados e Pipeline de Engenharia de Features.
Autor: Luiz Tiago Wilcke
"""

import pandas as pd
from utils.logger import configurar_logger

logger = configurar_logger(__name__)

class ProcessadorDados:
    def __init__(self):
        pass
        
    def consolidar_dados(self, df_ipca, df_cambio, df_juros):
        """
        Une os dataframes em um único dataset.
        """
        logger.info("Consolidando datasets.")
        df_final = pd.concat([df_ipca, df_cambio, df_juros], axis=1)
        df_final.dropna(inplace=True)
        return df_final
    
    def criar_features_lag(self, df, lags=[1, 3, 6, 12]):
        """
        Cria variáveis defasadas (lags) para séries temporais.
        """
        logger.info(f"Criando features de lag: {lags}")
        df_lags = df.copy()
        for col in df.columns:
            for lag in lags:
                df_lags[f'{col}_lag_{lag}'] = df[col].shift(lag)
        
        df_lags.dropna(inplace=True)
        return df_lags
    
    def normalizar(self, df):
        """
        Normalização Z-Score.
        """
        return (df - df.mean()) / df.std()
