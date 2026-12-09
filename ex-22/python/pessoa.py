class Pessoa():
    """Representa uma pessoa inicializada diretamente pelo construtor com nome e data de nascimento"""
    def __init__(self, nome: str, dia: int, mes: int, ano: int):
        self.nome = nome
        self.dia_nasc = dia
        self.mes_nasc = mes
        self.ano_nasc = ano
        self.idade = 0

    def calculaIdade(self, dia_atual: int, mes_atual: int, ano_atual: int):
        """Calcula e armazena a idade da pessoa com base na data atual"""
        self.idade = ano_atual - self.ano_nasc
        if (mes_atual < self.mes_nasc) or (mes_atual == self.mes_nasc and dia_atual < self.dia_nasc):
            self.idade -= 1

    def informaIdade(self) -> int:
        return self.idade

    def informaNome(self) -> str:
        return self.nome
