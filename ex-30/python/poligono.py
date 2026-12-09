from abc import ABC, abstractmethod
from math import sqrt

class PolReg(ABC):
    """Classe abstrata que define um polígono regular"""
    def __init__(self, num_lados: int, tam_lado: float):
        self.num_lados = num_lados
        self.tam_lado = tam_lado

    def calculaPerimetro(self) -> float:
        return self.num_lados * self.tam_lado

    def calculaAnguloInterno(self) -> float:
        return (self.num_lados - 2) * 180.0 / self.num_lados

    @abstractmethod
    def calculaArea(self) -> float:
        pass


class TrianguloEq(PolReg):
    """Triângulo equilátero com implementação concreta de calculaArea"""
    def __init__(self, tam_lado: float):
        super().__init__(3, tam_lado)

    def calculaArea(self) -> float:
        return (self.tam_lado ** 2 * sqrt(3)) / 4


class Quadrado(PolReg):
    """Quadrado com implementação concreta de calculaArea"""
    def __init__(self, tam_lado: float):
        super().__init__(4, tam_lado)

    def calculaArea(self) -> float:
        return self.tam_lado ** 2
