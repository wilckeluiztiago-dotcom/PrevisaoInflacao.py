# Sistema de Previsão de Inflação Brasil (SPIB)

**Autor:** Luiz Tiago Wilcke  
**Versão:** 1.0.0

## Visão Geral

O SPIB é um sistema avançado para previsão da taxa de inflação brasileira (IPCA) utilizando uma nova classe de modelos de séries temporais desenvolvida para este projeto: **Série Temporal Hiper-Estocástica de Memória Longa (STHEML)**.

O sistema integra conceitos de cálculo fracionário, teoria do caos e redes neurais residuais para capturar a dinâmica complexa da economia brasileira.

## O Modelo STHEML

A equação fundamental do modelo é:

$$
y_t = \mu + (1-L)^{-d} \phi(L) \epsilon_t + \gamma f_{caos}(y_{t-1}) + \sigma_t \xi_t + N(x_t)
$$

### Componentes:
1.  **Memória Longa ($(1-L)^{-d}$)**: Captura a persistência inflacionária (inércia) através de diferenciação fracionária, onde $d$ é o expoente de Hurst otimizado geneticamente.
2.  **Dinâmica Hiper-Caótica ($f_{caos}$)**: Um mapa logístico acoplado que modela a sensibilidade às condições iniciais e choques exógenos.
3.  **Volatilidade Estocástica ($\sigma_t$)**: Processo tipo GARCH/Heston para modelar a incerteza variável no tempo.
4.  **Correção Neural ($N(x_t)$)**: Uma rede neural residual (ResNet) que aprende padrões não-lineares residuais não capturados pelos componentes estocásticos.

## Funcionalidades

*   **Simulação de Cenários**: Geração de dados sintéticos realistas para IPCA, Câmbio e Selic.
*   **Otimização Genética**: Calibração automática dos hiperparâmetros do modelo (especialmente o parâmetro $d$ de memória longa).
*   **Análise Estatística**: Testes de Raiz Unitária (ADF, KPSS), Análise Espectral e Métricas de Precisão (RMSE, Theil's U).
*   **Visualização Avançada**: Fan Charts para intervalos de confiança e superfícies de volatilidade 3D.
*   **Relatórios Automáticos**: Geração de relatórios em Markdown com os resultados da análise.

## Estrutura do Projeto

O projeto contém mais de 20 módulos organizados em camadas:

*   `dados/`: Coletores e simuladores de dados macroeconômicos.
*   `modelo/`: Núcleo matemático do STHEML e otimizador genético.
*   `estatistica/`: Testes e métricas de alta precisão.
*   `visualizacao/`: Módulos de plotagem (Matplotlib).
*   `interface/`: GUI (Tkinter).
*   `relatorios/`: Gerador de documentação.
*   `utils/`: Log e formatação.

## Como Executar

1.  Certifique-se de ter as dependências instaladas (`numpy`, `pandas`, `scipy`, `matplotlib`, `scikit-learn`, `statsmodels`).
2.  Execute o arquivo principal:

```bash
python main.py
```

3.  Na interface gráfica:
    *   Clique em **"1. Gerar Dados Simulados"**.
    *   Clique em **"2. Treinar Modelo STHEML"** (Aguarde a otimização genética).
    *   Clique em **"3. Gerar Previsão e Relatório"**.

## Requisitos

*   Python 3.8+
*   Bibliotecas listadas acima.
