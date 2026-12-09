class Pessoa():
    """Representa uma pessoa com nome, data de nascimento e cálculo de idade"""
    def __init__(self, nome=""):
        self.nome = nome
        self.dia_nasc = 0
        self.mes_nasc = 0
        self.ano_nasc = 0
        self.idade = 0

    def setNome(self, nome: str):
        self.nome = nome

    def ajustaDataDeNascimento(self, dia: int, mes: int, ano: int):
        """Define dia, mês e ano de nascimento da pessoa"""
        self.dia_nasc = dia
        self.mes_nasc = mes
        self.ano_nasc = ano

    def calculaIdade(self, dia_atual: int, mes_atual: int, ano_atual: int):
        """Calcula e armazena a idade da pessoa com base na data atual"""
        self.idade = ano_atual - self.ano_nasc
        if (mes_atual < self.mes_nasc) or (mes_atual == self.mes_nasc and dia_atual < self.dia_nasc):
            self.idade -= 1

    def informaIdade(self) -> int:
        return self.idade

    def informaNome(self) -> str:
        return self.nome
