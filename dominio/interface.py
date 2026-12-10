from dominio.catalogo import catalogo_inicial
from dominio.musica import Musica
from dominio.playlist import Playlist
from dominio.player import Player
from dominio.recomendacao import Recomendador
from dominio.usuario import Usuario, jaccard


def mostrar(itens):
    quantidade = 0
    for i, item in enumerate(itens, 1):
        print(f'{i:02d}. {item}')
        quantidade += 1
    if quantidade == 0:
        print('Nenhum item encontrado.')


def escolher(faixas):
    mostrar(faixas)
    i = int(input('Número da música: ')) - 1
    return faixas.consultar(i)


def ler_musica():
    return Musica(input('Título: '), input('Artista: '), input('Gênero: '), int(input('Duração em segundos: ')), int(input('Ano: ')))


def selecionar_playlist(player):
    for i, playlist in enumerate(player.playlists, 1):
        print(f'{i}. {playlist.nome}')
    indice = int(input('Playlist: ')) - 1
    for i, playlist in enumerate(player.playlists):
        if i == indice:
            return playlist
    raise IndexError('Playlist inexistente')


def menu_catalogo(catalogo, player):
    print('\n1. Listar  2. Cadastrar  3. Alterar  4. Excluir  5. Ordenar  6. Percursos BST')
    opcao = input('Opção: ')
    if opcao == '1':
        mostrar(catalogo.faixas)
    elif opcao == '2':
        catalogo.incluir(ler_musica())
    elif opcao == '3':
        antiga = escolher(catalogo.faixas)
        nova = ler_musica()
        catalogo.alterar(antiga.titulo, nova)
        player.sincronizar(antiga, nova)
    elif opcao == '4':
        antiga = escolher(catalogo.faixas)
        catalogo.excluir(antiga.titulo)
        player.sincronizar(antiga)
    elif opcao == '5':
        campo = input('Campo (titulo/artista/duracao): ')
        print('1. Bubble  2. Selection  3. Insertion  4. Quick  5. Merge')
        mostrar(catalogo.ordenar(campo, int(input('Algoritmo: '))))
    elif opcao == '6':
        mostrar(catalogo.arvore.percorrer(input('Ordem (em/pre/pos): ')))


def menu_playlist(catalogo, player):
    print('\n1. Criar  2. Adicionar faixa  3. Remover faixa  4. Listar faixas  5. Reproduzir  6. Buscar faixa')
    opcao = input('Opção: ')
    if opcao == '1':
        player.playlists.inserir(Playlist(input('Nome: ')))
        return
    playlist = selecionar_playlist(player)
    if opcao == '2':
        faixa = escolher(catalogo.faixas)
        pos = input('Posição (Enter para final): ')
        playlist.adicionar(faixa, int(pos) - 1 if pos else None)
    elif opcao == '3':
        mostrar(playlist.faixas)
        playlist.remover(int(input('Posição: ')) - 1)
    elif opcao == '4':
        mostrar(playlist.faixas)
    elif opcao == '5':
        player.carregar(playlist)
    elif opcao == '6':
        faixa = escolher(catalogo.faixas)
        indice = playlist.faixas.buscar(faixa)
        print(f'Posição: {indice + 1}' if indice >= 0 else 'Não encontrada')


def menu_fila(catalogo, player):
    print('\n1. Ver fila  2. Tocar a seguir (adicionar ao fim)  3. Aleatório sem repetir\n4. Ver fila rápida  5. Inserir na rápida  6. Remover da rápida  7. Atualizar rápida  8. Enviar rápida à fila  9. Consultar rápida')
    opcao = input('Opção: ')
    if opcao == '1':
        mostrar(player.fila)
    elif opcao == '2':
        player.fila.enfileirar(escolher(catalogo.faixas))
    elif opcao == '3':
        player.aleatorio()
        mostrar(player.fila)
    elif opcao == '4':
        mostrar(player.rapida)
    elif opcao == '5':
        player.rapida.inserir(escolher(catalogo.faixas))
    elif opcao == '6':
        player.rapida.remover(int(input('Posição: ')) - 1)
    elif opcao == '7':
        indice = int(input('Posição: ')) - 1
        player.rapida.atualizar(indice, escolher(catalogo.faixas))
    elif opcao == '8':
        for faixa in player.rapida:
            player.fila.enfileirar(faixa)
    elif opcao == '9':
        print(player.rapida.consultar(int(input('Posição: ')) - 1))


