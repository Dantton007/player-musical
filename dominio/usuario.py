from tads.conjunto import Conjunto


class Usuario:
    def __init__(self, nome):
        self.nome = nome
        self.favoritos = Conjunto()

    def favoritar(self, tipo, nome):
        if tipo not in ('genero', 'artista') or not nome.strip():
            raise ValueError('Preferência inválida')
        self.favoritos.inserir((tipo, nome.strip().casefold()))

    def desfavoritar(self, tipo, nome):
        self.favoritos.remover((tipo, nome.strip().casefold()))


def jaccard(a, b):
    uniao = a.uniao(b)
    return len(a.intersecao(b)) / len(uniao) if len(uniao) else 0.0
