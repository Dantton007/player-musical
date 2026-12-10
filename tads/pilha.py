from tads.lista_encadeada import ListaEncadeada


class Pilha:
    def __init__(self):
        self.lista = ListaEncadeada()

    def empilhar(self, valor):
        """Pré: nenhuma. Pós: valor fica no topo."""
        self.lista.inserir(valor, 0)

    def desempilhar(self):
        """Pré: pilha não vazia. Pós: remove e retorna o topo."""
        if not self.lista:
            raise IndexError('Pilha vazia')
        return self.lista.remover(0)

    def topo(self):
        """Pré: pilha não vazia. Pós: retorna topo sem remover."""
        if not self.lista:
            raise IndexError('Pilha vazia')
        return self.lista.inicio.valor

    def __len__(self):
        return len(self.lista)

    def __iter__(self):
        return iter(self.lista)
