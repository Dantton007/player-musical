# Player Musical

Trabalho final de Estrutura de Dados — Grupo 3, Tema 4.

Aplicação em Python 3 com catálogo fictício e reprodução simulada no terminal. Não precisa de arquivos de áudio. Os dados ficam em memória durante a execução. O catálogo inicial contém 12 faixas, com capacidade para 200. Títulos são únicos (ignorando maiúsculas e minúsculas).

## Executar no WSL

Na pasta do projeto:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python main.py
```

A biblioteca Matplotlib é necessária apenas para gerar os gráficos. O player e os testes usam a biblioteca padrão do Python.

## Testes e benchmark

```bash
python -m unittest discover -s testes -v
python -m benchmark.benchmark --rapido
python -m benchmark.benchmark
```

O modo rápido é apenas uma verificação do funcionamento, com 30, 100 e 200 registros. Não substitui o benchmark exigido pelo professor. O modo completo usa 1.000, 10.000 e 50.000 registros em ordem aleatória, ordenada e inversa. Os algoritmos quadráticos podem exigir bastante tempo em 50 mil elementos. Não interrompa a execução se os resultados estiverem avançando. As linhas CSV são gravadas progressivamente. Os gráficos são gerados ao final.

Os resultados reduzidos incluídos em `resultados/rapido/` foram medidos de verdade no ambiente de validação do código. Gere os resultados completos na máquina do grupo antes de elaborar o relatório e registre as características da máquina. As buscas são comparadas com os índices já construídos; o custo de construção e ordenação é separado do tempo de consulta. A busca binária do menu ordena uma cópia do catálogo antes de consultar.

## Estruturas e funcionalidades

| Item | Implementação |
|---|---|
| 1.1 | Classes TAD com pré e pós-condições, separadas do domínio |
| 1.2 | `Grafo.matriz`, referências dos nós encadeados |
| 1.3 | `main.py`, `dominio/interface.py`, módulos separados |
| 1.4 | `Musica`, `Catalogo.incluir`, `alterar`, `excluir`, `faixas` |
| 1.5 | `ListaEstatica`: fila rápida com 10 posições |
| 2.1 e 2.2 | `ListaEncadeada`: edição de playlists, inserir/remover/buscar/percorrer |
| 2.3 | `ListaDupla`: próxima/anterior durante reprodução |
| 2.4 | `Pilha`: histórico; `Fila`: próximas faixas |
| 2.5 | `BST`: índice por título e três percursos; `Grafo.bfs`, `Grafo.dfs` |
| 3.1 | `bubble_sort`, `selection_sort`, `insertion_sort` |
| 3.2 | `quick_sort`, `merge_sort`, `benchmark.medir_ordenacao` |
| 3.3 | `sequencial`, `binaria`, `TabelaHash`, `medir_buscas` |
| 3.4 | `Conjunto`, `medir_bst` |
| 3.5 | `Recomendador`, `similaridade`, `jaccard` |

Extras: `Player.aleatorio` remove duplicatas e embaralha a fila pelo algoritmo de Fisher-Yates; `Catalogo.trecho` busca por parte do título.

### Recomendação

A matriz recebe 0,6 para mesmo gênero, 0,3 para mesmo artista e 0,1 para anos com diferença de até 2. A diagonal vale 1. O BFS percorre conexões com similaridade de pelo menos 0,5, por quantidade de arestas, não por peso acumulado. O DFS explora o mesmo gênero. As preferências usam o TAD Conjunto e o coeficiente de Jaccard é a divisão entre a quantidade de elementos comuns e a quantidade de elementos da união. Dois perfis vazios recebem similaridade zero por convenção do projeto.

### Estudo de caso (orientação para o relatório)

Para 5 milhões de faixas, busca sequencial tem custo O(n), binária O(log n) sobre vetor ordenado, BST O(h), hash O(1) esperado com distribuição adequada e O(n) no pior caso. Inserção num vetor ordenado pode deslocar O(n) registros. Uma tabela hash própria é adequada para consulta exata, desde que controle colisões e fator de carga; árvore balanceada ou índice ordenado é mais apropriado para listagens ordenadas. A BST deste projeto não é balanceada. A matriz de similaridade O(n²) é adequada apenas para um catálogo pequeno; em grande escala, é necessário considerar um grafo esparso e limitar as conexões. Compare os dados experimentais reais no relatório.

## Git e autoria

Inicialize o repositório local com `git init` e organize os commits de acordo com as contribuições reais dos integrantes. Não há histórico de contribuições incluído. Cada integrante deve compreender, revisar, testar e contribuir com o código.

O código inicial foi elaborado com apoio do ChatGPT nos módulos de domínio, TADs, algoritmos, benchmark, testes e documentação. O grupo deve declarar o uso de IA no relatório conforme o enunciado, e registrar suas próprias modificações e contribuições. O PDF técnico e a defesa ainda devem ser preparados com base nos resultados reais.
