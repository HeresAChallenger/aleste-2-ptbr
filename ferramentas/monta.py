#!/usr/bin/env python3
"""Monta o Aleste 2 em português a partir dos três disquetes japoneses.

Uso: monta.py DISCO1.dsk DISCO2.dsk DISCO3.dsk PASTA_DE_SAIDA
Precisa do pasmo. Os discos saem com o mesmo tamanho dos originais.
"""
import hashlib
import os
import subprocess
import sys
import tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import armas                                        # noqa: E402
import fonte_8x8                                    # noqa: E402
from fonte_6x13 import LETRAS                       # noqa: E402
import textos as T                                  # noqa: E402

SHA1 = ["224260bac42b56195a428fee85fad7fab5bf74b9", "365355f6f25a40d106b0e8787451967804e36e40",
        "82314e1d70087dd853eafe05d1bbac0c87b7bee4"]


def monta_asm(fonte):
    """Devolve os bytes do trecho em assembly (com ORG próprio)."""
    with tempfile.TemporaryDirectory() as p:
        open(p + "/x.asm", "w").write(fonte)
        subprocess.run(["pasmo", p + "/x.asm", p + "/x.bin"], check=True, stdout=subprocess.DEVNULL)
        return open(p + "/x.bin", "rb").read()


class Bloco:
    """32 setores do disco, vistos na memória a partir de 4000h."""

    def __init__(self, disco, setor):
        self.disco, self.ini = disco, setor * 512

    def __getitem__(self, a):
        return self.disco[self.ini + a - 0x4000]

    def le(self, a, n):
        i = self.ini + a - 0x4000
        return bytes(self.disco[i:i + n])

    def poe(self, a, dados, antes=None):
        i = self.ini + a - 0x4000
        assert 0x4000 <= a and a + len(dados) <= 0x8000, hex(a)
        if antes is not None:
            assert self.le(a, len(antes)) == antes, "não é o original em %04X: %s" % (a, self.le(a, len(antes)).hex())
        self.disco[i:i + len(dados)] = dados

    def p16(self, a, v, antes):
        self.poe(a, v.to_bytes(2, "little"), antes.to_bytes(2, "little"))


# ---------------------------------------------------------------- cenas (texto grande)
def largura(c):
    """Largura par (o VDP grava de 2 em 2 pontos) e recuo à esquerda."""
    if c == " ":
        return 4, 0
    usado = 0
    for b in LETRAS[c]:
        usado |= b
    esq = 0
    while not usado >> (7 - esq) & 1:
        esq += 1
    dir_ = 7
    while not usado >> (7 - dir_) & 1:
        dir_ -= 1
    w = dir_ - esq + 2
    return w + w % 2, esq


def mede(s):
    return sum(largura(c)[0] for c in s)