def menu_busca(catalogo):
    print('\n1. Sequencial  2. Binária  3. BST  4. Hash  5. Trecho do título')
    metodo = int(input('Método: '))
    texto = input('Título ou trecho: ')
    if metodo == 5:
        mostrar(catalogo.trecho(texto))
    else:
        print(catalogo.buscar(texto, metodo) or 'Não encontrada')


def menu_perfil(usuario, outro):
    print('\n1. Favoritar  2. Remover favorito  3. Listar  4. Comparar perfis (Jaccard)  5. Diferença de gostos')
    op = input('Opção: ')
    if op in ('1', '2'):
        perfil = outro if input('Perfil (1 = principal, 2 = outro): ') == '2' else usuario
        tipo = input('Tipo (genero/artista): ')
        nome = input('Nome: ')
        if op == '1':
            perfil.favoritar(tipo, nome)
        else:
            perfil.desfavoritar(tipo, nome)
    elif op == '3':
        print(usuario.nome)
        mostrar(usuario.favoritos)
        print(outro.nome)
        mostrar(outro.favoritos)
    elif op == '4':
        print(f'Similaridade: {jaccard(usuario.favoritos, outro.favoritos):.1%}')
        print('Gostos em comum:')
        mostrar(usuario.favoritos.intersecao(outro.favoritos))
    elif op == '5':
        mostrar(usuario.favoritos.diferenca(outro.favoritos))


def menu_recomendacao(catalogo, usuario):
    recomendador = Recomendador(catalogo)
    print('\n1. Por música (BFS)  2. Explorar gênero (DFS)  3. Por favoritos  4. Similaridade entre duas faixas')
    op = input('Opção: ')
    if op == '1':
        mostrar(recomendador.recomendar(escolher(catalogo.faixas)))
    elif op == '2':
        mostrar(recomendador.explorar_genero(escolher(catalogo.faixas)))
    elif op == '3':
        mostrar(recomendador.por_gosto(usuario))
    elif op == '4':
        a = recomendador.indice(escolher(catalogo.faixas))
        b = recomendador.indice(escolher(catalogo.faixas))
        print(f'Similaridade: {recomendador.grafo.matriz[a][b]:.2f}')


def executar():
    catalogo = catalogo_inicial()
    player = Player()
    usuario, outro = Usuario('Perfil A'), Usuario('Perfil B')
    usuario.favoritar('genero', 'Eletrônica')
    outro.favoritar('genero', 'Eletrônica')
    outro.favoritar('genero', 'Rock')
    while True:
        print('\n' + '=' * 56)
        print('                 PLAYER MUSICAL')
        print('=' * 56)
        status = 'Tocando' if player.tocando else 'Pausado'
        print(f'{status}: {player.atual}' if player.atual else 'Nenhuma música selecionada')
        print('1. Catálogo                2. Playlists')
        print('3. Tocar música            4. Pausar/retomar')
        print('5. Próxima                 6. Anterior na playlist')
        print('7. Filas                   8. Histórico')
        print('9. Buscar                 10. Recomendações')
        print('11. Preferências           0. Sair')
        try:
            op = input('Opção: ')
            if op == '0':
                break
            if op == '1':
                menu_catalogo(catalogo, player)
            elif op == '2':
                menu_playlist(catalogo, player)
            elif op == '3':
                player.tocar(escolher(catalogo.faixas))
            elif op == '4':
                player.pausar()
            elif op == '5':
                player.proxima()
            elif op == '6':
                player.anterior()
            elif op == '7':
                menu_fila(catalogo, player)
            elif op == '8':
                mostrar(player.historico)
                if input('Voltar à última ouvida? (s/n): ').lower() == 's':
                    player.voltar_historico()
            elif op == '9':
                menu_busca(catalogo)
            elif op == '10':
                menu_recomendacao(catalogo, usuario)
            elif op == '11':
                menu_perfil(usuario, outro)
            else:
                print('Opção inválida')
        except (ValueError, IndexError, OverflowError, KeyError) as erro:
            print(f'Erro: {erro}')
        except (EOFError, KeyboardInterrupt):
            print('\nEncerrando...')
            break
