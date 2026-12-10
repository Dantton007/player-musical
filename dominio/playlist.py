from tads.lista_encadeada import ListaEncadeada
from tads.lista_dupla import ListaDupla


class Playlist:
    def __init__(self, nome):
        if not nome.strip():
            raise ValueError('Nome vazio')
        self.nome = nome
        self.faixas = ListaEncadeada()

    def adicionar(self, faixa, indice=None):
        self.faixas.inserir(faixa, indice)

    def remover(self, indice):
        return self.faixas.remover(indice)

    def preparar_reproducao(self):
        dupla = ListaDupla()
        for faixa in self.faixas:
            dupla.inserir(faixa)
        return dupla
