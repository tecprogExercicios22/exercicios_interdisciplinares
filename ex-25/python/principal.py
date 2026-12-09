from aluno import Controle

class Principal():
    """Classe principal para executar o controle de alunos"""
    def __init__(self):
        self.controle = Controle()

    def executar(self):
        self.controle.cadastrarAlunos()
        self.controle.exibirRelatorio()
