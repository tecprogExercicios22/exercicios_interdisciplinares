from memoria import JogoMemoria

class Principal():
    """Classe principal para executar o programa"""
    def __init__(self):
        self.jogo = JogoMemoria()

    def executar(self):
        self.jogo.iniciar()
