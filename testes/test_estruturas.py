import unittest
from tads.lista_estatica import ListaEstatica
from tads.lista_encadeada import ListaEncadeada
from tads.lista_dupla import ListaDupla
from tads.pilha import Pilha
from tads.fila import Fila
from tads.arvore_bst import BST
from tads.tabela_hash import TabelaHash
from tads.grafo import Grafo
from tads.conjunto import Conjunto
from algoritmos.ordenacao import ALGORITMOS
from dominio.catalogo import catalogo_inicial
from dominio.player import Player
from dominio.playlist import Playlist
from dominio.recomendacao import Recomendador
from dominio.usuario import Usuario, jaccard


class TestListaEstatica(unittest.TestCase):
    def test_limites(self):
        lista = ListaEstatica(2)
        with self.assertRaises(IndexError):
            lista.consultar(0)
        lista.inserir(2)
        lista.inserir(1, 0)
        with self.assertRaises(OverflowError):
            lista.inserir(3)
        lista.atualizar(1, 4)
        self.assertEqual(tuple(lista), (1, 4))
        self.assertEqual(lista.remover(0), 1)
        self.assertEqual(tuple(lista), (4,))


class TestListaEncadeada(unittest.TestCase):
    def test_posicoes(self):
        lista = ListaEncadeada()
        with self.assertRaises(IndexError):
            lista.remover()
        lista.inserir(1)
        lista.inserir(3)
        lista.inserir(2, 1)
        lista.inserir(0, 0)
        self.assertEqual(tuple(lista), (0, 1, 2, 3))
        self.assertEqual(lista.buscar(9), -1)
        self.assertEqual(lista.remover(3), 3)
        self.assertEqual(lista.fim.valor, 2)
        lista.remover(0)
        lista.remover(0)
        lista.remover(0)
        self.assertIsNone(lista.fim)
        self.assertIsNone(lista.inicio)


class TestListaDupla(unittest.TestCase):
    def test_navegar(self):
        lista = ListaDupla()
        with self.assertRaises(IndexError):
            lista.proxima()
        lista.inserir('A')
        lista.inserir('B')
        self.assertEqual(lista.proxima(), 'B')
        with self.assertRaises(IndexError):
            lista.proxima()
        self.assertEqual(lista.anterior(), 'A')
        with self.assertRaises(IndexError):
            lista.anterior()


class TestPilhaFila(unittest.TestCase):
    def test_pilha(self):
        pilha = Pilha()
        with self.assertRaises(IndexError):
            pilha.desempilhar()
        pilha.empilhar(1)
        pilha.empilhar(2)
        self.assertEqual(pilha.topo(), 2)
        self.assertEqual(pilha.desempilhar(), 2)
        self.assertEqual(pilha.desempilhar(), 1)

    def test_fila(self):
        fila = Fila()
        with self.assertRaises(IndexError):
            fila.desenfileirar()
        fila.enfileirar(1)
        fila.enfileirar(2)
        self.assertEqual(fila.desenfileirar(), 1)
        self.assertEqual(fila.desenfileirar(), 2)


class TestBST(unittest.TestCase):
    def test_percursos_remocao(self):
        arvore = BST()
        for i in (4, 2, 6, 1, 3, 5, 7):
            arvore.inserir(i, i)
        self.assertEqual(tuple(arvore.percorrer()), (1, 2, 3, 4, 5, 6, 7))
        self.assertEqual(tuple(arvore.percorrer('pre')), (4, 2, 1, 3, 6, 5, 7))
        self.assertEqual(tuple(arvore.percorrer('pos')), (1, 3, 2, 5, 7, 6, 4))
        arvore.remover(4)
        self.assertIsNone(arvore.buscar(4))
        self.assertEqual(tuple(arvore.percorrer()), (1, 2, 3, 5, 6, 7))
        with self.assertRaises(KeyError):
            arvore.remover(99)

    def test_altura(self):
        arvore = BST()
        self.assertEqual(arvore.altura(), 0)
        for i in range(20):
            arvore.inserir(i, i)
        self.assertEqual(arvore.altura(), 20)


