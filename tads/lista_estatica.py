class ListaEstatica:
    def __init__(self, capacidade):
        if capacidade < 1:
            raise ValueError('Capacidade inválida')
        self.dados = [None] * capacidade
        self.tamanho = 0

    def inserir(self, valor, indice=None):
        """Pré: há espaço e índice válido. Pós: valor inserido na posição."""
        if indice is None:
            indice = self.tamanho
        if self.tamanho == len(self.dados):
            raise OverflowError('Lista cheia')
        if not 0 <= indice <= self.tamanho:
            raise IndexError('Índice inválido')
        for i in range(self.tamanho, indice, -1):
            self.dados[i] = self.dados[i - 1]
        self.dados[indice] = valor
        self.tamanho += 1

    def remover(self, indice):
        """Pré: índice existente. Pós: elemento retirado e tamanho reduzido."""
        valor = self.consultar(indice)
        for i in range(indice, self.tamanho - 1):
            self.dados[i] = self.dados[i + 1]
        self.tamanho -= 1
        self.dados[self.tamanho] = None
        return valor

    def consultar(self, indice):
        """Pré: índice existente. Pós: retorna o valor sem alterar a lista."""
        if not 0 <= indice < self.tamanho:
            raise IndexError('Índice inválido')
        return self.dados[indice]

    def atualizar(self, indice, valor):
        """Pré: índice existente. Pós: substitui o valor."""
        self.consultar(indice)
        self.dados[indice] = valor

    def __len__(self):
        return self.tamanho

    def __getitem__(self, indice):
        return self.consultar(indice)

    def __setitem__(self, indice, valor):
        self.atualizar(indice, valor)

    def __iter__(self):
        for i in range(self.tamanho):
            yield self.dados[i]
