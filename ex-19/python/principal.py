from relogio import Relogio

class Principal():
    """Classe principal para executar o programa"""
    def __init__(self):
        self.relogio = Relogio()

    def executar(self):
        self.relogio.iniciar()
