from tads.lista_estatica import ListaEstatica


def bubble_sort(v, chave):
    for fim in range(len(v) - 1, 0, -1):
        trocou = False
        for i in range(fim):
            if chave(v[i]) > chave(v[i + 1]):
                v[i], v[i + 1] = v[i + 1], v[i]
                trocou = True
        if not trocou:
            break


def selection_sort(v, chave):
    for i in range(len(v) - 1):
        menor = i
        for j in range(i + 1, len(v)):
            if chave(v[j]) < chave(v[menor]):
                menor = j
        if menor != i:
            v[i], v[menor] = v[menor], v[i]


def insertion_sort(v, chave):
    for i in range(1, len(v)):
        valor = v[i]
        j = i - 1
        while j >= 0 and chave(v[j]) > chave(valor):
            v[j + 1] = v[j]
            j -= 1
        v[j + 1] = valor


def quick_sort(v, chave):
    def ordenar(a, b):
        while a < b:
            i, j = a, b
            pivo = chave(v[(a + b) // 2])
            while i <= j:
                while chave(v[i]) < pivo:
                    i += 1
                while chave(v[j]) > pivo:
                    j -= 1
                if i <= j:
                    v[i], v[j] = v[j], v[i]
                    i += 1
                    j -= 1
            if j - a < b - i:
                if a < j:
                    ordenar(a, j)
                a = i
            else:
                if i < b:
                    ordenar(i, b)
                b = j
    ordenar(0, len(v) - 1)


def merge_sort(v, chave):
    aux = ListaEstatica(max(1, len(v)))
    for item in v:
        aux.inserir(item)

    def ordenar(a, b):
        if a >= b:
            return
        meio = (a + b) // 2
        ordenar(a, meio)
        ordenar(meio + 1, b)
        for k in range(a, b + 1):
            aux[k] = v[k]
        i, j = a, meio + 1
        for k in range(a, b + 1):
            if j > b or (i <= meio and chave(aux[i]) <= chave(aux[j])):
                v[k] = aux[i]
                i += 1
            else:
                v[k] = aux[j]
                j += 1
    ordenar(0, len(v) - 1)


ALGORITMOS = (bubble_sort, selection_sort, insertion_sort, quick_sort, merge_sort)
