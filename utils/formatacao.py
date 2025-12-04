"""
Módulo de Formatação Numérica de Alta Precisão.
Autor: Luiz Tiago Wilcke
"""

from config import PRECISAO_DECIMAIS

def formatar_float(valor):
    """
    Formata um número float com a precisão definida globalmente.
    """
    if valor is None:
        return ""
    return f"{valor:.{PRECISAO_DECIMAIS}f}"

def formatar_percentual(valor):
    """
    Formata um valor como percentual com precisão.
    """
    if valor is None:
        return ""
    return f"{valor * 100:.{PRECISAO_DECIMAIS}f}%"

def formatar_moeda(valor):
    """
    Formata um valor como moeda (BRL).
    """
    if valor is None:
        return ""
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
