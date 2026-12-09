from math import exp

class QuedaLivre():
    """Simula queda livre com resistência do ar pela fórmula analítica e pelo método de Euler"""
    def __init__(self, m: float = 70.0, b: float = 0.251, n: float = 1.0, g: float = 9.81):
        self.m = float(m)
        self.b = float(b)
        self.n = float(n)
        self.g = float(g)

    def velocidadeTerminal(self) -> float:
        return ((self.m * self.g) / self.b) ** (1.0 / self.n)

    def posicaoAnalitica(self, t: float) -> float:
        """Calcula y(t) a partir da integração da velocidade (exata para n = 1)"""
        vt = self.velocidadeTerminal()
        return vt * (t - (vt / self.g) * (1.0 - exp((-self.g / vt) * t)))

    def simularEuler(self, t_final: float, delta_t: float):
        """Simula aceleração, velocidade e posição pelo método de Euler"""
        t = 0.0
        v = 0.0
        y = 0.0
        passos = int(round(t_final / delta_t))
        historico = [(t, v, y)]

        for _ in range(passos):
            a = self.g - (self.b / self.m) * (v ** self.n)
            y = y + v * delta_t + (a * (delta_t ** 2)) / 2.0
            v = v + a * delta_t
            t += delta_t
            historico.append((t, v, y))

        return historico
