class Universidade():
    """Representa uma universidade"""
    def __init__(self, nome: str):
        self.nome = nome

    def setNome(self, nome: str):
        self.nome = nome

    def informaNome(self) -> str:
        return self.nome
