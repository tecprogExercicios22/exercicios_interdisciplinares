from vetores import AplicacaoVetores

class Principal():
    """Classe principal para executar a aplicação de vetores"""
    def __init__(self):
        self.app = AplicacaoVetores()

    def executar(self):
        self.app.iniciar()
