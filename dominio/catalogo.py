from tads.lista_estatica import ListaEstatica
from tads.arvore_bst import BST
from tads.tabela_hash import TabelaHash
from algoritmos.ordenacao import ALGORITMOS, merge_sort
from algoritmos.busca import sequencial, binaria
from dominio.musica import Musica, chave_titulo


class Catalogo:
    def __init__(self, capacidade=200):
        self.faixas = ListaEstatica(capacidade)
        self.arvore = BST()
        self.hash = TabelaHash(capacidade * 2 + 1)

    def incluir(self, musica):
        chave = chave_titulo(musica)
        if self.hash.buscar(chave) is not None:
            raise ValueError('Título já cadastrado')
        self.faixas.inserir(musica)
        self.arvore.inserir(chave, musica)
        self.hash.inserir(chave, musica)

    def excluir(self, titulo):
        chave = titulo.strip().casefold()
        for i, faixa in enumerate(self.faixas):
            if chave_titulo(faixa) == chave:
                self.faixas.remover(i)
                self.arvore.remover(chave)
                self.hash.remover(chave)
                return faixa
        raise KeyError(titulo)

    def alterar(self, titulo, musica):
        chave = titulo.strip().casefold()
        nova_chave = chave_titulo(musica)
        if nova_chave != chave and self.hash.buscar(nova_chave) is not None:
            raise ValueError('Título já cadastrado')
        for i, faixa in enumerate(self.faixas):
            if chave_titulo(faixa) == chave:
                self.faixas.atualizar(i, musica)
                self.arvore.remover(chave)
                self.hash.remover(chave)
                self.arvore.inserir(nova_chave, musica)
                self.hash.inserir(nova_chave, musica)
                return faixa
        raise KeyError(titulo)

    def ordenar(self, campo='titulo', algoritmo=3):
        if campo not in ('titulo', 'artista', 'duracao') or not 1 <= algoritmo <= 5:
            raise ValueError('Campo ou algoritmo inválido')
        copia = ListaEstatica(max(1, len(self.faixas)))
        for faixa in self.faixas:
            copia.inserir(faixa)
        def chave(m):
            valor = getattr(m, campo)
            return valor.casefold() if isinstance(valor, str) else valor
        ALGORITMOS[algoritmo - 1](copia, chave)
        return copia

    def buscar(self, titulo, metodo=4):
        chave = titulo.strip().casefold()
        if metodo == 1:
            return sequencial(self.faixas, chave, chave_titulo)
        if metodo == 2:
            return binaria(self.ordenar('titulo', 5), chave, chave_titulo)
        if metodo == 3:
            return self.arvore.buscar(chave)
        if metodo == 4:
            return self.hash.buscar(chave)
        raise ValueError('Método inválido')

    def trecho(self, texto):
        if not texto.strip():
            raise ValueError('Digite um trecho')
        for faixa in self.faixas:
            if texto.strip().casefold() in chave_titulo(faixa):
                yield faixa


def catalogo_inicial():
    catalogo = Catalogo()
    dados = (
        ('Midnight Dreams', 'Neon Waves', 'Eletrônica', 222, 2025),
        ('Night Drive', 'Neon Waves', 'Eletrônica', 195, 2024),
        ('Digital Horizon', 'Circuito Azul', 'Eletrônica', 215, 2026),
        ('Sol de Outubro', 'Maré Clara', 'MPB', 201, 2023),
        ('Céu de Papel', 'Maré Clara', 'MPB', 180, 2024),
        ('Vento do Sul', 'Luna Prado', 'MPB', 240, 2025),
        ('Cidade Vazia', 'Rota Zero', 'Rock', 234, 2024),
        ('Sem Freio', 'Rota Zero', 'Rock', 192, 2025),
        ('Último Farol', 'Horizonte Cinza', 'Rock', 210, 2026),
        ('Chuva Neon', 'Vila Lunar', 'Pop', 205, 2026),
        ('Outra Estação', 'Vila Lunar', 'Pop', 186, 2025),
        ('Luz no Escuro', 'Luna Prado', 'Pop', 220, 2024),
    )
    for registro in dados:
        catalogo.incluir(Musica(*registro))
    return catalogo
