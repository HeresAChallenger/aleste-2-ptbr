# Aleste 2 (MSX2): tradução não oficial para português do Brasil

Tradução de fãs de **Aleste 2** (Compile, 1989, MSX2), feita a partir da versão japonesa, com acentos, cedilha e letras minúsculas.

> **Status: beta 2.** Os textos da história e dos menus estão traduzidos, mas o jogo ainda não foi jogado do começo ao fim em português. Se você jogar, [relate o que encontrar](../../issues/new/choose).

## O que está em português

- Abertura, cena depois da fase 4, narrações e final.
- Títulos dos créditos, avisos de troca de disco e menu de continuação.
- Tela de escolha de armas, com as legendas das sete armas.
- Textos do painel, como FASE e NV (nível).

O jogo chama os discos de demo, A e B. Na tradução, eles são **disco 1, disco 2 e disco 3**.

Continuam como no original as vozes, os letreiros AREA e GAME OVER, e SC, TIME e ARMO no painel.

## O que você precisa

As imagens dos três disquetes japoneses originais, feitas a partir do seu próprio jogo, em `.dsk` de 737.280 bytes (720 KB). **Este repositório não contém o jogo**, e pedidos de discos serão fechados.

| Disco | Japonês original (SHA-256) | Em português, beta 2 (SHA-256) |
|---|---|---|
| 1 | `7f4a4c6baac55191486efb4496fcfa94c9ea48ddf9255c0a7ad686c32ad1367a` | `9dbe58294be4c5f27527517681b1af08155f2d9415e727155b183b07ee11e480` |
| 2 | `5f702992ab81844bccbe977a11607d79d0c57668d029981596fd53b1aa99d3bd` | `cc1274b8889016901979684888b7363106812d62ee0d74bec48b286a5599d975` |
| 3 | `a9245f7c641da5af6df4419e54a1b0d18dd8220013abc5dca958992c266c9c24` | `c7ec4f1243f786eb1912c055173c7ff85004f83ae6cd4fc509cde0fcba066030` |

Há cópias diferentes dos mesmos discos em circulação, algumas incompletas. O patch só serve para as da tabela, e não para discos já traduzidos para outra língua.

## Como aplicar

1. Baixe os três arquivos `.bps` da pasta [`patch`](patch).
2. Abra o [Rom Patcher JS](https://www.marcrobledo.com/RomPatcher.js/) no navegador ou o Floating IPS (Flips) no computador. O Lunar IPS não abre arquivos BPS.
3. Para cada disco, escolha a imagem japonesa e o patch de mesmo número, e salve o resultado com outro nome, terminado em `.dsk`.

Se o programa avisar que o arquivo não confere, compare o SHA-256 dele com o da tabela.

**Se você já usa a beta 1:** só os discos 2 e 3 mudaram. Aplique os patches novos nas imagens japonesas, e não nas já traduzidas.

## Como jogar

É preciso um MSX2 com drive. Comece pelo **disco 1** para ver a abertura, ou pelo **disco 2** para ir direto ao jogo. Quando a tela pedir outro disco, troque a imagem no mesmo drive e aperte o botão.

## O que já foi conferido

| Parte | Situação |
|---|---|
| Abertura, tela de armas, trocas de disco, menu de continuação e início das fases 1 e 5 | Vistos no openMSX |
| Cena da fase 4, narração final e créditos | Vistos no openMSX, indo direto para o fim das fases 4 e 8 |
| Narração mostrada depois da cena da fase 4 | Vista em parte no openMSX |
| **Jogo completo, do começo ao fim** | **Ainda não testado** |
| **MSX real** | **Ainda não testado** |

O openMSX foi usado com uma BIOS livre e leitura de disco simulada.

## Encontrou um erro?

[Abra um relato](../../issues/new/choose) se vir erro de português, texto cortado, travamento ou problema na troca de disco. Mande uma foto da tela e diga em que parte do jogo estava. Para propor a correção você mesmo, leia o [CONTRIBUTING.md](CONTRIBUTING.md).

## Créditos e aviso legal

**Projeto e curadoria:** Rafael "Riris" Barbosa ([@HeresAChallenger](https://github.com/HeresAChallenger)).

**Coautoria:** Claude (Anthropic), que fez a maior parte do trabalho técnico e da tradução.

**Fonte dos diálogos:** baseada na 6x13 "misc-fixed" do X11, de domínio público.

Aleste 2 foi criado pela Compile e pertence aos seus detentores de direitos. Este é um projeto de fãs, gratuito, sem fins comerciais e sem vínculo com eles nem apoio deles.

As ferramentas têm [licença MIT](LICENSE). A licença não cobre o jogo, nem a tradução dos textos dele.
