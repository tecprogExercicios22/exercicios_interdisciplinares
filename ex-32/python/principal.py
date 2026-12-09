from collections import deque
from time import perf_counter
from lista_encadeada import ListNode, ListOperation

class Principal():
    """Classe principal para testar ListOperation e comparar desempenho com collections.deque"""
    def __init__(self, total_benchmark=5000):
        self.lista = ListOperation()
        self.total_benchmark = total_benchmark

    def demonstrarOperacoes(self):
        print("=== Demonstração da Lista Encadeada ===")
        n1 = ListNode("Primeiro")
        n2 = ListNode("Segundo")
        n3 = ListNode("Terceiro")
        n4 = ListNode("Meio")

        self.lista.add(n1, 0)
        self.lista.add(n2, n1)
        self.lista.add(n3, n2)
        self.lista.add(n4, n1)
        print("Após inserções:")
        self.lista.print()

        self.lista.remove(n4)
        print("Após remover 'Meio':")
        self.lista.print()

        self.lista.remove(n1)
        print("Após remover 'Primeiro':")
        self.lista.print()

    def compararDesempenho(self):
        n = self.total_benchmark
        print(f"\n=== Comparação de Desempenho ({n} inserções no início e remoções) ===")

        # Lista encadeada manual (ListOperation)
        lista_manual = ListOperation()
        nos = [ListNode(f"No-{i}") for i in range(n)]

        inicio = perf_counter()
        for no in nos:
            lista_manual.add(no, 0)
        for no in reversed(nos):
            lista_manual.remove(no)
        tempo_manual = perf_counter() - inicio

        # Lista encadeada nativa do Python (collections.deque)
        lista_deque = deque()
        itens = [f"No-{i}" for i in range(n)]

        inicio = perf_counter()
        for item in itens:
            lista_deque.appendleft(item)
        for _ in range(n):
            lista_deque.popleft()
        tempo_deque = perf_counter() - inicio

        print(f"ListOperation (manual):  {tempo_manual:.6f}s")
        print(f"collections.deque:       {tempo_deque:.6f}s")
        if tempo_deque > 0:
            print(f"Razão (manual / deque):  {tempo_manual / tempo_deque:.2f}x")

    def executar(self):
        self.demonstrarOperacoes()
        self.compararDesempenho()
