from math import log

class MovimentoExponencial():
    """Simula um corpo cuja velocidade dobra a cada segundo e compara com o resultado analítico"""
    def __init__(self, v0: float = 2.0, t_total: float = 10.0):
        self.v0 = float(v0)
        self.t_total = float(t_total)

    def velocidade(self, t: float) -> float:
        return self.v0 * (2.0 ** t)

    def deslocamentoAnalitico(self) -> float:
        """Integral exata de v0 * 2^t dt de 0 até t_total"""
        return self.v0 * ((2.0 ** self.t_total) - 1.0) / log(2.0)

    def velocidadeMediaAnalitica(self) -> float:
        return self.deslocamentoAnalitico() / self.t_total

    def simularEuler(self, delta_t: float):
        """Simula deslocamento e velocidade média usando soma de Riemann à esquerda (Euler)"""
        passos = int(round(self.t_total / delta_t))
        deslocamento = 0.0
        v = self.v0
        fator = 2.0 ** delta_t

        for _ in range(passos):
            deslocamento += v * delta_t
            v *= fator

        return deslocamento, deslocamento / self.t_total

    def simularTrapezio(self, delta_t: float):
        """Simula deslocamento e velocidade média usando a regra dos trapézios"""
        passos = int(round(self.t_total / delta_t))
        deslocamento = 0.0
        v = self.v0
        fator = 2.0 ** delta_t

        for _ in range(passos):
            v_prox = v * fator
            deslocamento += ((v + v_prox) / 2.0) * delta_t
            v = v_prox

        return deslocamento, deslocamento / self.t_total