class TestHash(unittest.TestCase):
    def test_colisao(self):
        tabela = TabelaHash(1)
        tabela.inserir('a', 1)
        tabela.inserir('b', 2)
        self.assertEqual(tabela.buscar('a'), 1)
        tabela.remover('a')
        self.assertIsNone(tabela.buscar('a'))
        self.assertEqual(tabela.buscar('b'), 2)
        with self.assertRaises(KeyError):
            tabela.remover('x')


class TestGrafo(unittest.TestCase):
    def test_percursos(self):
        grafo = Grafo(5)
        for a, b in ((0, 1), (0, 2), (1, 3), (2, 4)):
            grafo.conectar(a, b, 1)
        self.assertEqual(tuple(grafo.bfs(0)), (0, 1, 2, 3, 4))
        self.assertEqual(tuple(grafo.dfs(0)), (0, 1, 3, 2, 4))
        with self.assertRaises(IndexError):
            tuple(grafo.bfs(5))


class TestConjunto(unittest.TestCase):
    def test_operacoes(self):
        a, b = Conjunto(), Conjunto()
        for valor in (1, 2, 2):
            a.inserir(valor)
        for valor in (2, 3):
            b.inserir(valor)
        self.assertEqual(tuple(a.uniao(b)), (1, 2, 3))
        self.assertEqual(tuple(a.intersecao(b)), (2,))
        self.assertEqual(tuple(a.diferenca(b)), (1,))
        a.remover(1)
        with self.assertRaises(KeyError):
            a.remover(1)


class TestAlgoritmos(unittest.TestCase):
    def test_ordenacoes(self):
        for algoritmo in ALGORITMOS:
            for valores, esperado in (((), ()), ((1,), (1,)), ((3, 1, 2, 1), (1, 1, 2, 3)), ((4, 3, 2, 1), (1, 2, 3, 4))):
                with self.subTest(algoritmo=algoritmo.__name__, valores=valores):
                    vetor = ListaEstatica(max(1, len(valores)))
                    for v in valores:
                        vetor.inserir(v)
                    algoritmo(vetor, lambda x: x)
                    self.assertEqual(tuple(vetor), esperado)


class TestPlayer(unittest.TestCase):
    def setUp(self):
        self.catalogo = catalogo_inicial()
        self.player = Player()
        self.a, self.b = self.catalogo.faixas[0], self.catalogo.faixas[1]

    def test_buscas(self):
        for metodo in range(1, 5):
            self.assertEqual(self.catalogo.buscar(self.a.titulo, metodo), self.a)
            self.assertIsNone(self.catalogo.buscar('inexistente', metodo))
        self.assertEqual(tuple(self.catalogo.trecho('night')), (self.a, self.b))

    def test_reproducao(self):
        playlist = Playlist('Teste')
        playlist.adicionar(self.a)
        playlist.adicionar(self.b)
        self.assertEqual(self.player.carregar(playlist), self.a)
        self.assertEqual(self.player.proxima(), self.b)
        self.assertEqual(self.player.anterior(), self.a)
        self.assertEqual(self.player.voltar_historico(), self.b)

    def test_aleatorio(self):
        for faixa in (self.a, self.b, self.a):
            self.player.fila.enfileirar(faixa)
        self.player.aleatorio()
        self.assertEqual(len(self.player.fila), 2)
        self.assertNotEqual(self.player.proxima(), self.player.proxima())

    def test_recomendacao(self):
        rec = Recomendador(self.catalogo)
        self.assertIn(self.b, tuple(rec.recomendar(self.a)))
        self.assertTrue(all(m.genero == self.a.genero for m in rec.explorar_genero(self.a)))

    def test_jaccard(self):
        a, b = Usuario('A'), Usuario('B')
        a.favoritar('genero', 'Rock')
        b.favoritar('genero', 'Rock')
        b.favoritar('genero', 'Pop')
        self.assertEqual(jaccard(a.favoritos, b.favoritos), 0.5)

    def test_excluir_sincronizado(self):
        self.player.tocar(self.a)
        self.player.fila.enfileirar(self.a)
        self.catalogo.excluir(self.a.titulo)
        self.player.sincronizar(self.a)
        self.assertIsNone(self.player.atual)
        self.assertFalse(self.player.fila)
        self.assertIsNone(self.catalogo.buscar(self.a.titulo))


if __name__ == '__main__':
    unittest.main()
