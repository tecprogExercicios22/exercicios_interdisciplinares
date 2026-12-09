class Empregado():
    """Representa um empregado com nome, CPF e salário"""
    def __init__(self, nome: str, cpf: str, salario: float):
        self.nome = nome
        self.cpf = cpf
        self.salario = float(salario)

    def getNome(self) -> str:
        return self.nome

    def getCpf(self) -> str:
        return self.cpf

    def getSalario(self) -> float:
        return self.salario

    def __str__(self) -> str:
        return f"Nome: {self.nome} | CPF: {self.cpf} | Salário: R$ {self.salario:.2f}"
