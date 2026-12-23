# Como contribuir

## Relatar um erro

Use um dos [formulários](../../issues/new/choose). Um erro por relato facilita a correção.

**Não envie os discos do jogo, links para eles nem o texto japonês extraído**, em relatos ou em pull requests. Capturas de tela podem.

## Corrigir um texto

As falas, as narrações e os créditos ficam em `ferramentas/textos.py`. Nas falas, `|` muda de linha. Não altere o número no começo da linha. As mensagens de troca de disco e os menus ficam em `ferramentas/monta.py`, e as legendas da tela de armas, em `ferramentas/armas.py`.

## Gerar os discos e os patches

Com Python 3, o montador `pasmo` e as imagens dos três discos japoneses:

```sh
cd ferramentas
mkdir saida
python3 monta.py disco1.dsk disco2.dsk disco3.dsk saida
python3 bps.py disco1.dsk saida/Aleste2-ptbr-disco1.dsk novo-disco1.bps
```

O `monta.py` para com um erro se um texto não couber. Os detalhes estão em [docs/notas-tecnicas.md](docs/notas-tecnicas.md).
