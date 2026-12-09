import tkinter as tk
from random import randint
from time import perf_counter

class Reflexos():
    """Janela gráfica para medir o tempo de reflexo do usuário ao clicar em um alvo"""
    def __init__(self, largura=600, altura=400, raio=25):
        self.largura = largura
        self.altura = altura
        self.raio = raio

        self.alvo_x = 0
        self.alvo_y = 0
        self.inicio = 0.0
        self.alvo_visivel = False
        self.em_andamento = False
        self.id_agendamento = None

        self.janela = tk.Tk()
        self.janela.title("Teste de Reflexos")
        self.janela.resizable(False, False)

        self.mensagem = tk.Label(
            self.janela,
            text="Prepare-se... Aguarde o alvo aparecer!",
            font=("Arial", 12, "bold"),
            pady=10
        )
        self.mensagem.pack()

        self.area_desenho = tk.Canvas(
            self.janela,
            width=self.largura,
            height=self.altura,
            bg="white",
            highlightthickness=1,
            highlightbackground="#cccccc"
        )
        self.area_desenho.pack(padx=10)
        self.area_desenho.bind("<Button-1>", self.verificarClique)

        self.botao_reiniciar = tk.Button(
            self.janela,
            text="Jogar Novamente",
            command=self.iniciarRodada,
            pady=5
        )
        self.botao_reiniciar.pack(pady=10)

    def iniciarRodada(self):
        """Reinicia o estado da área de desenho e agenda o aparecimento do alvo"""
        if self.id_agendamento is not None:
            self.janela.after_cancel(self.id_agendamento)
            self.id_agendamento = None

        self.area_desenho.delete("all")
        self.alvo_visivel = False
        self.em_andamento = True
        self.mensagem.config(text="Prepare-se... Aguarde o alvo aparecer!", fg="black")

        tempo_espera = randint(1000, 5000)
        self.id_agendamento = self.janela.after(tempo_espera, self.exibirAlvo)

    def exibirAlvo(self):
        """Desenha o alvo circular em posição aleatória e inicia a contagem de tempo"""
        self.id_agendamento = None
        margem = self.raio + 10
        self.alvo_x = randint(margem, self.largura - margem)
        self.alvo_y = randint(margem, self.altura - margem)

        self.area_desenho.create_oval(
            self.alvo_x - self.raio,
            self.alvo_y - self.raio,
            self.alvo_x + self.raio,
            self.alvo_y + self.raio,
            fill="red",
            outline="darkred",
            width=2,
            tags="alvo"
        )

        self.alvo_visivel = True
        self.inicio = perf_counter()
        self.mensagem.config(text="AGORA! Clique no alvo!", fg="blue")

    def calcularDistancia(self, x, y) -> float:
        """Calcula a distância euclidiana entre o clique e o centro do alvo"""
        return ((x - self.alvo_x) ** 2 + (y - self.alvo_y) ** 2) ** 0.5

    def verificarClique(self, evento):
        """Verifica se o usuário acertou o alvo, errou ou clicou antes da hora"""
        if not self.em_andamento:
            return

        if not self.alvo_visivel:
            if self.id_agendamento is not None:
                self.janela.after_cancel(self.id_agendamento)
                self.id_agendamento = None
            self.em_andamento = False
            self.mensagem.config(
                text="Erro! Você clicou antes do alvo aparecer.",
                fg="red"
            )
            return

        tempo_reacao = perf_counter() - self.inicio
        distancia = self.calcularDistancia(evento.x, evento.y)

        self.alvo_visivel = False
        self.em_andamento = False

        if distancia <= self.raio:
            self.area_desenho.itemconfig("alvo", fill="green", outline="darkgreen")
            self.mensagem.config(
                text=f"Acertou! Tempo decorrido: {tempo_reacao:.3f}s ({tempo_reacao * 1000:.0f} ms)",
                fg="green"
            )
        else:
            self.area_desenho.create_oval(
                evento.x - 4,
                evento.y - 4,
                evento.x + 4,
                evento.y + 4,
                fill="black"
            )
            self.mensagem.config(
                text="Erro! Você clicou fora do alvo.",
                fg="red"
            )

    def iniciar(self):
        """Inicia a primeira rodada e executa o loop principal da janela"""
        self.iniciarRodada()
        self.janela.mainloop()
