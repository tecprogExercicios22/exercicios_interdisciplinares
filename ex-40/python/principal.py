from trem import SimulacaoTrem, GraficoTrem

class Principal():
    """Classe principal para executar as partes a, b e c do problema do trem"""
    def __init__(self):
        self.simulacao = SimulacaoTrem(v_passageiro=8.0, aceleracao_trem=1.0)

    def executar(self):
        # Parte (a)
        print("=== Parte (a): d = 30 m ===")
        raizes = self.simulacao.solucaoAnalitica(30.0)
        print(f"Resultado analítico: SIM, o passageiro alcança o trem em t = {raizes[0]:.4f} s (x = {self.simulacao.posicaoTrem(raizes[0]):.2f} m).")
        print("\nSimulação numérica variando delta_t entre 1.0 s e 0.1 s:")
        for dt in (1.0, 0.5, 0.2, 0.1):
            alcancou, t, x, vt, _ = self.simulacao.simular(30.0, dt)
            if alcancou:
                erro_t = abs(t - raizes[0])
                print(f"\tdelta_t = {dt:.1f} s -> Alcançou em t = {t:.2f} s | x = {x:.2f} m | v_trem = {vt:.2f} m/s | Erro em t: {erro_t:.4f} s")
            else:
                print(f"\tdelta_t = {dt:.1f} s -> Não alcançou")

        # Parte (b)
        print("\n=== Parte (b): Distância Crítica dc ===")
        dc, t_c, x_c, vt_c, vmed_c = self.simulacao.encontrarDistanciaCritica(delta_t=0.1, passo_d=0.1)
        dc_analitico = (self.simulacao.vp ** 2) / (2.0 * self.simulacao.a)
        tc_analitico = self.simulacao.vp / self.simulacao.a
        print(f"Distância crítica obtida por simulação (dc): {dc:.2f} m (analítico: {dc_analitico:.2f} m)")
        print(f"Instante de alcance (tc): {t_c:.2f} s (analítico: {tc_analitico:.2f} s)")
        print(f"Velocidade do trem ao ser alcançado: {vt_c:.2f} m/s (analítico: {self.simulacao.vp:.2f} m/s)")
        print(f"Velocidade média do trem em [0, tc]: {vmed_c:.2f} m/s (analítico: {self.simulacao.vp / 2:.2f} m/s)")

        # Parte (c)
        resposta = input("\nDeseja abrir o gráfico da parte (c)? [S/n]: ").strip().lower()
        if resposta != "n":
            grafico = GraficoTrem(self.simulacao, distancias=[15.0, 30.0, dc_analitico, 40.0])
            grafico.iniciar()