def cenas(bl, textos, novo_em, ini_letra, volta, avanco, nx, nbytes, fonte_em, script, ops13, limite, linhas):
    usadas = sorted(set("".join(textos.values())) - {"|"})
    fonte = b""
    for c in usadas:
        w, esq = largura(c)
        fonte += bytes([w]) + b"\0" + bytes(b << esq & 0xFF for b in (LETRAS[c] if c != " " else b"\0" * 13)) + b"\0"
    codigo = {c: n for n, c in enumerate(usadas)}
    rot = monta_asm("""
        org %d
        ld l,a
        ld h,0
        add hl,hl
        add hl,hl
        add hl,hl
        add hl,hl
        ld de,%d
        add hl,de
        ld a,(hl)
        ld (%d),a       ; avanço da letra, dentro do código original
        inc hl
        ld de,0CF00h
        ld b,16
        jr meio
linha:  push bc
        ld c,(hl)
        ld b,4
ponto:  ld a,0FFh
        rlc c
        jr c,p1
        and 0Fh
p1:     rlc c
        jr c,p2
        and 0F0h
p2:     ld (de),a
        inc de
        djnz ponto
        pop bc
        inc hl
meio:   djnz linha
        xor a
        ld b,4
fim:    ld (de),a
        inc de
        djnz fim
        jp %d
""" % (novo_em, fonte_em, avanco + 1, volta))
    # 16 bytes por letra: largura + 15 linhas
    bl.poe(novo_em, rot)
    assert novo_em + len(rot) <= fonte_em
    bl.poe(fonte_em, fonte)
    bl.poe(ini_letra, monta_asm("org %d\n jp %d" % (ini_letra, novo_em)), b"\x6f\x26\x00")
    bl.poe(avanco, b"\xC6\x06", b"\xC6\x10")
    bl.poe(nx + 3, b"\x08", b"\x10")
    bl.poe(nbytes + 3, b"\x40", b"\x80")
    pos = fonte_em + len(fonte)
    # posição de cada comando de texto no roteiro (06 = começa a escrever)
    lugar = {}
    for a in range(*script):
        for e in textos:
            if bl.le(a, 3) == bytes([6, e & 255, e >> 8]):
                assert e not in lugar
                lugar[e] = a
    assert set(lugar) == set(textos), [hex(x) for x in set(textos) - set(lugar)]
    # duração: ajusta a velocidade para a fala durar o mesmo que em japonês
    grupos = {}
    for e, a in lugar.items():
        grupos.setdefault(max(o for o in ops13 if o < a), []).append(e)
    for o, es in grupos.items():
        x, y, v = bl.le(o + 1, 3)
        assert bl[o] == 0x13 and y == 0x88
        jp = pt = 0
        for e in es:
            n = 0
            while bl[e + n] != 0xFF:
                n += 1
            jp += n
            pt += len(textos[e])
        nv = max(1, round(v * jp / pt))
        larg = max(mede(l) for e in es for l in textos[e].split("|"))
        if x > 8 and len(es) == 1 and "|" not in textos[es[0]]:
            x = (256 - larg) // 2 & ~1
        else:
            x = 8
        assert x + larg <= limite, (larg, [textos[e] for e in es])
        bl.poe(o + 1, bytes([x, y, nv]))
        print("  %04X: x=%d velocidade %d -> %d (%.1fs -> %.1fs)" % (o, x, v, nv, v * jp / 60, nv * pt / 60))
    for e, a in lugar.items():
        t = textos[e]
        assert len(t.split("|")) <= linhas, t
        d = bytes(0xFE if c == "|" else codigo[c] for c in t) + b"\xFF"
        bl.p16(a + 1, pos, e)
        bl.poe(pos, d)
        pos += len(d)
    print("  letras: %d, fim em %04X" % (len(usadas), pos))
    return pos


# ---------------------------------------------------------------- mensagens (letras da BIOS)
class Acentos:
    def __init__(self, textos):
        self.letras = sorted({c for t in textos for c in t if ord(c) > 126})
        assert len(self.letras) <= 0x5E

    def cod(self, t):
        return bytes(0x80 + self.letras.index(c) if ord(c) > 126 else ord(c) for c in t)

    def fonte(self):
        return b"".join(fonte_8x8.letra(c) for c in self.letras)


def mensagem(ac, linhas, cor=True):
    """linhas: (x, y, texto). FE separa, FF termina."""
    r = b""
    for x, y, t in linhas:
        assert x + 8 * len(t) <= 256, t
        r += b"\xFE" + bytes([x, y]) + (b"\0" if cor else b"") + ac.cod(t)
    return r


def aviso_troca(bl, toggle, bios, tab_em, refs, linhas):
    """Mensagens de troca de disco dos blocos do disco 1. toggle: teste do 5Ch; bios: LD DE,(4)."""
    ac = Acentos([t for m in linhas for _, _, t in m])
    n = bl.le(toggle, 3)
    assert n == b"\xFE\x5C\x20", n.hex()
    fim = toggle + 31                                # depois do trecho que troca kana
    assert bl[fim] == 0xD5                           # push de
    tabela = tab_em
    a = toggle + 2
    assert bl.le(bios, 4) == b"\xED\x5B\x04\x00"        # LD DE,(4), com A = letra
    g = monta_asm("org %d\n ld de,(4)\n cp 80h\n ret c\n ld de,%d\n ret" % (a, tabela - 0x400))
    bl.poe(toggle, bytes([0x18, fim - toggle - 2]) + g)
    bl.poe(bios, monta_asm("org %d\n call %d\n nop" % (bios, a)))
    bl.poe(tabela, ac.fonte())
    pos = tabela + 8 * len(ac.letras)
    for r, m in zip(refs, linhas):
        d = mensagem(ac, m, cor=False)[1:] + b"\xFF"
        for ref, velho in r:
            bl.p16(ref, pos, velho)
        bl.poe(pos, d)
        pos += len(d)
    return pos


