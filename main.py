import sys
import tkinter as tk
from interface.gui_main import SPIBApp
from utils.logger import configurar_logger

logger = configurar_logger("main")

def main():
    """
    Ponto de entrada do Sistema de Previsão de Inflação Brasil.
    """
    logger.info("Iniciando SPIB...")
    
    try:
        root = tk.Tk()
        app = SPIBApp(root)
        root.mainloop()
    except Exception as e:
        logger.critical(f"Erro fatal: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
