import tkinter as tk
from random import randint

class JogoMemoria():
    """Jogo da memória gráfico com 5 botões e sequência progressiva"""
    def __init__(self):
        self.sequencia = []
        self.indice_jogador = 0
        self.exibindo = False
        self.jogo_ativo = False
        self.id_agendamento = None

        self.janela = tk.Tk()
        self.janela.title("Jogo da Memória")
        self.janela.resizable(False, False)

        self.status = tk.Label(
            self.janela,
            text="Observe a sequência...",
            font=("Arial", 12, "bold"),
            pady=10
        )
        self.status.pack()

        self.visor = tk.Label(
            self.janela,
            text="-",
            font=("Arial", 32, "bold"),
            width=6,
            height=2,
            bg="#f0f0f0",
            relief="sunken"
        )
        self.visor.pack(pady=10)

        self.frame_botoes = tk.Frame(self.janela, padx=15, pady=10)
        self.frame_botoes.pack()

        self.botoes = []
        for numero in range(1, 6):
            botao = tk.Button(
                self.frame_botoes,
                text=str(numero),
                font=("Arial", 14, "bold"),
                width=4,
                height=2,
                command=lambda n=numero: self.verificarJogada(n)
            )
            botao.grid(row=0, column=numero - 1, padx=5)
            self.botoes.append(botao)

        self.botao_reiniciar = tk.Button(
            self.janela,
            text="Novo Jogo",
            command=self.iniciarJogo,
            pady=5
        )
        self.botao_reiniciar.pack(pady=10)

    def cancelarAgendamento(self):
        """Cancela qualquer exibição pendente na fila de eventos"""
        if self.id_agendamento is not None:
            self.janela.after_cancel(self.id_agendamento)
            self.id_agendamento = None

    def habilitarBotoes(self, ativo: bool):
        """Habilita ou desabilita os 5 botões numéricos"""
        estado = tk.NORMAL if ativo else tk.DISABLED
        for botao in self.botoes:
            botao.config(state=estado)

    def iniciarJogo(self):
        """Reinicia a sequência e inicia uma nova partida"""
        self.cancelarAgendamento()
        self.sequencia = []
        self.indice_jogador = 0
        self.jogo_ativo = True
        self.novaRodada()

    def novaRodada(self):
        """Sorteia um novo elemento para a sequência e inicia a exibição"""
        self.sequencia.append(randint(1, 5))
        self.indice_jogador = 0
        self.exibindo = True
        self.habilitarBotoes(False)
        self.visor.config(text="-", fg="black")
        self.status.config(
            text=f"Rodada {len(self.sequencia)}: Observe a sequência...",
            fg="blue"
        )
        self.id_agendamento = self.janela.after(600, lambda: self.exibirPasso(0))

    def exibirPasso(self, indice: int):
        """Exibe o item atual da sequência no visor"""
        if indice >= len(self.sequencia):
            self.exibindo = False
            self.visor.config(text="?", fg="black")
            self.status.config(
                text=f"Rodada {len(self.sequencia)}: Sua vez! Repita a sequência.",
                fg="green"
            )
            self.habilitarBotoes(True)
            self.id_agendamento = None
            return

        numero = self.sequencia[indice]
        self.visor.config(text=str(numero), fg="blue")
        self.id_agendamento = self.janela.after(
            700,
            lambda: self.pausarVisor(indice + 1)
        )

    def pausarVisor(self, proximo_indice: int):
        """Limpa brevemente o visor entre itens consecutivos da sequência"""
        self.visor.config(text="", fg="black")
        self.id_agendamento = self.janela.after(
            250,
            lambda: self.exibirPasso(proximo_indice)
        )

    def verificarJogada(self, numero: int):
        """Valida o botão clicado pelo usuário em relação à sequência sorteada"""
        if not self.jogo_ativo or self.exibindo:
            return

        if numero == self.sequencia[self.indice_jogador]:
            self.visor.config(text=str(numero), fg="green")
            self.indice_jogador += 1

            if self.indice_jogador == len(self.sequencia):
                self.habilitarBotoes(False)
                self.status.config(text="Sequência correta! Próxima rodada...", fg="green")
                self.id_agendamento = self.janela.after(800, self.novaRodada)
        else:
            self.jogo_ativo = False
            self.habilitarBotoes(False)
            self.visor.config(text="X", fg="red")
            acertos = len(self.sequencia) - 1
            self.status.config(
                text=f"Fim de jogo! Esperado: {self.sequencia[self.indice_jogador]}. Rodadas vencidas: {acertos}",
                fg="red"
            )

    def iniciar(self):
        """Inicia o jogo e o loop principal da janela"""
        self.iniciarJogo()
        self.janela.mainloop()
