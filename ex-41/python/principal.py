from movimento import MovimentoExponencial

class Principal():
    """Classe principal para exibir a comparação entre simulação numérica e integração analítica"""
    def __init__(self):
        self.movimento = MovimentoExponencial(v0=2.0, t_total=10.0)

    def executar(self):
        dx_analitico = self.movimento.deslocamentoAnalitico()
        vm_analitica = self.movimento.velocidadeMediaAnalitica()

        print("=== Resultado Analítico (Integração de v(t) = 2 * 2^t em [0, 10s]) ===")
        print(f"Deslocamento exato:     {dx_analitico:.4f} m")
        print(f"Velocidade média exata: {vm_analitica:.4f} m/s")

        intervalos = (1.0, 0.5, 0.25, 0.2, 0.1)

        print("\n=== Simulação Numérica (Euler / Soma à Esquerda) ===")
        print(f"{'delta_t (s)':>11} | {'Desloc. (m)':>13} | {'Vel. Média (m/s)':>17} | {'Erro Relativo':>14}")
        print("-" * 64)
        for dt in intervalos:
            dx, vm = self.movimento.simularEuler(dt)
            erro_rel = (abs(vm - vm_analitica) / vm_analitica) * 100
            print(f"{dt:11.2f} | {dx:13.4f} | {vm:17.4f} | {erro_rel:13.4f}%")

        print("\n=== Simulação Numérica (Regra dos Trapézios) ===")
        print(f"{'delta_t (s)':>11} | {'Desloc. (m)':>13} | {'Vel. Média (m/s)':>17} | {'Erro Relativo':>14}")
        print("-" * 64)
        for dt in intervalos:
            dx, vm = self.movimento.simularTrapezio(dt)
            erro_rel = (abs(vm - vm_analitica) / vm_analitica) * 100
            print(f"{dt:11.2f} | {dx:13.4f} | {vm:17.4f} | {erro_rel:13.4f}%")

        print("\nObservação: À medida que delta_t diminui de 1,0 s para 0,1 s, a simulação")
        print("converge progressivamente para o valor analítico obtido pela integração.")
