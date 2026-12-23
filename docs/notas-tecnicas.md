# Aleste 2 (MSX2, Compile, 1989) em português: notas técnicas

Versões e defeitos conhecidos vêm de pesquisa pública de 2026-12-23. O resto foi visto nos discos.

## Formato (conferido nas imagens dos discos)
- 720 KB sem sistema de arquivos: tudo é lido por setor. Base: as cópias sem "a" no nome (SHA1 em README.md).
- As cópias "a" não servem: o disco 1 não tem os dados dos créditos e o disco 3 é outro disco 2.
- Disco 1: setor 19 carregador (entradas C006h abertura, C009h cena da fase 4, C00Ch créditos); 128 abertura; 608 cena;
  896 créditos (o original lê 12 setores, a tradução lê 13); 160 letreiro em 1 bit por ponto. Cada bloco roda em 4000h.
- Discos 2 e 3: setor 128 programa em 4000h (igual nos dois); 188 narração da fase 4 e 189 final, em B800h.

## Textos
- Cenas: roteiro em bytes, texto pelo comando 06. A rotina de letra foi trocada por uma proporcional, fonte 6x13 do X11 (domínio público).
- Mensagens dos discos 2 e 3: 492Ah a 4A6Eh, rotina 6CF3h, letra da BIOS. Códigos 80h ou mais usam a tabela de acentos própria.
- A mensagem 4958h ("Para pular a cena") não tem ponteiro: é lida logo depois da 492Ah.
- D83Eh é a fase. Para testar o fim de fase: D83Eh = 4 ou 8, C6FDh = 0 e PC = 481Ah.
- Tela de armas (beta 2, `armas.py`): folha de 256x256 pontos sem compressão no setor 192 dos discos 2 e 3; cada arma ocupa 40x64 pontos.
- Letreiros da fase: sprites no setor 1288 ("CL/AREA" em +128, "GAME/OVER" em +192). "AREA" parece dividir letras com "CLEAR"; conferir antes de mudar.
- Montagem: `python3 monta.py DISCO1 DISCO2 DISCO3 PASTA`.

## Versões existentes
- Inglês: há patch IPS (site do BiFi). Um usuário relatou que a demonstração continuou em japonês.
  https://www.msx.org/forum/msx-talk/software/aleste-2-english
- Inglês comercial para Windows (WOOMB / ProjectEGG).
- ROM do ricbit: 2 MB. ROM de José Ángel Morente (2023): 738 KB, ASCII8, com correções para Turbo R.
  https://www.msx.org/forum/msx-talk/software/aleste-2-rom-version-patched-by-jos%C3%A9-%C3%A1ngel-morente
- Português: nenhuma encontrada.

## Defeitos conhecidos do original (mantidos na tradução)
- Partida pelo disco 1: a dificuldade pode ficar no difícil (variável não inicializada).
- Espaço durante a rolagem da abertura pode travar.
- As rotinas de FM falham em CPU rápida (R800).

## MiSTer (Readme do core, lido em 2026-12-23)
- Só .DSK cru: 720K, 640K, 360K, 320K. Aceita troca de disco e gravação.
- A base de CRC32 (vampier.db) é para ROM; o Readme não menciona CRC para disquete. Não testado no aparelho.

## Falta
Testar no MiSTer e jogar do começo ao fim. Em aberto: "AREA" e "GAME OVER".
