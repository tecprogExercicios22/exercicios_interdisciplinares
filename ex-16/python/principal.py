from conversor import Conversor

class Principal():
    """Classe principal para executar o programa"""
    def __init__(self):
        self.conversor = Conversor()

    def executar(self):
        self.conversor.iniciar()
