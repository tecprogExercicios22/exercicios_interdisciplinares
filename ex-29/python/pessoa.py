class Pessoa():
    """Representa uma pessoa com nome e idade"""
    def __init__(self, nome: str, idade: int):
        self.nome = nome
        self.idade = idade

    def mostraDados(self):
        print(f"Nome da pessoa: {self.nome}")
        print(f"Idade da pessoa: {self.idade}")


class Aluno(Pessoa):
    """Representa um aluno derivado de Pessoa com o nome do curso"""
    def __init__(self, nome: str, idade: int, curso: str):
        super().__init__(nome, idade)
        self.curso = curso

    def mostraDados(self):
        print(f"Nome do aluno: {self.nome}")
        print(f"Idade do aluno: {self.idade}")
        print(f"Curso do aluno: {self.curso}")
