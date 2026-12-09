from reflexos import Reflexos

class Principal():
    """Classe principal para executar o programa"""
    def __init__(self):
        self.jogo = Reflexos()

    def executar(self):
        self.jogo.iniciar()
