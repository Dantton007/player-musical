def sequencial(vetor, alvo, chave):
    for item in vetor:
        if chave(item) == alvo:
            return item
    return None


def binaria(vetor, alvo, chave):
    inicio, fim = 0, len(vetor) - 1
    while inicio <= fim:
        meio = (inicio + fim) // 2
        valor = chave(vetor[meio])
        if valor == alvo:
            return vetor[meio]
        if valor < alvo:
            inicio = meio + 1
        else:
            fim = meio - 1
    return None
