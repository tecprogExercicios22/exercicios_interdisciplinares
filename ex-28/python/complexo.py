from math import atan2, degrees, hypot

class Complexo():
    """Modelo para números complexos com cálculo de módulo e ângulo em graus"""
    def __init__(self, real: float, imag: float):
        self.real = float(real)
        self.imag = float(imag)

    def Modulo(self) -> float:
        return hypot(self.real, self.imag)

    def Angulo(self) -> float:
        return degrees(atan2(self.imag, self.real))

    def __str__(self) -> str:
        sinal = "+" if self.imag >= 0 else "-"
        return f"{self.real} {sinal} {abs(self.imag)}i"


class Real(Complexo):
    """Modelo para números reais derivado de Complexo"""
    def __init__(self, valor: float):
        super().__init__(valor, 0.0)

    def Sinal(self) -> int:
        return -1 if self.real < 0 else 1

    def __str__(self) -> str:
        return f"{self.real}"
