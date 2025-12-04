"""
Módulo de Visualização 3D de Volatilidade.
Autor: Luiz Tiago Wilcke
"""

import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import numpy as np
from config import PLOT_STYLE

def plotar_superficie_volatilidade(x, y, z, titulo="Superfície de Volatilidade"):
    """
    Plota uma superfície 3D.
    """
    plt.style.use(PLOT_STYLE)
    fig = plt.figure(figsize=(10, 8))
    ax = fig.add_subplot(111, projection='3d')
    
    # Cria meshgrid se necessário, aqui assumindo x, y, z prontos ou scatter
    surf = ax.plot_trisurf(x, y, z, cmap='viridis', linewidth=0.2)
    
    ax.set_title(titulo)
    ax.set_xlabel('Tempo')
    ax.set_ylabel('Lag')
    ax.set_zlabel('Volatilidade')
    
    fig.colorbar(surf, ax=ax, shrink=0.5, aspect=5)
    
    return fig
