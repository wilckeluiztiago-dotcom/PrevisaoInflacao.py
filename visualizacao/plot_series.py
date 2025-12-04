"""
Módulo de Plotagem de Séries Temporais.
Autor: Luiz Tiago Wilcke
"""

import matplotlib.pyplot as plt
import pandas as pd
from config import PLOT_STYLE

def plotar_series_multiplas(df, colunas, titulo="Séries Temporais"):
    """
    Plota múltiplas séries temporais em um único gráfico.
    """
    plt.style.use(PLOT_STYLE)
    fig, ax = plt.subplots(figsize=(12, 6))
    
    for col in colunas:
        ax.plot(df.index, df[col], label=col)
        
    ax.set_title(titulo)
    ax.legend()
    ax.grid(True, alpha=0.3)
    
    return fig
