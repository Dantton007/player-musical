from tads.lista_encadeada import ListaEncadeada


class TabelaHash:
    def __init__(self, capacidade=101):
        if capacidade < 1:
            raise ValueError('Capacidade inválida')
        self.baldes = [None] * capacidade

    def indice(self, chave):
        """Pré: chave conversível para texto. Pós: retorna índice válido."""
        h = 0
        for letra in str(chave):
            h = (31 * h + ord(letra)) % len(self.baldes)
        return h

    def inserir(self, chave, valor):
        """Pré: chave válida. Pós: chave armazenada ou atualizada; colisões encadeadas."""
        i = self.indice(chave)
        if self.baldes[i] is None:
            self.baldes[i] = ListaEncadeada()
        no = self.baldes[i].inicio
        while no:
            if no.valor[0] == chave:
                no.valor = (chave, valor)
                return
            no = no.proximo
        self.baldes[i].inserir((chave, valor))

    def buscar(self, chave):
        """Pré: chave válida. Pós: retorna valor ou None."""
        balde = self.baldes[self.indice(chave)]
        if balde is not None:
            for k, valor in balde:
                if k == chave:
                    return valor
        return None

    def remover(self, chave):
        """Pré: chave existente. Pós: remove somente a chave solicitada."""
        balde = self.baldes[self.indice(chave)]
        if balde is not None:
            for i, (k, _) in enumerate(balde):
                if k == chave:
                    balde.remover(i)
                    return
        raise KeyError(chave)
