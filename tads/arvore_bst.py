from tads.pilha import Pilha


class NoBST:
    def __init__(self, chave, valor):
        self.chave = chave
        self.valor = valor
        self.esquerda = None
        self.direita = None


class BST:
    def __init__(self):
        self.raiz = None

    def inserir(self, chave, valor):
        """Pré: chave comparável. Pós: nova chave inserida ou valor atualizado."""
        if self.raiz is None:
            self.raiz = NoBST(chave, valor)
            return
        atual = self.raiz
        while True:
            if chave == atual.chave:
                atual.valor = valor
                return
            if chave < atual.chave:
                if atual.esquerda is None:
                    atual.esquerda = NoBST(chave, valor)
                    return
                atual = atual.esquerda
            else:
                if atual.direita is None:
                    atual.direita = NoBST(chave, valor)
                    return
                atual = atual.direita

    def buscar(self, chave):
        """Pré: chave comparável. Pós: retorna valor ou None."""
        atual = self.raiz
        while atual:
            if chave == atual.chave:
                return atual.valor
            atual = atual.esquerda if chave < atual.chave else atual.direita
        return None

    def remover(self, chave):
        """Pré: chave existente. Pós: remove chave preservando a propriedade BST."""
        pai = None
        no = self.raiz
        while no and no.chave != chave:
            pai = no
            no = no.esquerda if chave < no.chave else no.direita
        if no is None:
            raise KeyError(chave)
        if no.esquerda and no.direita:
            pai_sucessor = no
            sucessor = no.direita
            while sucessor.esquerda:
                pai_sucessor = sucessor
                sucessor = sucessor.esquerda
            no.chave, no.valor = sucessor.chave, sucessor.valor
            pai, no = pai_sucessor, sucessor
        filho = no.esquerda if no.esquerda else no.direita
        if pai is None:
            self.raiz = filho
        elif pai.esquerda is no:
            pai.esquerda = filho
        else:
            pai.direita = filho

    def percorrer(self, ordem='em'):
        """Pré: ordem em, pre ou pos. Pós: percorre os valores sem alterar a árvore."""
        if ordem not in ('em', 'pre', 'pos'):
            raise ValueError('Ordem inválida')
        pilha = Pilha()
        if self.raiz:
            pilha.empilhar((self.raiz, False))
        while pilha:
            no, visitar = pilha.desempilhar()
            if visitar:
                yield no.valor
                continue
            if ordem == 'pos':
                pilha.empilhar((no, True))
            if no.direita:
                pilha.empilhar((no.direita, False))
            if ordem == 'em':
                pilha.empilhar((no, True))
            if no.esquerda:
                pilha.empilhar((no.esquerda, False))
            if ordem == 'pre':
                pilha.empilhar((no, True))

    def altura(self):
        """Pré: nenhuma. Pós: retorna altura em número de níveis (vazia = 0)."""
        altura = 0
        pilha = Pilha()
        if self.raiz:
            pilha.empilhar((self.raiz, 1))
        while pilha:
            no, nivel = pilha.desempilhar()
            altura = max(altura, nivel)
            if no.esquerda:
                pilha.empilhar((no.esquerda, nivel + 1))
            if no.direita:
                pilha.empilhar((no.direita, nivel + 1))
        return altura