# ---------------------------------------------------------------- letreiro inicial
def letreiro(disco):
    ini = 160 * 512
    img = bytearray(disco[ini:ini + 1536])
    cel = {}
    for y0, x0, s in ((0, 9, "AFTER 20YEARS"), (16, 2, "WE BATTLED AGAINST DIA51")):
        for i, c in enumerate(s):
            cel.setdefault(c, [img[(y0 + y) * 32 + x0 + i] for y in range(11)])
    cel["O"] = cel["0"]
    cel["H"] = [0x82] * 5 + [0xFE] + [0x82] * 5
    cel["C"] = [0x7C, 0x82] + [0x80] * 7 + [0x82, 0x7C]
    cel["P"] = [0xFC] + [0x82] * 4 + [0xFC] + [0x80] * 5
    pontos = [bytes(img[(16 + y) * 32 + 26:(16 + y) * 32 + 32]) for y in range(16)]
    for y in range(32):
        img[y * 32:y * 32 + 32] = bytes(32)
    for y in range(8):                              # linha em japonês
        img[(32 + y) * 32:(32 + y) * 32 + 32] = bytes(32)
    for y0, x0, s in ((0, 8, "20 ANOS DEPOIS"), (16, 2, "DA BATALHA CONTRA DIA51")):
        for i, c in enumerate(s):
            for y in range(11):
                img[(y0 + y) * 32 + x0 + i] = cel[c][y]
    for y in range(16):
        img[(16 + y) * 32 + 25:(16 + y) * 32 + 31] = pontos[y]
    disco[ini:ini + 1536] = img


# ---------------------------------------------------------------- disco 1
def disco1(d):
    letreiro(d)
    b = Bloco(d, 128)
    print("abertura")
    fim = cenas(b, T.ABERTURA, 0x6800, 0x4FE7, 0x5011, 0x501B, 0x5036, 0x5046, 0x6840,
                (0x5983, 0x5F85), [0x5A46, 0x5A6C, 0x5AF7, 0x5B6C, 0x5B8B, 0x5BE8, 0x5C37, 0x5C5F, 0x5CB5,
                                   0x5DB5, 0x5DEC, 0x5E5D, 0x5F42], 256, 2)
    aviso_troca(b, 0x479E, 0x483A, fim, [[(0x417D, 0x41C4)], [(0x41BC, 0x41EC)]],
                [[(0x3C, 0x50, "Coloque o disco 2"), (0x3C, 0x60, "e aperte o botão.")],
                 [(0x4C, 0x70, "Disco errado.")]])
    b = Bloco(d, 608)
    print("cena da fase 4")
    fim = cenas(b, T.CENA, 0x7000, 0x4E3D, 0x4E67, 0x4E71, 0x4E8C, 0x4E9C, 0x7040,
                (0x51EA, 0x561C), [0x526B, 0x532F, 0x5446, 0x55EB, 0x5607], 256, 3)
    aviso_troca(b, 0x4820, 0x48BC, fim, [[(0x40DB, 0x411C)], [(0x4114, 0x4144)]],
                [[(0x3C, 0x50, "Coloque o disco 3"), (0x3C, 0x60, "e aperte o botão.")],
                 [(0x4C, 0x70, "Disco errado.")]])
    b = Bloco(d, 896)
    print("créditos")
    creditos(b)
    # O carregador só lê 12 setores dos créditos; as linhas de acento novas estão no 13º.
    for onde, velho, novo in ((0x6C, 0x0C, 0x0D), (0x75, 0x18, 0x1A)):
        assert d[19 * 512 + onde] == velho
        d[19 * 512 + onde] = novo
    aviso_troca(b, 0x4761, 0x47F7, 0x5A00, [[(0x40EB, 0x4103)]],
                [[(0x4C, 0x70, "Disco errado."), (0x3C, 0x80, "Coloque o disco 1"),
                  (0x3C, 0x90, "e aperte o botão.")]])


