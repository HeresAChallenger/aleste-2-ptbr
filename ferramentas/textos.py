"""Textos em português do Aleste 2. Quebras de linha com |."""

# Abertura (disco 1, setor 128). Endereço da mensagem japonesa -> texto.
ABERTURA = {
    0x657B: 'Cruzador terrestre "Shinano"',
    0x6586: 'Capitão, assim que sairmos deste|cinturão de asteroides, vamos acelerar.',
    0x65A6: 'Muito bem. Esta nova nave, a "Shinano",|é mesmo magnífica.',
    0x65BC: 'Se ao menos o coronel Wizen também|tivesse vindo para a Força Espacial...',
    0x65D9: 'Ugh! O q... O que é isso?!',
    0x65E6: 'Nave espacial confirmada à frente.|Parece vir do terceiro planeta.',
    0x661C: 'Estrategista Brafwell',
    0x65FD: 'Hunf! Então esses humanos inferiores|já aprenderam a sair para o espaço.',
    0x6628: 'O que faremos, Majestade?',
    0x6636: 'Estão me atrapalhando a vista...|Eliminem!',
    0x6644: 'Imperador Gaizel, de Vagant',
    0x6653: 'Sim, senhor!',
    0x6657: 'Preparem o canhão térmico da proa!',
    0x6662: 'Estrategista Rosa',
    0x666B: 'Fonte de calor intenso se aproximando!',
    0x6677: 'Enviem um SOS ao quartel-general,|rápido...',
    0x6687: 'N-Não! Aaaaaah...!',
    0x6692: 'Não existe, em todo o universo,|quem possa se opor a nós, os Vagant!',
    0x66AF: 'Vamos! Este será o nosso|próximo paraíso!!',
    0x66BE: 'Nova York, 2039 d.C.',
}

# Cena depois da fase 4 (disco 1, setor 608)
CENA = {
    0x5C67: 'Ah! O que é aquilo?',
    0x5C6F: 'Heh, heh, heh... Então você|conseguiu chegar até aqui...',
    0x5C86: 'Nada mau para uma criatura inferior.',
    0x5C93: 'Subestimar a humanidade|foi o seu fim!',
    0x5CA9: 'Heh... Quanta ingenuidade, humana.',
    0x5CB5: 'Você caiu direitinho na armadilha|do nosso imperador, Gaizel.',
    0x5CD3: 'Eu a atraí para esta outra dimensão|para ganhar tempo, enquanto|dominamos a Terra.',
    0x5CFA: 'Neste espaço, o tempo passa dezenas|de vezes mais devagar|do que no espaço normal.',
    0x5D1A: 'O q... O que disse?!',
    0x5D24: 'Lá fora, a esta altura,|já devem ter passado três meses.',
    0x5D37: 'A Terra é um mar de chamas!',
    0x5D40: 'Gwaaaah! Garota, você também|vai apodrecer aqui,|junto comigo!!!',
    0x5D70: 'Ogwaaaaaaaah!!',
    0x5D7D: 'Consegui! Voltei para|o espaço normal!',
    0x5D92: 'Mas... se o que ele disse|for verdade...',
}

# Narração dos discos 2 e 3 (setores 188 e 189): (coluna em pontos, linha, texto), até 30 letras por linha
NARRA_FASE4 = """
Entre os destroços, Brafwell,
triunfante, revelou uma
verdade terrível.

Aquela outra dimensão era uma
armadilha para deter Ellinor.
Enquanto isso, três meses já
tinham se passado na Terra.

Com a derrota de Brafwell,
a dimensão desapareceu.

Depressa, Ellinor!
A Terra corre perigo!!
"""
NARRA_FINAL = """
Sem Gaizel, os Vagant já não
eram ameaça. A Terra se salvou.
Missão cumprida, os colegas
receberam Ellinor com carinho,
mas ela não estava feliz.
E Ellinor não sabia: perto do
mar onde o pai dela tombou e
onde ela lançou flores, Rosa,
dos Vagant, tinha escapado...
Talvez esta história ainda não
tenha terminado.
"""
NARRA_BALEIA = """
E ninguém sabia: no meio do
Pacífico, montado numa baleia,
Ray Wizen voltava para casa,
na pura garra.
  (Mas que sujeito é esse?)
"""

# Créditos: 16 letras por linha, trocadas no lugar
CREDITOS = {
    'PRODUCE': 'PRODUTOR', 'GAME DESIGN': 'PROJETO DO JOGO', 'PROGRAM': 'PROGRAMAÇÃO',
    'GRAPHIC': 'GRÁFICOS', 'SOUND': 'SOM', 'SOUND EFFECT': 'EFEITOS SONOROS',
    'MANUAL': 'MANUAL', 'ILLUSTRATOR': 'ILUSTRAÇÃO', 'SPECIAL THANKS': 'AGRADECIMENTOS',
}
