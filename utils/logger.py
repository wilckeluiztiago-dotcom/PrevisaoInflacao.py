"""
Módulo de Logging Personalizado.
Autor: Luiz Tiago Wilcke
"""

import logging
import os
from datetime import datetime
from config import LOG_DIR

def configurar_logger(nome_modulo):
    """
    Configura e retorna um logger para o módulo especificado.
    """
    logger = logging.getLogger(nome_modulo)
    logger.setLevel(logging.DEBUG)
    
    # Formato do log
    formatter = logging.Formatter(
        '%(asctime)s.%(msecs)03d - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    
    # Handler de Arquivo
    log_filename = os.path.join(LOG_DIR, f'spib_{datetime.now().strftime("%Y%m%d")}.log')
    file_handler = logging.FileHandler(log_filename)
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(formatter)
    
    # Handler de Console
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(formatter)
    
    # Adicionar handlers se não existirem
    if not logger.handlers:
        logger.addHandler(file_handler)
        logger.addHandler(console_handler)
        
    return logger
