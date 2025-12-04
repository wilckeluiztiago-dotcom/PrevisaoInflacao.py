"""
Núcleo do Modelo STHEML (Série Temporal Hiper-Estocástica de Memória Longa).
Autor: Luiz Tiago Wilcke
"""

import numpy as np
import pandas as pd
from sklearn.neural_network import MLPRegressor
from modelo.stheml_math import diferenca_fracionaria, mapa_logistico_acoplado
from utils.logger import configurar_logger

logger = configurar_logger(__name__)

class STHEML:
    def __init__(self, d=0.4, gamma_chaos=0.1, hidden_layers=(50, 25)):
        self.d = d
        self.gamma_chaos = gamma_chaos
        self.nn_model = MLPRegressor(hidden_layer_sizes=hidden_layers, max_iter=500, random_state=42)
        self.is_fitted = False
        self.residuo_std = 0.0
        
    def fit(self, X, y):
        """
        Treina o modelo híbrido.
        1. Aplica diferenciação fracionária em y para remover memória longa.
        2. Treina rede neural nos resíduos.
        """
        logger.info(f"Treinando modelo STHEML com d={self.d:.4f}")
        
        # 1. Diferenciação Fracionária (Remover Memória Longa)
        # Assumindo y como array numpy
        y_frac = diferenca_fracionaria(y, self.d)
        
        # 2. Componente Caótico (Feature Engineering)
        # Adiciona uma feature caótica baseada no último valor
        X_caos = np.array([mapa_logistico_acoplado(val) for val in X[:, -1]]).reshape(-1, 1)
        X_augmented = np.hstack([X, X_caos])
        
        # 3. Treino da Rede Neural (Captura não-linearidades restantes)
        self.nn_model.fit(X_augmented, y_frac)
        
        # Calcular resíduos para estimar volatilidade futura
        y_pred_frac = self.nn_model.predict(X_augmented)
        residuos = y_frac - y_pred_frac
        self.residuo_std = np.std(residuos)
        
        self.is_fitted = True
        logger.info("Modelo treinado com sucesso.")
        
    def predict(self, X, horizon=1):
        """
        Realiza previsões.
        Requer integração fracionária inversa (complexo, aqui simplificado para previsão one-step-ahead no domínio fracionário + integração simples).
        """
        if not self.is_fitted:
            raise Exception("Modelo não treinado.")
            
        # Feature Caótica
        X_caos = np.array([mapa_logistico_acoplado(val) for val in X[:, -1]]).reshape(-1, 1)
        X_augmented = np.hstack([X, X_caos])
        
        # Previsão no domínio fracionário
        pred_frac = self.nn_model.predict(X_augmented)
        
        # Para retornar ao domínio original, precisaríamos da história completa para inverter (1-L)^d.
        # Simplificação: Retornamos a previsão fracionária + último valor (como se fosse d=1 localmente para curto prazo)
        # Em uma implementação completa, faríamos a expansão binomial inversa.
        
        return pred_frac # Retornando o componente fracionário por enquanto para análise
