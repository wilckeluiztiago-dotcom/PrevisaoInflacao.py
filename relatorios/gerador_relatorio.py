"""
Gerador de Relatórios em Markdown.
Autor: Luiz Tiago Wilcke
"""

import os
from config import OUTPUT_DIR
from utils.formatacao import formatar_float

class GeradorRelatorio:
    def __init__(self):
        self.conteudo = []
        
    def adicionar_titulo(self, texto):
        self.conteudo.append(f"# {texto}\n")
        
    def adicionar_secao(self, titulo, texto):
        self.conteudo.append(f"## {titulo}\n\n{texto}\n")
        
    def adicionar_metricas(self, metricas):
        texto = "| Métrica | Valor |\n|---|---|\n"
        for k, v in metricas.items():
            texto += f"| {k} | {formatar_float(v)} |\n"
        self.conteudo.append(texto + "\n")
        
    def salvar(self, nome_arquivo="relatorio_final.md"):
        caminho = os.path.join(OUTPUT_DIR, nome_arquivo)
        with open(caminho, 'w') as f:
            f.write("\n".join(self.conteudo))
        return caminho