def creditos(b):
    base = 0x54B9
    marca = {"~": 0x5B, "´": 0x5C, "¸": 0x5D, "Ç": 0x5E}
    des = {"~": "........ ........ ........ ........ ..##..#. .#..##.. ........ ........",
           "´": "........ ........ ........ ....##.. ...##... ..##.... ........ ........",
           "¸": "....##.. ..###... ........ ........ ........ ........ ........ ........",
           "Ç": "..####.. .##..##. ##...... ##...... ##...... .##..##. ..####.. ...##..."}
    for k, c in marca.items():
        g = bytes(int(l.replace("#", "1").replace(".", "0"), 2) for l in des[k].split())
        b.poe(base + c * 8, g, b"\0" * 8)
    novo = 0x5800
    p = 0x500E
    feitos = set()
    while True:
        q = int.from_bytes(b.le(p, 2), "little")
        if not q:
            break
        velho = b.le(q, 16).decode("ascii") if q < 0x5800 else ""
        t = T.CREDITOS.get(velho.strip())
        if t:
            feitos.add(velho.strip())
            t = t.center(16)
            sem = t.replace("Ã", "A").replace("Á", "A")
            acima = "".join({"Ã": "~", "Á": "´"}.get(c, " ") for c in t)
            abaixo = "".join("¸" if c == "Ç" else " " for c in t)
            cod = lambda s: bytes(marca.get(c, ord(c)) for c in s)
            b.poe(q, cod(sem))
            for onde, s in ((p - 2, acima), (p + 2, abaixo)):
                if s.strip():
                    b.p16(onde, novo, 0x513A)
                    b.poe(novo, cod(s))
                    novo += 16
        p += 2
    assert feitos == set(T.CREDITOS), set(T.CREDITOS) - feitos


# ---------------------------------------------------------------- discos 2 e 3
def narra(t, y, passo):
    r = []
    for l in t.strip("\n").split("\n"):
        assert len(l) <= 31, (len(l), l)
        if l:
            r.append((8, y, l))
        y += passo
    return r, y


