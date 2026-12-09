from complexo import Complexo, Real

class Principal():
    """Classe principal para testar as classes Complexo e Real"""
    def __init__(self):
        self.c1 = Complexo(3.0, 4.0)
        self.c2 = Complexo(-1.0, 1.0)
        self.r1 = Real(7.5)
        self.r2 = Real(-4.0)

    def executar(self):
        for c in (self.c1, self.c2):
            print(f"Complexo: {c}")
            print(f"\tMódulo: {c.Modulo():.2f}")
            print(f"\tÂngulo: {c.Angulo():.2f}°")

        for r in (self.r1, self.r2):
            print(f"Real: {r}")
            print(f"\tMódulo: {r.Modulo():.2f}")
            print(f"\tÂngulo: {r.Angulo():.2f}°")
            print(f"\tSinal: {r.Sinal()}")
