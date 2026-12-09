import tkinter as tk
from math import hypot
from random import uniform

G = 6.67430e-11  # Constante gravitacional universal (m^3 kg^-1 s^-2)

class CorpoCeleste():
    """Representa um corpo no espaço 2D com massa, posição (m) e velocidade (m/s)"""
    def __init__(self, nome: str, massa: float, x: float, y: float, vx: float, vy: float, cor: str, raio_px: int):
        self.nome = nome
        self.massa = float(massa)
        self.x = float(x)
        self.y = float(y)
        self.vx = float(vx)
        self.vy = float(vy)
        self.cor = cor
        self.raio_px = raio_px
        self.trajetoria = [(self.x, self.y)]


class SimuladorGravitacional():
    """Simulação gráfica 2D da atração gravitacional entre dois corpos"""
    def __init__(self, largura_px=560, altura_px=560, escala_espaco_km=100e6):
        self.largura_px = largura_px
        self.altura_px = altura_px
        self.escala_espaco_m = escala_espaco_km * 1000.0

        self.corpo1 = None
        self.corpo2 = None
        self.dt = 86400.0  # 1 dia em segundos
        self.executando = False
        self.id_agendamento = None

        self.janela = tk.Tk()
        self.janela.title("Simulação de Atração Gravitacional")
        self.janela.resizable(False, False)

        # Painel de entrada de parâmetros
        self.frame_inputs = tk.Frame(self.janela, padx=8, pady=6)
        self.frame_inputs.pack(fill=tk.X)

        self.campos = {}
        # Padrão: estrela anã no centro e planeta em órbita (escala 100e6 km, massa ~6e27 kg, v ~30 km/s)
        padroes = [
            ("m1 (kg)", "5e29"), ("x1 (km)", "0"), ("y1 (km)", "0"), ("vx1 (km/s)", "0"), ("vy1 (km/s)", "-0.36"),
            ("m2 (kg)", "6e27"), ("x2 (km)", "30e6"), ("y2 (km)", "0"), ("vx2 (km/s)", "0"), ("vy2 (km/s)", "30"),
            ("dt (s)", "43200")
        ]

        for idx, (rotulo, valor) in enumerate(padroes):
            linha = idx // 5
            coluna = (idx % 5) * 2
            tk.Label(self.frame_inputs, text=rotulo, font=("Arial", 8)).grid(row=linha, column=coluna, sticky="e", padx=2, pady=2)
            entrada = tk.Entry(self.frame_inputs, width=9, font=("Arial", 8))
            entrada.insert(0, valor)
            entrada.grid(row=linha, column=coluna + 1, padx=2, pady=2)
            self.campos[rotulo] = entrada

        # Botões de controle
        self.frame_botoes = tk.Frame(self.janela, pady=4)
        self.frame_botoes.pack()

        tk.Button(self.frame_botoes, text="Iniciar / Retomar", command=self.iniciarSimulacao).pack(side=tk.LEFT, padx=4)
        tk.Button(self.frame_botoes, text="Pausar", command=self.pausarSimulacao).pack(side=tk.LEFT, padx=4)
        tk.Button(self.frame_botoes, text="Aplicar / Reiniciar", command=self.aplicarParametros).pack(side=tk.LEFT, padx=4)
        tk.Button(self.frame_botoes, text="Posições Aleatórias", command=self.sortearPosicoes).pack(side=tk.LEFT, padx=4)

        self.status = tk.Label(self.janela, text="Espaço: 100e6 km x 100e6 km", font=("Arial", 9))
        self.status.pack()

        self.canvas = tk.Canvas(
            self.janela,
            width=self.largura_px,
            height=self.altura_px,
            bg="#0b1021"
        )
        self.canvas.pack(padx=8, pady=(4, 8))

        self.aplicarParametros()

    def aplicarParametros(self):
        """Lê os parâmetros das caixas de texto e reinicia os dois corpos"""
        self.pausarSimulacao()
        try:
            m1 = float(self.campos["m1 (kg)"].get())
            x1 = float(self.campos["x1 (km)"].get()) * 1000.0
            y1 = float(self.campos["y1 (km)"].get()) * 1000.0
            vx1 = float(self.campos["vx1 (km/s)"].get()) * 1000.0
            vy1 = float(self.campos["vy1 (km/s)"].get()) * 1000.0

            m2 = float(self.campos["m2 (kg)"].get())
            x2 = float(self.campos["x2 (km)"].get()) * 1000.0
            y2 = float(self.campos["y2 (km)"].get()) * 1000.0
            vx2 = float(self.campos["vx2 (km/s)"].get()) * 1000.0
            vy2 = float(self.campos["vy2 (km/s)"].get()) * 1000.0

            dt = float(self.campos["dt (s)"].get())
            if m1 <= 0 or m2 <= 0 or dt <= 0:
                raise ValueError("Massas e dt devem ser positivos.")
        except ValueError as erro:
            self.status.config(text=f"Erro nos parâmetros: {erro}", fg="red")
            return

        self.dt = dt
        self.corpo1 = CorpoCeleste("Corpo 1", m1, x1, y1, vx1, vy1, "#f1c40f", 10)
        self.corpo2 = CorpoCeleste("Corpo 2", m2, x2, y2, vx2, vy2, "#3498db", 6)
        self.status.config(text="Pronto! Clique em 'Iniciar / Retomar'.", fg="black")
        self.desenharCena()

    def sortearPosicoes(self):
        """Posiciona os dois corpos aleatoriamente dentro do espaço bidimensional"""
        limite_km = (self.escala_espaco_m / 1000.0) * 0.35
        for chave in ("x1 (km)", "y1 (km)", "x2 (km)", "y2 (km)"):
            self.campos[chave].delete(0, tk.END)
            self.campos[chave].insert(0, f"{uniform(-limite_km, limite_km):.2e}")
        self.aplicarParametros()

    def avancarPasso(self):
        """Calcula a força gravitacional (3ª Lei de Newton) e atualiza velocidade e posição"""
        dx = self.corpo2.x - self.corpo1.x
        dy = self.corpo2.y - self.corpo1.y
        dist = hypot(dx, dy)

        # Evita singularidade numérica se os corpos se aproximarem demais
        dist_min = 1e6
        if dist < dist_min:
            dist = dist_min

        forca = G * self.corpo1.massa * self.corpo2.massa / (dist ** 2)
        fx = forca * (dx / dist)
        fy = forca * (dy / dist)

        # Terceira Lei de Newton: F12 = (fx, fy), F21 = (-fx, -fy)
        ax1 = fx / self.corpo1.massa
        ay1 = fy / self.corpo1.massa
        ax2 = -fx / self.corpo2.massa
        ay2 = -fy / self.corpo2.massa

        self.corpo1.vx += ax1 * self.dt
        self.corpo1.vy += ay1 * self.dt
        self.corpo2.vx += ax2 * self.dt
        self.corpo2.vy += ay2 * self.dt

        self.corpo1.x += self.corpo1.vx * self.dt
        self.corpo1.y += self.corpo1.vy * self.dt
        self.corpo2.x += self.corpo2.vx * self.dt
        self.corpo2.y += self.corpo2.vy * self.dt

        self.corpo1.trajetoria.append((self.corpo1.x, self.corpo1.y))
        self.corpo2.trajetoria.append((self.corpo2.x, self.corpo2.y))

        if len(self.corpo1.trajetoria) > 400:
            self.corpo1.trajetoria.pop(0)
            self.corpo2.trajetoria.pop(0)

    def paraCanvas(self, x_m: float, y_m: float):
        cx = self.largura_px / 2.0
        cy = self.altura_px / 2.0
        escala = self.largura_px / self.escala_espaco_m
        return cx + x_m * escala, cy - y_m * escala

    def desenharCena(self):
        """Desenha os dois corpos e suas trajetórias na área de desenho"""
        self.canvas.delete("all")

        for corpo, cor_rastro in ((self.corpo1, "#7d6608"), (self.corpo2, "#1f618d")):
            if len(corpo.trajetoria) >= 2:
                coords = []
                for px_m, py_m in corpo.trajetoria:
                    coords.extend(self.paraCanvas(px_m, py_m))
                self.canvas.create_line(*coords, fill=cor_rastro, width=1, tags="trajetoria")

            px, py = self.paraCanvas(corpo.x, corpo.y)
            r = corpo.raio_px
            self.canvas.create_oval(px - r, py - r, px + r, py + r, fill=corpo.cor, outline="white", tags="corpo")

    def cicloSimulacao(self):
        if not self.executando:
            return
        self.avancarPasso()
        self.desenharCena()
        self.id_agendamento = self.janela.after(20, self.cicloSimulacao)

    def iniciarSimulacao(self):
        if not self.executando:
            self.executando = True
            self.status.config(text="Simulação em andamento...", fg="green")
            self.cicloSimulacao()

    def pausarSimulacao(self):
        self.executando = False
        if self.id_agendamento is not None:
            self.janela.after_cancel(self.id_agendamento)
            self.id_agendamento = None

    def iniciar(self):
        self.janela.mainloop()
