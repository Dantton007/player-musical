class NoDuplo:
    def __init__(self, valor):
        self.valor = valor
        self.anterior = None
        self.proximo = None


class ListaDupla:
    def __init__(self):
        self.inicio = None
        self.fim = None
        self.atual = None

    def inserir(self, valor):
        """Pré: nenhuma. Pós: nó anexado ao final nos dois sentidos."""
        novo = NoDuplo(valor)
        novo.anterior = self.fim
        if self.fim is None:
            self.inicio = self.atual = novo
        else:
            self.fim.proximo = novo
        self.fim = novo

    def proxima(self):
        """Pré: existe próxima faixa. Pós: cursor avançado."""
        if self.atual is None or self.atual.proximo is None:
            raise IndexError('Fim da playlist')
        self.atual = self.atual.proximo
        return self.atual.valor

    def anterior(self):
        """Pré: existe faixa anterior. Pós: cursor recuado."""
        if self.atual is None or self.atual.anterior is None:
            raise IndexError('Início da playlist')
        self.atual = self.atual.anterior
        return self.atual.valor

    def __iter__(self):
        no = self.inicio
        while no:
            yield no.valor
            no = no.proximo
