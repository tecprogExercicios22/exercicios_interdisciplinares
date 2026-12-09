import tkinter as tk
from math import sqrt

class SimulacaoTrem():
    """Simula e resolve analiticamente o problema do passageiro correndo para pegar o trem"""
    def __init__(self, v_passageiro: float = 8.0, aceleracao_trem: float = 1.0):
        self.vp = float(v_passageiro)
        self.a = float(aceleracao_trem)

    def posicaoTrem(self, t: float) -> float:
        return 0.5 * self.a * (t ** 2)

    def posicaoPassageiro(self, t: float, d: float) -> float:
        return -d + self.vp * t

    def solucaoAnalitica(self, d: float):
        """Resolve 0.5*a*t^2 - vp*t + d = 0 analiticamente"""
        delta = (self.vp ** 2) - 2.0 * self.a * d
        if delta < -1e-12:
            return None
        delta = max(0.0, delta)
        t1 = (self.vp - sqrt(delta)) / self.a
        t2 = (self.vp + sqrt(delta)) / self.a
        return t1, t2

    def simular(self, d: float, delta_t: float, t_max: float = 16.0):
        """Simula os deslocamentos passo a passo com incremento delta_t"""
        t = 0.0
        xp = -d
        xt = 0.0
        vt = 0.0
        passos = int(round(t_max / delta_t))

        for _ in range(passos):
            if xp >= xt - 1e-9:
                v_media_trem = xt / t if t > 0 else 0.0
                return True, t, xt, vt, v_media_trem

            # Avança um intervalo delta_t
            xt += vt * delta_t + 0.5 * self.a * (delta_t ** 2)
            vt += self.a * delta_t
            xp += self.vp * delta_t
            t += delta_t

        return False, None, None, None, None

    def encontrarDistanciaCritica(self, delta_t: float = 0.1, passo_d: float = 0.1):
        """Varia a distância inicial d por comparação para encontrar a distância crítica dc"""
        d = 0.0
        ultimo_sucesso = None
        while d <= 50.0:
            alcancou, t, x, vt, v_med = self.simular(d, delta_t)
            if alcancou:
                ultimo_sucesso = (d, t, x, vt, v_med)
            else:
                break
            d = round(d + passo_d, 6)
        return ultimo_sucesso


class GraficoTrem():
    """Desenha no Canvas as curvas x(t) do trem e do passageiro para diversas distâncias d"""
    def __init__(self, simulacao: SimulacaoTrem, distancias=None, largura=680, altura=460):
        self.simulacao = simulacao
        self.distancias = distancias if distancias is not None else [15.0, 30.0, 32.0, 40.0]
        self.largura = largura
        self.altura = altura
        self.margem = 55

        self.janela = tk.Tk()
        self.janela.title("Gráfico Posição x(t) — Trem vs Passageiro")
        self.janela.resizable(False, False)

        self.canvas = tk.Canvas(self.janela, width=self.largura, height=self.altura, bg="white")
        self.canvas.pack(padx=10, pady=10)
        self.desenhar()

    def desenhar(self):
        self.canvas.delete("all")
        t_min, t_max = 0.0, 14.0
        x_min, x_max = -45.0, 105.0
        m = self.margem
        w = self.largura - 2 * m
        h = self.altura - 2 * m

        def mapT(t):
            return m + ((t - t_min) / (t_max - t_min)) * w

        def mapX(x):
            return (self.altura - m) - ((x - x_min) / (x_max - x_min)) * h

        # Moldura e eixos
        self.canvas.create_rectangle(m, m, self.largura - m, self.altura - m, outline="#cccccc")
        y0 = mapX(0.0)
        self.canvas.create_line(m, y0, self.largura - m, y0, fill="#888888", dash=(4, 2))
        self.canvas.create_text(self.largura / 2, self.altura - 15, text="Tempo t (s)", font=("Arial", 10, "bold"))
        self.canvas.create_text(18, self.altura / 2, text="x(t)\n(m)", font=("Arial", 10, "bold"))

        # Marcações nos eixos
        for t in range(0, 15, 2):
            px = mapT(t)
            self.canvas.create_line(px, self.altura - m, px, self.altura - m + 5)
            self.canvas.create_text(px, self.altura - m + 14, text=str(t), font=("Arial", 8))

        for x in range(-40, 101, 20):
            py = mapX(x)
            self.canvas.create_line(m - 5, py, m, py)
            self.canvas.create_text(m - 10, py, text=str(x), anchor="e", font=("Arial", 8))

        # Curva do trem: x_t(t) = 0.5 * a * t^2
        coords_trem = []
        for i in range(141):
            t = i * 0.1
            coords_trem.extend([mapT(t), mapX(self.simulacao.posicaoTrem(t))])
        self.canvas.create_line(*coords_trem, fill="#000000", width=3, tags="trem")

        # Retas do passageiro para diferentes distâncias d
        cores = ["#2ecc71", "#1f77b4", "#d62728", "#9b59b6", "#e67e22"]
        legenda_y = m + 15
        self.canvas.create_line(m + 15, legenda_y, m + 40, legenda_y, fill="#000000", width=3)
        self.canvas.create_text(m + 48, legenda_y, text="Trem: x(t) = 0.5*t^2", anchor="w", font=("Arial", 9, "bold"))

        for idx, d in enumerate(self.distancias):
            cor = cores[idx % len(cores)]
            coords_p = []
            for i in range(141):
                t = i * 0.1
                xp = self.simulacao.posicaoPassageiro(t, d)
                if x_min <= xp <= x_max:
                    coords_p.extend([mapT(t), mapX(xp)])
            if len(coords_p) >= 4:
                self.canvas.create_line(*coords_p, fill=cor, width=2, tags=f"passageiro_{d}")

            legenda_y += 18
            sufixo = " (crítica dc)" if abs(d - 32.0) < 1e-6 else ""
            self.canvas.create_line(m + 15, legenda_y, m + 40, legenda_y, fill=cor, width=2)
            self.canvas.create_text(
                m + 48,
                legenda_y,
                text=f"Passageiro (d = {d:g} m{sufixo})",
                anchor="w",
                font=("Arial", 9)
            )

        # Destaca o ponto de tangência em dc = 32 m (t = 8 s, x = 32 m)
        tx, ty = mapT(8.0), mapX(32.0)
        self.canvas.create_oval(tx - 4, ty - 4, tx + 4, ty + 4, fill="#d62728", outline="black")
        self.canvas.create_text(tx + 8, ty - 8, text="Tangência (t=8s, x=32m)", anchor="w", fill="#d62728", font=("Arial", 8, "bold"))

    def iniciar(self):
        self.janela.mainloop()
