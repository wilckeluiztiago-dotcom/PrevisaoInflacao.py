"""
Configurações Globais do Sistema de Previsão de Inflação Brasil (SPIB).
Autor: Luiz Tiago Wilcke
"""

import os

# Caminhos do Projeto
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, 'dados')
OUTPUT_DIR = os.path.join(BASE_DIR, 'saidas')
LOG_DIR = os.path.join(BASE_DIR, 'logs')

# Criar diretórios se não existirem
for d in [DATA_DIR, OUTPUT_DIR, LOG_DIR]:
    os.makedirs(d, exist_ok=True)

# Parâmetros do Modelo STHEML
STHEML_CONFIG = {
    'memoria_longa_d_range': (0.0, 0.5), # Intervalo para o parâmetro d (memória longa)
    'caos_gamma_range': (0.0, 1.0),      # Intensidade do componente caótico
    'volatilidade_sigma_base': 0.05,     # Volatilidade base
    'rede_neural_camadas': [64, 32, 16], # Arquitetura da rede residual
    'otimizacao_populacao': 100,         # Tamanho da população do algoritmo genético
    'otimizacao_geracoes': 50            # Número de gerações
}

# Parâmetros de Simulação de Dados (para testes)
SIMULACAO_CONFIG = {
    'anos': 20,
    'frequencia': 'M', # Mensal
    'seed': 42
}

# Configurações de Visualização
PLOT_STYLE = 'dark_background'
FIGURE_SIZE = (12, 8)
DPI = 100

# Precisão Numérica
PRECISAO_DECIMAIS = 5
