from tads.lista_encadeada import ListaEncadeada


class Conjunto:
    def __init__(self):
        self.lista = ListaEncadeada()

    def pertence(self, valor):
        """Pré: valor comparável. Pós: informa se está presente."""
        return self.lista.buscar(valor) != -1

    def inserir(self, valor):
        """Pré: valor comparável. Pós: valor presente uma única vez."""
        if not self.pertence(valor):
            self.lista.inserir(valor)

    def remover(self, valor):
        """Pré: elemento existente. Pós: elemento ausente."""
        indice = self.lista.buscar(valor)
        if indice == -1:
            raise KeyError(valor)
        self.lista.remover(indice)

    def uniao(self, outro):
        """Pré: outro Conjunto. Pós: retorna novo conjunto com todos os elementos."""
        resultado = Conjunto()
        for grupo in (self, outro):
            for valor in grupo:
                resultado.inserir(valor)
        return resultado

    def intersecao(self, outro):
        """Pré: outro Conjunto. Pós: retorna elementos comuns."""
        resultado = Conjunto()
        for valor in self:
            if outro.pertence(valor):
                resultado.inserir(valor)
        return resultado

    def diferenca(self, outro):
        """Pré: outro Conjunto. Pós: retorna elementos exclusivos de self."""
        resultado = Conjunto()
        for valor in self:
            if not outro.pertence(valor):
                resultado.inserir(valor)
        return resultado

    def __len__(self):
        return len(self.lista)

    def __iter__(self):
        return iter(self.lista)