def jogo(d):
    b = Bloco(d, 128)
    f4, _ = narra(T.NARRA_FASE4, 0x18, 12)
    fi, y = narra(T.NARRA_FINAL, 0x0A, 11)
    ba, y = narra(T.NARRA_BALEIA, y + 7, 11)
    assert y <= 210, y
    m = {
        0x492A: [(0x3C, 0x30, "Coloque o disco 1"), (0x3C, 0x40, "e aperte o botão.")],
        0x4958: [(0x34, 0x60, "Para pular a cena,"), (0x3C, 0x70, "coloque o disco 3.")],
        0x4989: [(0x20, 0x98, "Disco com defeito, ou"), (0x20, 0xA6, "não é do Aleste 2.")],
        0x49C2: [(0x30, 0xA0, "Este é o disco 1.")],
        0x49D8: [(0x30, 0xA0, "Este é o disco 2.")],
        0x49F1: [(0x30, 0xA0, "Este é o disco 3.")],
        0x4A0A: [(0x30, 0xB8, "Coloque o disco 1.")],
        0x4A21: [(0x30, 0xB8, "Coloque o disco 2.")],
        0x4A3B: [(0x30, 0xB8, "Coloque o disco 3.")],
        0x4A55: [(0x30, 0xA0, "Este não é o disco 1.")],
    }
    ac = Acentos([t for l in list(m.values()) + [f4, fi, ba] for _, _, t in l])
    # rotina da letra: sem kana, avanço de 8 pontos, letras acentuadas próprias
    b.poe(0x6D35, monta_asm("org 6D35h\n jp 6D59h"), b"\xFE\x5C\xC2")
    b.poe(0x6D62, monta_asm("org 6D62h\n jp 6D92h"), b"\x1A\xFE\xDE")
    b.poe(0x6D93, b"\xC6\x08", b"\xC6\x09")
    b.poe(0x6E2C, monta_asm("org 6E2Ch\n call 6D38h\n nop"), b"\xED\x4B\x04\x00")
    # A mensagem 4958h não tem ponteiro: o jogo continua lendo depois da 492Ah
    # quando a cena pode ser pulada, por isso ela precisa vir logo em seguida.
    pos, fim = 0x492A, 0x4A6F
    end = {}
    for e, l in m.items():
        x = mensagem(ac, l) + b"\xFF"
        if e != 0x492A:                              # a primeira linha vem sem FE
            x = x[1:]
        if e == 0x4A55:                              # no lugar da rotina dos sinais de kana
            assert len(x) <= 0x6D92 - 0x6D65
            end[e] = 0x6D65
            b.poe(0x6D65, x)
            continue
        end[e] = pos
        b.poe(pos, x)
        pos += len(x)
    tab = pos
    b.poe(tab, ac.fonte())
    pos += 8 * len(ac.letras)
    print("mensagens: fim em %04X (limite %04X), %d acentos" % (pos, fim, len(ac.letras)))
    assert pos <= fim
    b.poe(pos, bytes(fim - pos))
    b.poe(0x6D38, monta_asm("org 6D38h\n ld bc,(4)\n ld a,l\n cp 80h\n ret c\n ld bc,%d\n ret" % (tab - 0x400)))
    refs = {0x4989: (0x454A, 0x48B3, 0x4BD4), 0x49C2: (0x455B,), 0x49F1: (0x459A,), 0x49D8: (0x45A0, 0x48FC),
            0x4A21: (0x45AB,), 0x4A3B: (0x45B1, 0x4902), 0x4A0A: (0x48C1, 0x48E3, 0x4BE8), 0x4A55: (0x48DD, 0x4BE2)}
    for e, rs in refs.items():
        for r in rs:
            assert b[r] == 0x21
            b.p16(r + 1, end[e], e)
    # narração: setor 188 em B800h, 1024 bytes
    n1 = b"\xFF" + bytes(6) + mensagem(ac, f4) + b"\xFF"
    # a segunda parte do final começa sem FE: a rotina lê x, y direto
    n2 = b"\xFF" + bytes(6) + mensagem(ac, fi) + b"\xFF" + mensagem(ac, ba)[1:] + b"\xFF"
    print("narração: %d + %d de 1024" % (len(n1), len(n2)))
    assert len(n1) + len(n2) <= 1024
    i = 188 * 512
    assert d[i:i + 8] == b"\xFF\0\0\0\0\0\0\xFE"
    d[i:i + 1024] = (n1 + n2).ljust(1024, b"\0")
    b.p16(0x4A92, 0xB800 + len(n1), 0xBA00)
    # letreiros com as letras do próprio jogo
    def troca(a, velho, novo):
        assert len(novo) <= len(velho), novo
        b.poe(a, novo.ljust(len(velho)).encode("ascii"), velho.encode("ascii"))
    menu = b"\x40\x20RECORDE\xfe\x48\x38PONTOS\xfe\x60\x60CONTINUAR\xfe\x60\x70ENCERRAR\xfe\x60\x80ABERTURA\xff"
    velho = b"\x38\x20HI\\SCORE\xfe\x50\x38SCORE\xfe\x60\x60CONTINUE\xfe\x60\x70GAME OVER\xfe\x60\x80TITLE DEMO\xff"
    b.poe(0x4C35, menu.ljust(len(velho), b"\xff"), velho)
    troca(0x45F9, "DEMO PLAY", "MODO DEMO")
    troca(0x4605, "LOADING", "  LENDO")
    troca(0x460F, "AREA", "FASE")
    troca(0x4EC4, "PLAYER SPEED", "VELOCIDADE")
    troca(0x4ED3, "LEVEL", "GRAU")
    troca(0x5AE8, "ALESTE2 SOUND TEST MODE", "ALESTE2 TESTE DE SOM")
    troca(0x5B02, "NUMBER SELECT", "ESCOLHA O SOM")
    troca(0x5B12, "GAME MODE SELECT", "DIFICULDADE")
    troca(0x5B25, "LEVEL", "GRAU")
    troca(0x6AA5, "LEV", "NV")
    troca(0x6AAB, "AREA", "FASE")


def main():
    discos = [bytearray(open(a, "rb").read()) for a in sys.argv[1:4]]
    for d, s in zip(discos, SHA1):
        if hashlib.sha1(d).hexdigest() != s:
            sys.exit("Disco diferente do esperado (sha1 %s, esperava %s)" % (hashlib.sha1(d).hexdigest(), s))
    disco1(discos[0])
    for d in discos[1:]:
        jogo(d)
        i = armas.SETOR * 512
        d[i:i + 32768] = armas.traduz(d[i:i + 32768])
    os.makedirs(sys.argv[4], exist_ok=True)
    for n, d in enumerate(discos, 1):
        assert len(d) == 737280
        open(os.path.join(sys.argv[4], "Aleste2-ptbr-disco%d.dsk" % n), "wb").write(d)


if __name__ == "__main__":
    main()
