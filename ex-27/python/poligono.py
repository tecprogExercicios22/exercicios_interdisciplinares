from math import sqrt

class PolReg():
    """Representa um polígono regular genérico"""
    def __init__(self, num_lados: int, tam_lado: float):
        self.num_lados = num_lados
        self.tam_lado = tam_lado

    def calculaPerimetro(self) -> float:
        return self.num_lados * self.tam_lado

    def calculaAnguloInterno(self) -> float:
        return (self.num_lados - 2) * 180.0 / self.num_lados

    def calculaArea(self) -> float:
        return 0.0


class TrianguloEq(PolReg):
    """Representa um triângulo equilátero derivado de PolReg"""
    def __init__(self, tam_lado: float):
        super().__init__(3, tam_lado)

    def calculaArea(self) -> float:
        return (self.tam_lado ** 2 * sqrt(3)) / 4


class Quadrado(PolReg):
    """Representa um quadrado derivado de PolReg"""
    def __init__(self, tam_lado: float):
        super().__init__(4, tam_lado)

    def calculaArea(self) -> float:
        return self.tam_lado ** 2
