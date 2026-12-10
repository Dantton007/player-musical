import argparse
import csv
from pathlib import Path
from random import Random
from time import perf_counter
from dataclasses import dataclass
from tads.lista_estatica import ListaEstatica
from tads.arvore_bst import BST
from tads.tabela_hash import TabelaHash
from algoritmos.ordenacao import ALGORITMOS
from algoritmos.busca import sequencial, binaria


@dataclass(frozen=True)
class Registro:
    titulo: str
    duracao: int


def vetor(registros):
    resultado = ListaEstatica(max(1, len(registros)))
    for item in registros:
        resultado.inserir(item)
    return resultado


def chave(item):
    return item.titulo


def criar_registros(n):
    dados = ListaEstatica(n)
    for i in range(n):
        dados.inserir(Registro(f'Faixa {i:08d}', 120 + i % 180))
    return dados


def embaralhar(dados, rng):
    for i in range(len(dados) - 1, 0, -1):
        j = rng.randint(0, i)
        dados[i], dados[j] = dados[j], dados[i]


def medir_ordenacao(tamanhos, pasta):
    rng = Random(42)
    with (pasta / 'ordenacao.csv').open('w', newline='', encoding='utf-8') as arquivo:
        writer = csv.writer(arquivo)
        writer.writerow(('n', 'cenario', 'algoritmo', 'segundos'))
        for n in tamanhos:
            base = criar_registros(n)
            aleatoria = vetor(base)
            embaralhar(aleatoria, rng)
            inversa = ListaEstatica(n)
            for i in range(n - 1, -1, -1):
                inversa.inserir(base[i])
            for cenario, origem in (('aleatoria', aleatoria), ('ordenada', base), ('inversa', inversa)):
                for algoritmo in ALGORITMOS:
                    dados = vetor(origem)
                    inicio = perf_counter()
                    algoritmo(dados, chave)
                    tempo = perf_counter() - inicio
                    assert all(chave(dados[i]) == chave(base[i]) for i in range(n))
                    writer.writerow((n, cenario, algoritmo.__name__, tempo))
                    arquivo.flush()
                    print(n, cenario, algoritmo.__name__, f'{tempo:.6f}s', flush=True)


def medir_buscas(tamanhos, pasta):
    rng = Random(42)
    with (pasta / 'busca.csv').open('w', newline='', encoding='utf-8') as arquivo:
        writer = csv.writer(arquivo)
        writer.writerow(('n', 'metodo', 'consultas', 'segundos', 'media_segundos'))
        for n in tamanhos:
            ordenados = criar_registros(n)
            dados = vetor(ordenados)
            embaralhar(dados, rng)
            bst = BST()
            hash_proprio = TabelaHash(2 * n + 1)
            for item in dados:
                bst.inserir(chave(item), item)
                hash_proprio.inserir(chave(item), item)
            alvos = ListaEstatica(200)
            for i in range(200):
                alvos.inserir(chave(ordenados[rng.randrange(n)]) if i % 2 == 0 else f'Ausente {i}')
            metodos = (('sequencial', lambda x: sequencial(dados, x, chave)),
                       ('binaria', lambda x: binaria(ordenados, x, chave)),
                       ('bst', bst.buscar), ('hash', hash_proprio.buscar))
            for nome, buscar in metodos:
                inicio = perf_counter()
                for alvo in alvos:
                    buscar(alvo)
                tempo = perf_counter() - inicio
                for i, alvo in enumerate(alvos):
                    achou = buscar(alvo)
                    assert (achou is not None) == (i % 2 == 0)
                    assert achou is None or chave(achou) == alvo
                writer.writerow((n, nome, len(alvos), tempo, tempo / len(alvos)))
                arquivo.flush()
                print(n, nome, f'{tempo / len(alvos):.9f}s/consulta')


def medir_bst(n, pasta):
    rng = Random(42)
    dados = criar_registros(n)
    aleatorios = vetor(dados)
    embaralhar(aleatorios, rng)
    with (pasta / 'bst.csv').open('w', newline='', encoding='utf-8') as arquivo:
        writer = csv.writer(arquivo)
        writer.writerow(('n', 'insercao', 'altura', 'media_busca_segundos'))
        alvos = ListaEstatica(200)
        for _ in range(200):
            alvos.inserir(chave(dados[rng.randrange(n)]))
        for nome, origem in (('aleatoria', aleatorios), ('ordenada', dados)):
            bst = BST()
            for item in origem:
                bst.inserir(chave(item), item)
            inicio = perf_counter()
            for alvo in alvos:
                bst.buscar(alvo)
            media = (perf_counter() - inicio) / len(alvos)
            altura = bst.altura()
            writer.writerow((n, nome, altura, media))
            print('BST', nome, 'altura:', altura, 'tempo médio:', media)


def graficos(pasta):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    with (pasta / 'ordenacao.csv').open(encoding='utf-8') as arquivo:
        linhas = tuple(csv.DictReader(arquivo))
    for cenario in ('aleatoria', 'ordenada', 'inversa'):
        fig, ax = plt.subplots()
        for algoritmo in ALGORITMOS:
            registros = tuple(r for r in linhas if r['cenario'] == cenario and r['algoritmo'] == algoritmo.__name__)
            ax.plot(tuple(int(r['n']) for r in registros), tuple(float(r['segundos']) for r in registros), marker='o', label=algoritmo.__name__)
        ax.set(xlabel='Elementos', ylabel='Tempo (s)', title=f'Ordenação: {cenario}', yscale='log')
        ax.legend()
        fig.tight_layout()
        fig.savefig(pasta / f'ordenacao_{cenario}.png', dpi=150)
        plt.close(fig)
    with (pasta / 'busca.csv').open(encoding='utf-8') as arquivo:
        linhas = tuple(csv.DictReader(arquivo))
    fig, ax = plt.subplots()
    for metodo in ('sequencial', 'binaria', 'bst', 'hash'):
        registros = tuple(r for r in linhas if r['metodo'] == metodo)
        ax.plot(tuple(int(r['n']) for r in registros), tuple(float(r['media_segundos']) for r in registros), marker='o', label=metodo)
    ax.set(xlabel='Elementos', ylabel='Tempo médio (s)', title='Comparação das buscas', yscale='log')
    ax.legend()
    fig.tight_layout()
    fig.savefig(pasta / 'buscas.png', dpi=150)
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--rapido', action='store_true', help='Teste do fluxo com tamanhos reduzidos')
    args = parser.parse_args()
    pasta = Path('resultados') / ('rapido' if args.rapido else 'completo')
    pasta.mkdir(parents=True, exist_ok=True)
    tamanhos = (30, 100, 200) if args.rapido else (1000, 10000, 50000)
    medir_ordenacao(tamanhos, pasta)
    medir_buscas(tamanhos, pasta)
    medir_bst(200 if args.rapido else 1000, pasta)
    graficos(pasta)
    print('Resultados salvos em', pasta)


if __name__ == '__main__':
    main()
