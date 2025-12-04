"""
Otimizador de Parâmetros via Algoritmos Genéticos.
Autor: Luiz Tiago Wilcke
"""

import numpy as np
from modelo.stheml_core import STHEML
from sklearn.metrics import mean_squared_error
from utils.logger import configurar_logger

logger = configurar_logger(__name__)

class OtimizadorGenetico:
    def __init__(self, populacao_size=20, geracoes=10):
        self.pop_size = populacao_size
        self.geracoes = geracoes
        
    def otimizar(self, X_train, y_train, X_val, y_val):
        """
        Encontra o melhor 'd' (parâmetro de memória longa) usando Algoritmo Genético.
        """
        logger.info("Iniciando otimização genética de hiperparâmetros.")
        
        # População inicial: valores de d entre 0 e 1
        populacao = np.random.uniform(0, 1, self.pop_size)
        melhor_score = float('inf')
        melhor_d = None
        
        for g in range(self.geracoes):
            scores = []
            for d in populacao:
                modelo = STHEML(d=d)
                modelo.fit(X_train, y_train)
                pred = modelo.predict(X_val)
                # Comparar predição fracionária com y_val diferenciado fracionariamente com o mesmo d
                # (Isso é uma simplificação para validar o fit interno)
                # O ideal seria inverter a série, mas para otimizar o 'd' que torna os resíduos mais previsíveis pela NN:
                score = mean_squared_error(y_val[:len(pred)], pred) # Simplificado
                scores.append(score)
                
            scores = np.array(scores)
            min_idx = np.argmin(scores)
            
            if scores[min_idx] < melhor_score:
                melhor_score = scores[min_idx]
                melhor_d = populacao[min_idx]
                logger.info(f"Geração {g}: Novo melhor d={melhor_d:.4f} (MSE={melhor_score:.6f})")
                
            # Seleção e Crossover (Simplificado)
            # Mantém os top 50%
            sorted_idx = np.argsort(scores)
            top_pop = populacao[sorted_idx[:self.pop_size//2]]
            
            # Mutação
            nova_pop = []
            for _ in range(self.pop_size):
                pai = np.random.choice(top_pop)
                mutacao = np.random.normal(0, 0.05)
                filho = np.clip(pai + mutacao, 0, 1)
                nova_pop.append(filho)
                
            populacao = np.array(nova_pop)
            
        return melhor_d
