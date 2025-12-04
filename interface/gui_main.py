"""
Interface Gráfica Principal (MDI).
Autor: Luiz Tiago Wilcke
"""

import tkinter as tk
from tkinter import ttk, messagebox
import threading
import pandas as pd

from dados.coletor_ipca import ColetorIPCA
from dados.coletor_cambio import ColetorCambio
from dados.coletor_juros import ColetorJuros
from dados.processador import ProcessadorDados
from modelo.stheml_core import STHEML
from modelo.otimizador import OtimizadorGenetico
from estatistica.metricas import calcular_metricas
from visualizacao.plot_series import plotar_series_multiplas
from visualizacao.plot_previsao import plotar_fan_chart
from relatorios.gerador_relatorio import GeradorRelatorio
from utils.logger import configurar_logger

from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

logger = configurar_logger(__name__)

class SPIBApp:
    def __init__(self, root):
        self.root = root
        self.root.title("SPIB - Sistema de Previsão de Inflação Brasil (STHEML)")
        self.root.geometry("1400x900")
        
        self.criar_menu()
        self.criar_layout()
        
        # Estado
        self.df_dados = None
        self.modelo = None
        self.previsao = None
        
    def criar_menu(self):
        menubar = tk.Menu(self.root)
        file_menu = tk.Menu(menubar, tearoff=0)
        file_menu.add_command(label="Sair", command=self.root.quit)
        menubar.add_cascade(label="Arquivo", menu=file_menu)
        self.root.config(menu=menubar)
        
    def criar_layout(self):
        # Notebook principal
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill=tk.BOTH, expand=True)
        
        # Abas
        self.aba_controle = ttk.Frame(self.notebook)
        self.aba_graficos = ttk.Frame(self.notebook)
        self.aba_resultados = ttk.Frame(self.notebook)
        
        self.notebook.add(self.aba_controle, text="Controle e Execução")
        self.notebook.add(self.aba_graficos, text="Gráficos")
        self.notebook.add(self.aba_resultados, text="Resultados Numéricos")
        
        self.montar_aba_controle()
        
    def montar_aba_controle(self):
        frame = ttk.LabelFrame(self.aba_controle, text="Painel de Controle", padding=20)
        frame.pack(padx=20, pady=20, fill=tk.BOTH, expand=True)
        
        ttk.Button(frame, text="1. Gerar Dados Simulados (IPCA, Câmbio, Juros)", command=self.gerar_dados).pack(fill=tk.X, pady=5)
        ttk.Button(frame, text="2. Treinar Modelo STHEML (Otimização Genética)", command=self.treinar_modelo).pack(fill=tk.X, pady=5)
        ttk.Button(frame, text="3. Gerar Previsão e Relatório", command=self.gerar_previsao).pack(fill=tk.X, pady=5)
        
        self.log_text = tk.Text(frame, height=20)
        self.log_text.pack(fill=tk.BOTH, expand=True, pady=10)
        
    def log(self, msg):
        self.log_text.insert(tk.END, msg + "\n")
        self.log_text.see(tk.END)
        logger.info(msg)
        
    def gerar_dados(self):
        self.log("Gerando dados simulados...")
        
        try:
            c_ipca = ColetorIPCA()
            df_ipca = c_ipca.gerar_serie_simulada()
            
            c_cambio = ColetorCambio()
            df_cambio = c_cambio.gerar_serie_simulada()
            
            c_juros = ColetorJuros()
            df_juros = c_juros.gerar_serie_simulada(df_ipca)
            
            proc = ProcessadorDados()
            self.df_dados = proc.consolidar_dados(df_ipca, df_cambio, df_juros)
            
            self.log(f"Dados gerados: {len(self.df_dados)} observações.")
            self.log(str(self.df_dados.head()))
            
            # Plotar series
            fig = plotar_series_multiplas(self.df_dados, self.df_dados.columns, "Séries Macroeconômicas Simuladas")
            self.exibir_grafico(fig)
            
        except Exception as e:
            self.log(f"Erro: {e}")
            logger.error(f"Erro ao gerar dados: {e}")

    def treinar_modelo(self):
        if self.df_dados is None:
            messagebox.showerror("Erro", "Gere os dados primeiro.")
            return
            
        threading.Thread(target=self._thread_treino).start()
        
    def _thread_treino(self):
        self.log("Iniciando treinamento do modelo STHEML...")
        self.log("Executando Otimização Genética para parâmetro 'd' (memória longa)...")
        
        # Preparar dados (Simplificado para demo)
        # Prever IPCA usando lags de tudo
        proc = ProcessadorDados()
        df_lags = proc.criar_features_lag(self.df_dados)
        
        target = 'IPCA'
        features = [c for c in df_lags.columns if 'lag' in c]
        
        X = df_lags[features].values
        y = df_lags[target].values
        
        # Split
        split = int(len(X) * 0.8)
        X_train, X_test = X[:split], X[split:]
        y_train, y_test = y[:split], y[split:]
        
        otimizador = OtimizadorGenetico(populacao_size=10, geracoes=3) # Reduzido para demo rápida
        melhor_d = otimizador.otimizar(X_train, y_train, X_test, y_test)
        
        self.log(f"Melhor parâmetro d encontrado: {melhor_d:.5f}")
        
        self.modelo = STHEML(d=melhor_d)
        self.modelo.fit(X_train, y_train)
        
        self.log("Modelo treinado com sucesso.")
        
        # Guardar dados de teste para previsão
        self.X_test = X_test
        self.y_test = y_test
        self.datas_test = df_lags.index[split:]

    def gerar_previsao(self):
        if self.modelo is None:
            messagebox.showerror("Erro", "Treine o modelo primeiro.")
            return
            
        self.log("Gerando previsões...")
        
        pred = self.modelo.predict(self.X_test)
        
        # Métricas
        metricas = calcular_metricas(self.y_test, pred)
        self.log("Métricas de Avaliação:")
        for k, v in metricas.items():
            self.log(f"{k}: {v:.5f}")
            
        # Plotar Previsão
        s_hist = pd.Series(self.y_test, index=self.datas_test)
        s_pred = pd.Series(pred, index=self.datas_test)
        
        fig = plotar_fan_chart(s_hist, s_pred, self.modelo.residuo_std, "Previsão IPCA vs Realizado")
        self.exibir_grafico(fig)
        
        # Relatório
        gen = GeradorRelatorio()
        gen.adicionar_titulo("Relatório de Previsão de Inflação - Modelo STHEML")
        gen.adicionar_secao("Resumo Executivo", f"O modelo STHEML foi calibrado com d={self.modelo.d:.5f}.")
        gen.adicionar_secao("Métricas de Performance", "")
        gen.adicionar_metricas(metricas)
        path = gen.salvar()
        self.log(f"Relatório salvo em: {path}")

    def exibir_grafico(self, fig):
        # Limpar frame de gráficos
        for widget in self.aba_graficos.winfo_children():
            widget.destroy()
            
        canvas = FigureCanvasTkAgg(fig, master=self.aba_graficos)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
