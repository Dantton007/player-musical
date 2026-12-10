from tads.fila import Fila
from tads.pilha import Pilha
from tads.conjunto import Conjunto


class Grafo:
    def __init__(self, quantidade):
        if quantidade < 0:
            raise ValueError('Quantidade inválida')
        self.quantidade = quantidade
        self.matriz = [[0.0] * quantidade for _ in range(quantidade)]

    def validar(self, i):
        if not 0 <= i < self.quantidade:
            raise IndexError('Vértice inválido')

    def conectar(self, a, b, peso):
        """Pré: vértices válidos e peso entre 0 e 1. Pós: conexão simétrica."""
        self.validar(a)
        self.validar(b)
        if not 0 <= peso <= 1:
            raise ValueError('Peso inválido')
        self.matriz[a][b] = self.matriz[b][a] = peso

    def bfs(self, origem, limite=0.5, filtro=lambda i: True):
        """Pré: origem válida. Pós: visita alcançáveis por distância em arestas."""
        self.validar(origem)
        fila = Fila()
        visitados = Conjunto()
        fila.enfileirar(origem)
        visitados.inserir(origem)
        while fila:
            atual = fila.desenfileirar()
            yield atual
            for i in range(self.quantidade):
                if self.matriz[atual][i] >= limite and self.matriz[atual][i] > 0 and filtro(i) and not visitados.pertence(i):
                    fila.enfileirar(i)
                    visitados.inserir(i)

    def dfs(self, origem, limite=0.5, filtro=lambda i: True):
        """Pré: origem válida. Pós: visita alcançáveis em profundidade."""
        self.validar(origem)
        pilha = Pilha()
        visitados = Conjunto()
        pilha.empilhar(origem)
        while pilha:
            atual = pilha.desempilhar()
            if visitados.pertence(atual):
                continue
            visitados.inserir(atual)
            yield atual
            for i in range(self.quantidade - 1, -1, -1):
                if self.matriz[atual][i] >= limite and self.matriz[atual][i] > 0 and filtro(i) and not visitados.pertence(i):
                    pilha.empilhar(i)
