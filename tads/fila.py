from tads.lista_encadeada import ListaEncadeada


class Fila:
    def __init__(self):
        self.lista = ListaEncadeada()

    def enfileirar(self, valor):
        """Pré: nenhuma. Pós: valor colocado no fim da fila."""
        self.lista.inserir(valor)

    def desenfileirar(self):
        """Pré: fila não vazia. Pós: primeiro valor retirado."""
        if not self.lista:
            raise IndexError('Fila vazia')
        return self.lista.remover(0)

    def __len__(self):
        return len(self.lista)

    def __iter__(self):
        return iter(self.lista)
