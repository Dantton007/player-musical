class No:
    def __init__(self, valor):
        self.valor = valor
        self.proximo = None


class ListaEncadeada:
    def __init__(self):
        self.inicio = None
        self.fim = None
        self.tamanho = 0

    def inserir(self, valor, indice=None):
        """Pré: índice de 0 até tamanho. Pós: nó inserido na posição."""
        if indice is None:
            indice = self.tamanho
        if not 0 <= indice <= self.tamanho:
            raise IndexError('Índice inválido')
        novo = No(valor)
        if indice == 0:
            novo.proximo = self.inicio
            self.inicio = novo
        elif indice == self.tamanho:
            self.fim.proximo = novo
        else:
            anterior = self.inicio
            for _ in range(indice - 1):
                anterior = anterior.proximo
            novo.proximo = anterior.proximo
            anterior.proximo = novo
        if indice == self.tamanho:
            self.fim = novo
        self.tamanho += 1

    def remover(self, indice=0):
        """Pré: índice existente. Pós: nó retirado e referências atualizadas."""
        if not 0 <= indice < self.tamanho:
            raise IndexError('Índice inválido')
        anterior = None
        atual = self.inicio
        for _ in range(indice):
            anterior = atual
            atual = atual.proximo
        if anterior is None:
            self.inicio = atual.proximo
        else:
            anterior.proximo = atual.proximo
        if atual is self.fim:
            self.fim = anterior
        self.tamanho -= 1
        return atual.valor

    def buscar(self, valor):
        """Pré: nenhuma. Pós: retorna índice ou -1, sem modificar a lista."""
        for i, item in enumerate(self):
            if item == valor:
                return i
        return -1

    def __len__(self):
        return self.tamanho

    def __iter__(self):
        atual = self.inicio
        while atual is not None:
            yield atual.valor
            atual = atual.proximo
