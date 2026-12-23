"""Tela de escolha de armas dos discos 2 e 3.

O setor 192 guarda a folha de desenhos sem compressão: 256x256 pontos, 4 bits
por ponto. Os títulos usam letras 8x8 com sombra; as legendas, letras 3x6
giradas 90 graus, lidas de cima para baixo.
"""
SETOR = 192

MINI = {
    "A": "### #.# #.# ### #.# #.#", "B": "##. #.# ##. #.# #.# ##.", "C": "### #.. #.. #.. #.. ###",
    "D": "##. #.# #.# #.# #.# ##.", "E": "### #.. ##. #.. #.. ###", "F": "### #.. ##. #.. #.. #..",
    "G": "### #.. #.. #.# #.# ###", "I": "# # # # # #", "L": "#.. #.. #.. #.. #.. ###",
    "M": "#.# ### ### #.# #.# #.#", "N": "### #.# #.# #.# #.# #.#", "O": "### #.# #.# #.# #.# ###",
    "P": "### #.# #.# ### #.. #..", "Q": "### #.# #.# #.# ### ..#", "R": "### #.# #.# ##. #.# #.#",
    "S": "### #.. ### ..# ..# ###", "T": "### .#. .#. .#. .#. .#.", "U": "#.# #.# #.# #.# #.# ###",
    "-": "... ... ... ### ... ...", " ": ". . . . . .",
}
MARCAS = {                                          # letra base, pontos (coluna, linha) fora das 6 linhas
    "Á": ("A", ((1, -2), (2, -3))), "Ó": ("O", ((1, -2), (2, -3))),
    "Ã": ("A", ((-1, -2), (0, -3), (1, -2), (2, -3))), "Ç": ("C", ((1, 6), (0, 7))),
}
# caixa a limpar (x0, y0, x1, y1), posição (x, y) e texto
LEGENDAS = [
    ((82, 72, 88, 114), (82, 66), "SUPER-RÁPIDO"), ((113, 72, 119, 116), (113, 72), "SUPER-FORÇA"),
    ((80, 129, 86, 184), (80, 128), "CORTE DESTRUIDOR"), ((110, 148, 116, 173), (110, 148), "GIRATÓRIO"),
    ((122, 14, 128, 61), (122, 14), "SUPER-ENERGIA"), ((149, 19, 155, 60), (149, 21), "PENETRAÇÃO"),
    ((122, 74, 128, 113), (122, 74), "RAIO LASER"), ((148, 74, 154, 113), (148, 68), "ARMA DE RAIO"),
    ((122, 144, 128, 189), (122, 144), "BUSCA INIMIGO"),
    ((161, 32, 167, 63), (161, 28), "SEPARA-SE"), ((189, 41, 195, 56), (189, 41), "ONDA"),
    ((162, 92, 168, 127), (162, 95), "EM QUEDA"),
]
TITULO = {
    "H": "##...## ##...## ##...## ##...## ####### ##...## ##...##",
    "Ç": ".#####. ##...## ##..... ##..... ##...## .#####. ...##..",
    "Õ": ".###.## ....... .#####. ##...## ##...## ##...## .#####.",
}


class Folha:
    def __init__(self, dados):
        self.p = [n for b in dados for n in (b >> 4, b & 15)]

    def __getitem__(self, xy):
        return self.p[xy[1] * 256 + xy[0]]

    def __setitem__(self, xy, cor):
        self.p[xy[1] * 256 + xy[0]] = cor

    def bytes(self):
        return bytes(a << 4 | b for a, b in zip(self.p[::2], self.p[1::2]))


def legenda(f, caixa, pos, texto):
    x0, y0, x1, y1 = caixa
    fundo = f[x0 + 6, y0]
    usadas = {f[x, y] for x in range(x0, x1) for y in range(y0, y1)}
    assert usadas == {fundo, 15}, (texto, usadas)
    for x in range(x0, x1):
        for y in range(y0, y1):
            f[x, y] = fundo
    x0, y = pos
    bloco = (y // 64, (x0 - 80) // 40)
    for c in texto:
        base, extra = MARCAS.get(c, (c, ()))
        g = MINI[base].split()
        pontos = [(i, j) for j, l in enumerate(g) for i, v in enumerate(l) if v == "#"] + list(extra)
        for col, lin in pontos:
            px, py = x0 + 5 - lin, y + col
            assert (py // 64, (px - 80) // 40) == bloco, (texto, "saiu do quadro")
            assert f[px, py] == fundo, (texto, px, py, "em cima do desenho")
            f[px, py] = 15
        y += len(g[0]) + 1


def titulo(f, y0, velho, novo):
    assert len(velho) == len(novo)
    glifos = {}
    for y, t in ((192, "WEAPON SELECT"), (200, "INFORMATION")):
        for i, c in enumerate(t):
            glifos.setdefault(c, LETRAS_TITULO.get((y, i)))
    for c, d in TITULO.items():
        glifos[c] = [[v == "#" for v in l] for l in d.split()]
    for i, c in enumerate(novo):
        g = glifos[c]
        for y in range(8):
            for x in range(8):
                letra = y < 7 and x < 7 and g[y][x]
                sombra = y > 0 and x > 0 and g[y - 1][x - 1]
                f[i * 8 + x, y0 + y] = (15, 15, 15, 3, 15, 3, 3)[y] if letra else 14 if sombra else 0


LETRAS_TITULO = {}


def traduz(dados):
    f = Folha(dados)
    for l in LEGENDAS:
        legenda(f, *l)
    for y0, t in ((192, "WEAPON SELECT"), (200, "INFORMATION")):
        for i in range(len(t)):
            LETRAS_TITULO[y0, i] = [[f[i * 8 + x, y0 + y] in (15, 3) for x in range(7)] for y in range(7)]
    titulo(f, 192, "WEAPON SELECT", "ESCOLHER ARMA")
    titulo(f, 200, "INFORMATION", "INFORMAÇÕES")
    # "NO." vira "Nº"
    modelo = [[f[88 + x, 12 + y] for x in range(12)] for y in range(7)]
    novo = ".###. ##.## ##.## .###. ..... #####".split()
    achou = 0
    for y0 in range(185):
        for x0 in range(100):
            if all(f[x0 + x, y0 + y] == modelo[y][x] for y in range(7) for x in range(12)):
                achou += 1
                for y in range(7):
                    cor = max(modelo[y][:7], key=lambda c: c in (15, 3))
                    for x in range(12):
                        tem = y < 6 and x < 5 and novo[y][x] == "#"
                        f[x0 + x, y0 + y] = cor if tem else modelo[1][3]
    assert achou == 7, achou
    return f.bytes()
