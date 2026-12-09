import tkinter as tk
from tkinter import ttk

class Funcoes():
    """Implementa funções polinomiais f1, f2, f3 e polinômio genérico de grau até 4"""
    def f1(self, x: float) -> float:
        return x ** 2

    def f2(self, x: float) -> float:
        return (x ** 3) + 3 * (x ** 2)

    def f3(self, x: float) -> float:
        return (x ** 3) - 100 * x

    def polinomio(self, c0: float, c1: float, c2: float, c3: float, c4: float, x: float) -> float:
        return c0 + c1 * x + c2 * (x ** 2) + c3 * (x ** 3) + c4 * (x ** 4)


class PlotadorFuncoes():
    """Interface gráfica para selecionar e plotar funções polinomiais com escala automática"""
    def __init__(self, largura=640, altura=420):
        self.largura = largura
        self.altura = altura
        self.margem = 45
        self.funcoes = Funcoes()

        self.janela = tk.Tk()
        self.janela.title("Plotador de Funções Polinomiais")
        self.janela.resizable(False, False)

        # Painel de controles
        self.frame_controles = tk.Frame(self.janela, padx=10, pady=8)
        self.frame_controles.pack(fill=tk.X)

        tk.Label(self.frame_controles, text="Função:").grid(row=0, column=0, sticky="e", padx=4)
        self.combo_funcao = ttk.Combobox(
            self.frame_controles,
            values=["f1", "f2", "f3", "polinomio"],
            state="readonly",
            width=12
        )
        self.combo_funcao.current(0)
        self.combo_funcao.grid(row=0, column=1, padx=4)
        self.combo_funcao.bind("<<ComboboxSelected>>", self.atualizarEstadoCoeficientes)

        self.entradas_coef = []
        for i in range(5):
            tk.Label(self.frame_controles, text=f"c{i}:").grid(row=0, column=2 + i * 2, sticky="e", padx=2)
            entrada = tk.Entry(self.frame_controles, width=6)
            entrada.insert(0, "0")
            entrada.grid(row=0, column=3 + i * 2, padx=2)
            self.entradas_coef.append(entrada)

        # Controles opcionais de domínio (x inicial, x final, incremento)
        tk.Label(self.frame_controles, text="x inicial:").grid(row=1, column=0, sticky="e", padx=4, pady=6)
        self.entrada_xmin = tk.Entry(self.frame_controles, width=8)
        self.entrada_xmin.insert(0, "-100")
        self.entrada_xmin.grid(row=1, column=1, sticky="w", padx=4, pady=6)

        tk.Label(self.frame_controles, text="x final:").grid(row=1, column=2, sticky="e", padx=2)
        self.entrada_xmax = tk.Entry(self.frame_controles, width=8)
        self.entrada_xmax.insert(0, "100")
        self.entrada_xmax.grid(row=1, column=3, columnspan=2, sticky="w", padx=2)

        tk.Label(self.frame_controles, text="incremento:").grid(row=1, column=5, columnspan=2, sticky="e", padx=2)
        self.entrada_passo = tk.Entry(self.frame_controles, width=8)
        self.entrada_passo.insert(0, "1")
        self.entrada_passo.grid(row=1, column=7, columnspan=2, sticky="w", padx=2)

        self.botao_desenhar = tk.Button(
            self.frame_controles,
            text="Desenhar",
            command=self.desenharGrafico,
            width=12
        )
        self.botao_desenhar.grid(row=1, column=9, columnspan=3, padx=6)

        self.status = tk.Label(self.janela, text="", fg="red")
        self.status.pack()

        self.canvas = tk.Canvas(
            self.janela,
            width=self.largura,
            height=self.altura,
            bg="white",
            highlightthickness=1,
            highlightbackground="#cccccc"
        )
        self.canvas.pack(padx=10, pady=(0, 10))

        self.atualizarEstadoCoeficientes()

    def atualizarEstadoCoeficientes(self, evento=None):
        """Habilita as caixas c0..c4 apenas quando 'polinomio' estiver selecionado"""
        estado = tk.NORMAL if self.combo_funcao.get() == "polinomio" else tk.DISABLED
        for entrada in self.entradas_coef:
            entrada.config(state=estado)

    def calcularPontos(self):
        """Simula valores de x no intervalo informado e retorna lista de tuplas (x, y)"""
        x_ini = float(self.entrada_xmin.get())
        x_fim = float(self.entrada_xmax.get())
        passo = float(self.entrada_passo.get())

        if passo <= 0 or x_fim <= x_ini:
            raise ValueError("Intervalo ou incremento inválido.")

        escolha = self.combo_funcao.get()
        coefs = [float(e.get()) for e in self.entradas_coef] if escolha == "polinomio" else []

        pontos = []
        x = x_ini
        while x <= x_fim + 1e-9:
            if escolha == "f1":
                y = self.funcoes.f1(x)
            elif escolha == "f2":
                y = self.funcoes.f2(x)
            elif escolha == "f3":
                y = self.funcoes.f3(x)
            else:
                y = self.funcoes.polinomio(coefs[0], coefs[1], coefs[2], coefs[3], coefs[4], x)
            pontos.append((x, y))
            x += passo
        return pontos

    def desenharGrafico(self):
        """Plota os pontos calculados no canvas ajustando a escala automaticamente"""
        self.canvas.delete("all")
        self.status.config(text="")

        try:
            pontos = self.calcularPontos()
        except ValueError as erro:
            self.status.config(text=f"Erro nos parâmetros: {erro}")
            return

        if len(pontos) < 2:
            self.status.config(text="Pontos insuficientes para desenhar o gráfico.")
            return

        xs = [p[0] for p in pontos]
        ys = [p[1] for p in pontos]
        min_x, max_x = min(xs), max(xs)
        min_y, max_y = min(ys), max(ys)

        if max_y == min_y:
            min_y -= 1.0
            max_y += 1.0

        m = self.margem
        area_w = self.largura - 2 * m
        area_h = self.altura - 2 * m

        def mapX(x):
            return m + ((x - min_x) / (max_x - min_x)) * area_w

        def mapY(y):
            return (self.altura - m) - ((y - min_y) / (max_y - min_y)) * area_h

        # Moldura do gráfico
        self.canvas.create_rectangle(m, m, self.largura - m, self.altura - m, outline="#dddddd")

        # Eixo X (y = 0) e Eixo Y (x = 0) se estiverem no intervalo
        if min_y <= 0 <= max_y:
            y0 = mapY(0)
            self.canvas.create_line(m, y0, self.largura - m, y0, fill="#888888", dash=(4, 2))
        if min_x <= 0 <= max_x:
            x0 = mapX(0)
            self.canvas.create_line(x0, m, x0, self.altura - m, fill="#888888", dash=(4, 2))

        # Rótulos de escala
        self.canvas.create_text(m, self.altura - m + 15, text=f"{min_x:.1f}", anchor="w", font=("Arial", 8))
        self.canvas.create_text(self.largura - m, self.altura - m + 15, text=f"{max_x:.1f}", anchor="e", font=("Arial", 8))
        self.canvas.create_text(m - 5, m, text=f"{max_y:.2g}", anchor="e", font=("Arial", 8))
        self.canvas.create_text(m - 5, self.altura - m, text=f"{min_y:.2g}", anchor="e", font=("Arial", 8))

        # Curva da função
        coords = []
        for x, y in pontos:
            coords.extend([mapX(x), mapY(y)])
        self.canvas.create_line(*coords, fill="#1f77b4", width=2, tags="curva")

    def iniciar(self):
        self.janela.mainloop()
