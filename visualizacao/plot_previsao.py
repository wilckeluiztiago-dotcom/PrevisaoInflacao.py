"""
Módulo de Plotagem de Previsões (Fan Charts).
Autor: Luiz Tiago Wilcke
"""

import matplotlib.pyplot as plt
import numpy as np
from config import PLOT_STYLE

def plotar_fan_chart(historico, previsao, intervalo_confianca, titulo="Previsão com Incerteza"):
    """
    Cria um Fan Chart mostrando a previsão central e faixas de incerteza.
    """
    plt.style.use(PLOT_STYLE)
    fig, ax = plt.subplots(figsize=(12, 6))
    
    # Histórico
    ax.plot(historico.index, historico.values, color='white', label='Histórico')
    
    # Previsão
    datas_futuras = previsao.index
    ax.plot(datas_futuras, previsao.values, color='cyan', label='Previsão Central', linestyle='--')
    
    # Fan (Intervalos de Confiança)
    # Assumindo intervalo_confianca como uma lista de tuplas [(lower95, upper95), (lower50, upper50)]
    # Ou simples desvio padrão
    std = intervalo_confianca
    
    ax.fill_between(datas_futuras, previsao.values - 1.96*std, previsao.values + 1.96*std, color='cyan', alpha=0.1, label='95% IC')
    ax.fill_between(datas_futuras, previsao.values - 1.0*std, previsao.values + 1.0*std, color='cyan', alpha=0.2, label='68% IC')
    
    ax.set_title(titulo)
    ax.legend()
    ax.grid(True, alpha=0.3)
    
    return fig
