from desenhador import Desenhador

class Principal():
    """Classe principal para executar o programa"""
    def __init__(self):
        self.app = Desenhador()

    def executar(self):
        self.app.iniciar()
