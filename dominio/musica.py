from dataclasses import dataclass


@dataclass(frozen=True)
class Musica:
    titulo: str
    artista: str
    genero: str
    duracao: int
    ano: int

    def __post_init__(self):
        if not all(c.strip() for c in (self.titulo, self.artista, self.genero)):
            raise ValueError('Preencha os campos de texto')
        if self.duracao <= 0 or self.ano <= 0:
            raise ValueError('Duração ou ano inválido')

    def __str__(self):
        return f'{self.titulo} | {self.artista} | {self.genero} | {self.duracao // 60}:{self.duracao % 60:02d} | {self.ano}'


def chave_titulo(musica):
    return musica.titulo.strip().casefold()
