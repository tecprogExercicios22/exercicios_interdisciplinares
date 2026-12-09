class ListNode():
    """Representa um nó de uma lista simplesmente encadeada"""
    def __init__(self, nome: str):
        self.nome = nome
        self.prox = None


class ListOperation():
    """Operações básicas (add, remove e print) sobre uma lista encadeada"""
    def __init__(self):
        self.inicio = None

    def add(self, n: ListNode, ant=None):
        """Adiciona o nó n após o nó ant (ou no início se ant for None ou 0)"""
        if ant is None or ant == 0:
            n.prox = self.inicio
            self.inicio = n
        else:
            n.prox = ant.prox
            ant.prox = n

    def remove(self, n: ListNode) -> bool:
        """Remove o nó n da lista encadeada"""
        if self.inicio is None:
            return False

        if self.inicio is n:
            self.inicio = self.inicio.prox
            n.prox = None
            return True

        atual = self.inicio
        while atual.prox is not None:
            if atual.prox is n:
                atual.prox = n.prox
                n.prox = None
                return True
            atual = atual.prox
        return False

    def print(self):
        """Percorre a lista e imprime o nome de cada nó"""
        atual = self.inicio
        elementos = []
        while atual is not None:
            elementos.append(atual.nome)
            atual = atual.prox
        print(" -> ".join(elementos) if elementos else "(lista vazia)")
