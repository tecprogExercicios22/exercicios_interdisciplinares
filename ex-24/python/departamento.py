class Departamento():
    """Representa um departamento filiado a uma universidade"""
    def __init__(self, nome: str):
        self.nome = nome
        self.universidade = None

    def setNome(self, nome: str):
        self.nome = nome

    def informaNome(self) -> str:
        return self.nome

    def setUniversidade(self, universidade):
        self.universidade = universidade

    def getUniversidade(self):
        return self.universidade
