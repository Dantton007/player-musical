from tads.grafo import Grafo


def similaridade(a, b):
    valor = 0.0
    if a.genero.casefold() == b.genero.casefold():
        valor += 0.6
    if a.artista.casefold() == b.artista.casefold():
        valor += 0.3
    if abs(a.ano - b.ano) <= 2:
        valor += 0.1
    return min(1.0, round(valor, 2))


class Recomendador:
    def __init__(self, catalogo):
        self.faixas = catalogo.faixas
        self.grafo = Grafo(len(self.faixas))
        for i in range(len(self.faixas)):
            self.grafo.conectar(i, i, 1.0)
            for j in range(i + 1, len(self.faixas)):
                self.grafo.conectar(i, j, similaridade(self.faixas[i], self.faixas[j]))

    def indice(self, faixa):
        for i, item in enumerate(self.faixas):
            if item == faixa:
                return i
        raise ValueError('Faixa ausente no catálogo')

    def recomendar(self, faixa):
        origem = self.indice(faixa)
        for i in self.grafo.bfs(origem):
            if i != origem:
                yield self.faixas[i]

    def explorar_genero(self, faixa):
        origem = self.indice(faixa)
        genero = faixa.genero.casefold()
        for i in self.grafo.dfs(origem, filtro=lambda j: self.faixas[j].genero.casefold() == genero):
            yield self.faixas[i]

    def por_gosto(self, usuario):
        for faixa in self.faixas:
            if usuario.favoritos.pertence(('genero', faixa.genero.casefold())) or usuario.favoritos.pertence(('artista', faixa.artista.casefold())):
                yield faixa
