from random import randint
from tads.lista_estatica import ListaEstatica
from tads.fila import Fila
from tads.pilha import Pilha
from tads.lista_dupla import ListaDupla
from tads.conjunto import Conjunto
from tads.lista_encadeada import ListaEncadeada


class Player:
    def __init__(self):
        self.atual = None
        self.tocando = False
        self.historico = Pilha()
        self.fila = Fila()
        self.rapida = ListaEstatica(10)
        self.reproducao = ListaDupla()
        self.playlists = ListaEncadeada()

    def tocar(self, faixa):
        if self.atual is not None:
            self.historico.empilhar(self.atual)
        self.atual = faixa
        self.tocando = True
        return faixa

    def carregar(self, playlist):
        if not playlist.faixas:
            raise ValueError('Playlist vazia')
        self.reproducao = playlist.preparar_reproducao()
        return self.tocar(self.reproducao.atual.valor)

    def proxima(self):
        if self.fila:
            return self.tocar(self.fila.desenfileirar())
        return self.tocar(self.reproducao.proxima())

    def anterior(self):
        return self.tocar(self.reproducao.anterior())

    def voltar_historico(self):
        self.atual = self.historico.desempilhar()
        self.tocando = True
        return self.atual

    def pausar(self):
        if self.atual is None:
            raise ValueError('Nenhuma música selecionada')
        self.tocando = not self.tocando

    def aleatorio(self):
        if not self.fila:
            raise ValueError('Fila vazia')
        vetor = ListaEstatica(len(self.fila))
        vistos = Conjunto()
        while self.fila:
            faixa = self.fila.desenfileirar()
            if not vistos.pertence(faixa):
                vistos.inserir(faixa)
                vetor.inserir(faixa)
        for i in range(len(vetor) - 1, 0, -1):
            j = randint(0, i)
            vetor[i], vetor[j] = vetor[j], vetor[i]
        for faixa in vetor:
            self.fila.enfileirar(faixa)

    def sincronizar(self, antiga, nova=None):
        def atualizar_lista(lista):
            i = 0
            no = lista.inicio
            while no:
                if no.valor == antiga:
                    if nova is None:
                        lista.remover(i)
                    else:
                        no.valor = nova
                        i += 1
                else:
                    i += 1
                no = no.proximo
        for playlist in self.playlists:
            atualizar_lista(playlist.faixas)
        atualizar_lista(self.fila.lista)
        atualizar_lista(self.historico.lista)
        i = 0
        while i < len(self.rapida):
            if self.rapida[i] == antiga:
                if nova is None:
                    self.rapida.remover(i)
                    continue
                self.rapida[i] = nova
            i += 1
        dupla = ListaDupla()
        cursor = self.reproducao.atual
        no = self.reproducao.inicio
        while no:
            if no.valor != antiga or nova is not None:
                dupla.inserir(nova if no.valor == antiga else no.valor)
                if no is cursor:
                    dupla.atual = dupla.fim
            no = no.proximo
        self.reproducao = dupla
        if self.atual == antiga:
            self.atual = nova
            if nova is None:
                self.tocando = False
