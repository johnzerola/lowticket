"""Original recipes and beginner crochet guide; practical validation is explicit."""
import importlib.util
from pathlib import Path
spec=importlib.util.spec_from_file_location('core',Path(__file__).with_name('author_core.py'))
core=importlib.util.module_from_spec(spec);spec.loader.exec_module(core)
c=core.chapter

croche={
 'slug':'croche-do-zero','title':'Crochê do Zero','subtitle':'Pontos básicos, prática guiada e um pequeno cesto para começar',
 'kind':'crochet','theme':{'ink':'#50354A','paper':'#F6EFE3','accent':'#306C68','heading_font':'DejaVu Serif'},
 'validation':'Guia e contagens escritos/revisados editorialmente; o cesto não foi executado nesta produção. Revisão por crocheteira e teste com iniciante pendentes. Ilustração da capa não é fotografia da peça executada.',
 'chapters':[
c('Um começo com espaço para aprender', '''
Crochê é uma sequência de movimentos que cria laçadas e pontos. No começo, reconhecer onde inserir a agulha pode exigir mais atenção do que fazer o movimento. Este guia propõe um caminho pequeno: conhecer o material, treinar correntinhas e ponto baixo, ler a própria peça e acompanhar um cesto simples.

Você não precisa produzir uma peça perfeita na primeira tentativa. Desmanchar alguns pontos é parte do trabalho. O que ajuda é saber onde parou, quantos pontos esperava encontrar e qual movimento deseja repetir.

Esta edição contém instruções e contagens desenvolvidas para aprendizagem. O cesto ainda precisa de execução e revisão prática por alguém experiente antes de ser apresentado comercialmente como molde testado. A imagem da capa é uma ilustração editorial, não prova de uma peça realizada. Não são fornecidos vídeos nesta edição.

Use o complemento digital para marcar a etapa, contar carreiras e registrar o material. Ele não verifica seus pontos automaticamente: contar e observar a peça continuam sendo parte da prática.
'''),
c('Escolha poucos materiais', '''
Para a primeira prática, procure um fio de cor clara e superfície relativamente lisa, em que as laçadas possam ser vistas. Fios muito escuros, peludos ou com efeitos podem dificultar a observação. A cor não altera a regra do ponto; é uma escolha para enxergar melhor o trabalho.

Confira no rótulo a composição e a faixa sugerida de agulha. Use a sugestão como ponto de partida, não como garantia de tamanho. A combinação entre fio, agulha e sua tensão influencia a peça. Para um cesto mais firme, um fio de algodão com estrutura pode ser útil; confirme se a agulha permite trabalhar sem forçar a mão.

Separe tesoura adequada, marcador de pontos e agulha de tapeçaria compatível com o fio. Um pedaço de fio contrastante pode servir como marcador, desde que não se prenda à peça. Guarde pontas e ferramentas com segurança, especialmente perto de crianças e animais.

Não compre um conjunto grande para iniciar. Uma combinação de fio e agulha, uma pequena amostra e um registro do que funcionou oferecem uma base mais útil para a próxima escolha.
''',['Fio e composição','Agulha escolhida','O que consigo observar nas laçadas']),
c('Segure sem apertar', '''
Há diferentes maneiras de segurar a agulha, inclusive como lápis ou como faca. Procure uma posição que permita movimentar o gancho sem apertar excessivamente. A mão que segura o fio ajuda a orientar a tensão; não precisa imobilizá-lo com força.

Deixe o novelo desenrolar sem resistência e mantenha a peça apoiada de forma confortável. Faça pausas e ajuste postura e iluminação. Dor, dormência ou desconforto persistente não são requisitos para aprender: interrompa e procure orientação adequada se necessário.

Faça uma laçada inicial ajustável simples para começar as correntinhas. Ela deve deslizar o suficiente para que a agulha se mova. A laçada que está na agulha não é contada como correntinha pronta.

Se o fio escapa, diminua a velocidade e observe o ângulo do gancho. Se a agulha não passa, confira se apertou demais a laçada. Mudar um pequeno ajuste por vez ajuda a perceber o que estava dificultando o movimento.
''',['Posição que experimentei','Ajuste que deixou o movimento mais confortável']),
c('Correntes: reconhecer cada elo', '''
Com uma laçada na agulha, passe o fio sobre o gancho e puxe-o através da laçada. Você formou uma correntinha. Repita devagar, permitindo que os elos tenham espaço para a agulha passar na etapa seguinte.

Observe a frente da corrente: cada elo lembra um pequeno V. Conte os elos prontos, sem incluir a laçada na agulha. Para praticar, faça onze correntinhas. Conte de novo antes de iniciar a primeira carreira de pontos baixos.

Se os primeiros elos estiverem muito apertados, prefira recomeçar uma corrente curta a forçar repetidamente a agulha. A regularidade aparece com observação e prática, e não exige que todos os elos fiquem iguais agora.

Guarde uma amostra inicial para comparar mais tarde. Registre a agulha e o fio, pois mudar o material pode alterar bastante a sensação do movimento.
''',['Quantidade de correntinhas que contei','Qual elo foi mais difícil de enxergar']),
c('Ponto baixo, movimento por movimento', '''
Para a amostra iniciada com onze correntinhas, insira a agulha na segunda correntinha a partir da agulha. A primeira fica como espaço de altura; a laçada na agulha não é uma correntinha. Escolha uma laçada visível do elo de base e mantenha o mesmo modo de inserção durante a carreira.

Passe o fio sobre a agulha e traga uma laçada através da base. Agora há duas laçadas na agulha. Passe o fio novamente e atravesse as duas. Esse é um ponto baixo completo.

Faça um ponto baixo em cada correntinha restante: a carreira terá dez pontos baixos. No topo de cada ponto, procure um V. Esse reconhecimento será útil para a carreira seguinte.

Ao terminar, faça uma correntinha para virar. Ela serve como altura nesta amostra e não conta como ponto. Vire o trabalho e faça o primeiro ponto baixo no primeiro ponto da carreira anterior, pegando as duas alças do V. Continue até o último ponto: novamente serão dez.
''',['Pontos esperados: 10 — pontos que contei','Consigo localizar o primeiro e o último ponto?']),
c('Faça uma amostra de seis carreiras', '''
Continue a amostra por seis carreiras de dez pontos baixos. Antes de virar, conte os pontos. Use um marcador no primeiro e no último se isso ajudar a enxergar as bordas. Não conte a correntinha de altura como um décimo primeiro ponto.

Se a largura diminuir, procure um ponto que deixou de receber o movimento, especialmente na borda. Se aumentar, observe se fez dois pontos na mesma base por engano. Uma inclinação ou curva também pode envolver tensão e modo de inserção; não conclua apenas pela aparência sem contar.

Para corrigir um erro localizado, retire a agulha com cuidado e desfaça os pontos até um local reconhecível. Recoloque a laçada na agulha e refaça a sequência. Se não souber onde ocorreu a mudança, uma nova amostra curta pode ser mais informativa do que tentar salvar uma peça confusa.

Ao finalizar, deixe uma ponta de fio suficiente para arrematar e pratique esconder a ponta com a agulha de tapeçaria, sem criar um volume que force o tecido. A amostra é um exercício; não precisa receber uma função decorativa.
''',['Contagem por carreira','Onde encontrei um erro','Como corrigi ou decidi recomeçar']),
c('Leia o vocabulário do projeto', '''
Neste guia, **corr** significa correntinha; **pb**, ponto baixo; **pbx**, ponto baixíssimo; **aum**, aumento de dois pontos baixos na mesma base. A laçada que está na agulha não entra na contagem dos pontos prontos.

“Repetir seis vezes” significa executar o grupo inteiro seis vezes. Por exemplo, “1 pb e 1 aum, repetir seis vezes” usa doze pontos de base e produz dezoito pontos na nova volta. Um aumento produz dois pontos e consome apenas uma base.

Nomenclaturas mudam conforme idioma e região. O ponto baixo brasileiro corresponde ao *single crochet* na terminologia dos Estados Unidos e ao *double crochet* na britânica. Por isso, não misture siglas de duas receitas sem verificar a convenção utilizada.

No topo do ponto há duas alças. Trabalhar normalmente neste projeto significa pegar as duas. “Somente pela alça de trás” usa a alça mais distante de você na orientação de trabalho. A instrução aparece numa volta específica da base e não muda automaticamente todas as voltas seguintes.
''',['Sigla que quero revisar','Como reconheço as duas alças']),
c('Prepare o cesto e o começo circular', '''
O projeto é um pequeno cesto aberto, sem alças, para organizar objetos leves e secos. Não tem função de suporte de peso, proteção térmica, contato alimentar ou segurança infantil. O tamanho final depende do material e da tensão; não há dimensão física validada nesta edição.

O trabalho é feito em espiral, sem unir cada volta. Use um marcador no primeiro ponto de cada volta e mova-o quando começar a próxima. Essa referência é importante para não somar ou perder pontos ao redor do círculo.

Para um começo simples, faça duas correntinhas e trabalhe seis pontos baixos na segunda correntinha a partir da agulha. Marque o primeiro dos seis pontos. Essa base pode deixar um pequeno orifício. Não confunda o nó inicial nem a correntinha com pontos extras.

Quem já domina um anel ajustável pode fazer os mesmos seis pontos no anel, mas essa técnica não é necessária para seguir a alternativa descrita. Antes de prosseguir, confira se consegue localizar os seis Vs e mover a agulha sem esforço excessivo.
''',['Material do cesto','Como marquei o início','Contagem inicial: 6']),
c('Base do cesto: seis voltas', '''
Siga as contagens abaixo. Em cada aumento, faça dois pontos baixos completos dentro do mesmo ponto de base. Ao terminar uma volta, conte antes de continuar.

| Volta | Sequência | Total ao terminar |
|---|---|---|
| 1 | Seis pb no começo circular | 6 |
| 2 | Um aum em cada ponto | 12 |
| 3 | Um pb, um aum; repetir seis vezes | 18 |
| 4 | Dois pb, um aum; repetir seis vezes | 24 |
| 5 | Três pb, um aum; repetir seis vezes | 30 |
| 6 | Quatro pb, um aum; repetir seis vezes | 36 |

Confira a base sobre uma superfície sem esticá-la. Uma ondulação pode indicar pontos a mais, aumentos fora da sequência ou uma combinação de material e tensão que pede ajuste. Uma base que fecha como uma tigela cedo demais pode envolver pontos a menos ou tensão apertada.

Primeiro compare a contagem com a tabela. Se os totais estiverem corretos e a base continuar muito deformada, registre a combinação de fio e agulha e procure revisão prática antes de seguir. Não esconda uma dificuldade de construção aumentando a altura das paredes.
''',['Última volta concluída','Contagem observada','Como a base se comporta apoiada']),
c('Suba as paredes', '''
Na volta 7, faça um ponto baixo em cada um dos 36 pontos, pegando **somente a alça de trás**. Não faça aumentos. A volta também termina com 36 pontos. Essa mudança de inserção propõe uma transição da base para a parede; a firmeza precisa ser observada com o material escolhido.

Nas voltas 8, 9, 10, 11 e 12, volte a pegar as duas alças do topo e faça um pb em cada ponto. Cada volta termina com 36 pontos. Mova o marcador e registre a volta concluída, especialmente antes de guardar o trabalho.

Se a parede estiver muito flexível, não aperte a mão até causar desconforto. Firmeza depende de estrutura, fio e agulha. Esse é um ponto a avaliar no teste prático, e não algo que uma contagem correta resolve sozinha.

Para pausar, aumente a laçada de trabalho o suficiente para que não se solte facilmente e guarde a peça sem puxar o fio. Deixe uma nota com a última volta concluída. Ao retornar, confira o marcador e a contagem antes de continuar.
''',['Volta concluída','Total esperado: 36 — total observado','Nota para a próxima sessão']),
c('Borda e arremate', '''
Faça a volta 13 com um pb em cada um dos 36 pontos, pegando as duas alças. Ao concluir, faça um ponto baixíssimo no ponto seguinte para suavizar o encerramento: introduza a agulha, traga o fio e passe-o pela laçada que estava na agulha. Esse fechamento não inicia outra volta de 36 pontos.

Corte deixando uma ponta para esconder com a agulha de tapeçaria, puxe a ponta pela laçada e ajuste sem deformar a borda. Passe a ponta por dentro de pontos da própria peça em mais de uma direção, sem atravessar uma área que fique visivelmente repuxada. Só corte o excesso depois de verificar se o fio está bem acomodado.

Cuide também da ponta inicial. Examine o começo, a borda e os pontos em que houve correção. Não use cola quente, arame ou endurecedor improvisado para compensar um problema estrutural sem conhecer a compatibilidade do material.

Siga a orientação do rótulo para lavagem e secagem. Antes de escolher uma função para o cesto, observe estabilidade, acabamento e conservação. O projeto é de aprendizagem, para objetos leves.
''',['Ponta inicial revisada','Borda e ponta final revisadas','Uso leve que pretendo experimentar']),
c('Seu registro de aprendizagem', '''
Anote o material, a agulha, a contagem e as mudanças realizadas. Se fizer outra peça, esse registro ajuda a comparar sem depender apenas da memória. Fotografe seu próprio processo quando desejar acompanhar a evolução; a comparação mais útil é com a sua amostra anterior.

Uma revisão prática deve conferir se cada movimento está compreensível, se as contagens fecham e se a peça responde ao uso descrito. Um teste com iniciante também observa dúvidas que uma pessoa experiente talvez resolva sem perceber. Essas etapas ainda são necessárias para validar o projeto deste guia.

Referência terminológica consultada: Craft Yarn Council, tabela de abreviações de crochê. O texto, a sequência didática e as instruções desta edição são originais; não reproduzem uma receita de terceiro. A tabela internacional orienta a comparação de termos, não certifica nosso cesto.

No complemento digital, o contador registra o número informado por você. Ele não reconhece a peça por câmera, não conta pontos automaticamente e não substitui a conferência manual.
''',['O que aprendi a reconhecer','Dúvida que quero levar a alguém experiente','O que faria diferente na próxima amostra'])]}


def ing(name, quantity, unit):return dict(name=name,quantity=quantity,unit=unit)
def recipe(title,time,equipment,ingredients,steps,note):
    return dict(title=title,time=time,portions=2,equipment=equipment,ingredients=ingredients,steps=steps,note=note)
I=ing
RECIPES=[
recipe('Arroz com cenoura e ervilha','25–35 minutos','Panela com tampa',
 [I('arroz cru',140,'g'),I('cenoura',100,'g'),I('ervilha cozida ou congelada',80,'g'),I('cebola',40,'g'),I('azeite',10,'ml'),I('água',320,'ml')],
 ['Lave os vegetais e prepare a cenoura em cubos pequenos e a cebola picada. Use ervilha pronta para cozinhar conforme sua embalagem.',
 'Aqueça o azeite em fogo médio e refogue a cebola sem queimar. Junte a cenoura e mexa por alguns minutos; acrescente o arroz.',
 'Adicione a água e cozinhe em fogo baixo, com a tampa parcialmente fechada conforme a panela. Junte a ervilha perto do final, respeitando o tempo de cocção indicado na embalagem.',
 'Confira se o arroz está cozido. Se faltar líquido e o grão ainda estiver firme, acrescente um pouco de água quente e continue. Desligue e deixe repousar brevemente antes de soltar com um garfo.'],
 'A absorção depende do tipo de arroz. As porções são estimadas; sirva com um acompanhamento de sua escolha. Sal e temperos são opcionais e devem ser ajustados ao paladar.'),
recipe('Macarrão com molho de tomate simples','20–30 minutos','Duas panelas e escorredor',
 [I('macarrão seco',160,'g'),I('tomate',300,'g'),I('cebola',50,'g'),I('alho',1,'dente'),I('azeite',10,'ml'),I('água',1500,'ml')],
 ['Lave e corte os tomates. Pique a cebola e o alho. Se usar molho pronto no lugar do tomate, confira a embalagem e ajuste o líquido.',
 'Refogue cebola e alho no azeite em fogo médio. Acrescente o tomate e cozinhe até amaciar, mexendo e adicionando pequenas quantidades de água se necessário.',
 'Cozinhe o macarrão em água fervente pelo tempo indicado na embalagem. Prove a textura com utensílio limpo, sem usar o mesmo utensílio já levado à boca.',
 'Escorra e misture ao molho quente. Se precisar, use um pouco da água de cozimento para ajustar a consistência. Sirva logo após o preparo.'],
 'O tipo de macarrão muda o tempo de cocção. A receita pode conter trigo e ovos conforme o produto escolhido; confira os ingredientes da embalagem.'),
recipe('Omelete de abobrinha','15–25 minutos','Frigideira antiaderente com tampa',
 [I('ovos',4,'unidade'),I('abobrinha',150,'g'),I('cebola',40,'g'),I('azeite',10,'ml')],
 ['Lave a abobrinha e corte em pedaços pequenos. Quebre cada ovo primeiro em um recipiente separado, confira e transfira para uma tigela limpa. Bata com um garfo.',
 'Refogue cebola e abobrinha no azeite até amaciarem. Distribua os vegetais pela frigideira e acrescente os ovos batidos.',
 'Cozinhe em fogo baixo com tampa, sem deixar a base queimar. Vire com cuidado somente se isso for seguro com sua frigideira e utensílios.',
 'O centro deve ficar completamente cozido. Para conferir com termômetro culinário, pratos com ovos devem alcançar 71 °C. Não use apenas a cor da base para decidir.'],
 'Contém ovos. Uma frigideira menor produz uma omelete mais alta e pode exigir mais tempo para cozinhar o centro.'),
recipe('Frango de panela com cenoura','30–45 minutos','Panela com tampa e termômetro culinário',
 [I('frango cru sem osso',300,'g'),I('cenoura',150,'g'),I('cebola',70,'g'),I('tomate',150,'g'),I('azeite',10,'ml'),I('água',180,'ml')],
 ['Use tábua e utensílios separados para o frango cru. Não lave o frango cru: respingos podem espalhar contaminação. Corte os vegetais lavados antes de manipular a carne, ou higienize as superfícies entre etapas.',
 'Refogue a cebola no azeite e adicione o frango em pedaços. Mexa para aquecer as superfícies, sem considerar essa etapa suficiente para torná-lo seguro.',
 'Junte tomate, cenoura e água. Tampe e cozinhe em fogo moderado, mexendo e acrescentando líquido se necessário para não secar.',
 'Confira o maior pedaço com termômetro: frango deve alcançar pelo menos 74 °C no interior. Continue cozinhando se não alcançar. Use utensílio limpo para servir.'],
 'A duração varia com o tamanho dos pedaços e a panela. Cor e ausência de líquido rosado não substituem a conferência de temperatura.'),
recipe('Lentilha com legumes','35–50 minutos','Panela com tampa',
 [I('lentilha seca',160,'g'),I('cenoura',120,'g'),I('cebola',60,'g'),I('alho',1,'dente'),I('azeite',10,'ml'),I('água',650,'ml')],
 ['Escolha a lentilha, retire eventuais resíduos e lave conforme as orientações do fabricante. Confira se a embalagem pede demolho ou outro preparo.',
 'Refogue cebola e alho no azeite. Junte a cenoura em cubos, a lentilha e a água.',
 'Cozinhe em fervura moderada até a lentilha ficar macia e bem cozida. Mexa e observe o líquido; acrescente água quente se necessário.',
 'Ajuste a consistência ao final, deixando mais caldo ou cozinhando brevemente sem tampa. Sirva com um acompanhamento que combine com sua refeição.'],
 'O tipo e a idade da lentilha alteram o tempo. Não use a duração sugerida como único critério de cocção.'),
recipe('Salada de grão-de-bico','15–20 minutos com grão já cozido','Tigela, faca e escorredor',
 [I('grão-de-bico cozido e escorrido',300,'g'),I('tomate',180,'g'),I('pepino',120,'g'),I('cebola',30,'g'),I('azeite',15,'ml'),I('suco de limão',15,'ml')],
 ['Use grão-de-bico já cozido corretamente e conservado sob refrigeração ou produto enlatado pronto para uso. Confira validade e integridade da embalagem.',
 'Lave os vegetais e faça a higienização adequada aos que serão consumidos crus, seguindo orientação sanitária e rótulo de produto próprio para alimentos quando utilizado.',
 'Corte os vegetais e misture ao grão-de-bico em tigela limpa. Acrescente azeite e limão e misture delicadamente.',
 'Sirva em seguida ou mantenha em recipiente fechado sob refrigeração. O limão dá sabor, mas não substitui higienização nem conservação refrigerada.'],
 'A receita começa com grão cozido; o tempo não inclui demolho e cocção do grão seco. É uma preparação fria.'),
recipe('Sopa de abóbora e batata','30–45 minutos','Panela e amassador ou mixer apropriado',
 [I('abóbora descascada',450,'g'),I('batata',150,'g'),I('cebola',60,'g'),I('azeite',10,'ml'),I('água',650,'ml')],
 ['Corte abóbora e batata em cubos de tamanho semelhante. Se a casca da abóbora for difícil, escolha uma versão já preparada por fornecedor adequado em vez de forçar o corte.',
 'Refogue a cebola no azeite. Junte os legumes e a água e cozinhe até ficarem macios.',
 'Amasse na própria panela ou use equipamento apropriado seguindo as instruções para líquidos quentes. Não feche líquido muito quente em um liquidificador inadequado.',
 'Volte ao aquecimento se necessário e ajuste a consistência com água quente. Sirva em temperatura segura para quem vai consumir.'],
 'O ponto pode ficar rústico, com pedaços, sem perder a proposta. Equipamentos e variedade de abóbora alteram a textura e o tempo.'),
recipe('Cuscuz de milho com ovo','25–35 minutos','Cuscuzeira ou equipamento indicado na embalagem e panela',
 [I('flocos de milho para cuscuz',120,'g'),I('água',90,'ml'),I('ovos',2,'unidade'),I('azeite',5,'ml')],
 ['Hidrate os flocos com a água e deixe descansar pelo período indicado pelo fabricante. A proporção pode variar: siga a embalagem se ela indicar outra medida.',
 'Prepare a cuscuzeira sem deixar a água tocar a parte do cuscuz. Distribua os flocos sem compactar e cozinhe no vapor conforme as instruções do equipamento.',
 'Em outra panela, cozinhe os ovos até clara e gema ficarem firmes. Resfrie o suficiente para manipular e descasque com mãos e utensílios limpos.',
 'Solte o cuscuz, distribua o ovo e finalize com o azeite. Sirva logo após o preparo, cuidando do vapor ao abrir o equipamento.'],
 'Contém ovos. Não improvise uma montagem instável de panelas para produzir vapor; use equipamento apropriado.'),
recipe('Sanduíche de atum e pepino','10–15 minutos','Tigela e faca',
 [I('atum em conserva escorrido',120,'g'),I('pão de forma',4,'fatia'),I('pepino',100,'g'),I('iogurte natural',50,'g'),I('suco de limão',5,'ml')],
 ['Confira o atum, abra a embalagem e escorra. Separe o que será usado com utensílio limpo; cuide do restante conforme a orientação da embalagem.',
 'Lave e higienize o pepino para consumo cru. Corte em fatias finas. Misture o atum ao iogurte e ao limão.',
 'Distribua a mistura em duas fatias de pão, acrescente o pepino e feche com as outras duas.',
 'Consuma em seguida ou mantenha refrigerado até servir. Para transportar, use condição adequada de refrigeração; não deixe o recheio perecível em uma bolsa comum por horas.'],
 'Contém peixe e leite; o pão pode conter trigo, soja e outros ingredientes. Confira rótulos em caso de alergia.'),
recipe('Panqueca de banana e aveia','15–25 minutos','Tigela e frigideira com tampa',
 [I('banana sem casca',180,'g'),I('ovos',2,'unidade'),I('aveia em flocos finos',50,'g'),I('azeite',5,'ml')],
 ['Amasse a banana com um garfo. Quebre e confira os ovos em recipiente separado e misture à fruta.',
 'Junte a aveia e deixe a mistura repousar brevemente enquanto aquece a frigideira em fogo baixo com uma pequena quantidade de azeite.',
 'Faça panquecas pequenas e não muito espessas. Cozinhe dos dois lados, com cuidado ao virar, até o interior ficar cozido.',
 'Para conferir com termômetro, a preparação com ovos deve alcançar 71 °C. Não retire apenas porque a superfície dourou; reduza o fogo se o exterior estiver queimando antes do centro cozinhar.'],
 'Contém ovos. Aveia pode apresentar contaminação por cereais com glúten; quem precisa de restrição deve conferir certificação e orientação individual.'),
recipe('Aveia cremosa com banana','10–20 minutos','Panela pequena',
 [I('leite',400,'ml'),I('aveia em flocos',60,'g'),I('banana sem casca',180,'g')],
 ['Coloque leite e aveia em uma panela com espaço para mexer. Aqueça em fogo baixo a médio, mexendo para não grudar.',
 'Cozinhe até a aveia ficar macia e o líquido engrossar. Se espessar demais antes de cozinhar, acrescente um pouco de leite ou água e continue mexendo.',
 'Amasse parte da banana e misture perto do final. Use o restante em pedaços sobre a porção servida.',
 'Deixe amornar o suficiente para consumir sem queimadura. Não deixe a panela sem atenção, pois o leite pode subir durante a fervura.'],
 'Contém leite. Bebida vegetal pode mudar textura, ingredientes e alergênicos; não é uma substituição nutricional equivalente por padrão.'),
recipe('Legumes assados do cotidiano','40–60 minutos','Assadeira e forno',
 [I('batata',350,'g'),I('cenoura',180,'g'),I('abobrinha',180,'g'),I('azeite',20,'ml')],
 ['Preaqueça o forno a aproximadamente 200 °C. Lave os vegetais e corte batata e cenoura em pedaços menores que os da abobrinha, para aproximar os tempos.',
 'Misture com azeite e distribua na assadeira sem amontoar demais. Use temperos de sua preferência, se desejar.',
 'Asse, mexendo na metade do processo com utensílio adequado. Observe o forno: tempo, posição e quantidade na assadeira alteram o resultado.',
 'Retire quando os legumes estiverem cozidos e a batata puder ser perfurada com facilidade. Use proteção térmica e apoie a assadeira em superfície resistente ao calor.'],
 'O tempo inclui uma estimativa de aquecimento e cocção. Uma assadeira muito cheia pode cozinhar no próprio vapor em vez de dourar.'),
recipe('Arroz de forno com legumes','30–45 minutos com arroz pronto','Tigela, refratário e forno',
 [I('arroz cozido',300,'g'),I('cenoura ralada',100,'g'),I('ervilha cozida ou congelada',100,'g'),I('tomate',150,'g'),I('queijo ralado',60,'g'),I('água',50,'ml')],
 ['Use arroz preparado e refrigerado corretamente, preferencialmente do mesmo dia ou do anterior. Não reaproveite arroz que ficou fora da refrigeração por tempo inadequado ou cuja conservação é desconhecida.',
 'Misture o arroz com cenoura, ervilha e tomate em pedaços. Acrescente a água para evitar ressecamento e transfira para um refratário próprio para forno.',
 'Cubra com o queijo e aqueça em forno preaquecido a aproximadamente 180 °C. Proteja com tampa apropriada ou papel indicado para esse uso se estiver ressecando.',
 'Confira o centro: sobras reaquecidas devem alcançar 74 °C. O queijo derretido na superfície não comprova que o interior aqueceu o suficiente.'],
 'Contém leite. Reaquecimento não torna seguro um alimento que foi conservado de maneira inadequada.'),
recipe('Feijão com caldo e tomate','20–30 minutos com feijão pronto','Panela',
 [I('feijão cozido com caldo',400,'g'),I('tomate',150,'g'),I('cebola',50,'g'),I('alho',1,'dente'),I('azeite',10,'ml'),I('água',150,'ml')],
 ['Comece com feijão corretamente cozido e conservado, ou produto pronto para uso. Esta receita não descreve o preparo de grãos crus.',
 'Refogue cebola e alho no azeite. Junte tomate picado e deixe amaciar.',
 'Acrescente o feijão e água conforme a consistência desejada. Amasse uma pequena parte dos grãos para engrossar, se quiser.',
 'Aqueça de maneira uniforme, mexendo. Quando usar feijão refrigerado como sobra, confira 74 °C no centro do preparo antes de servir. Não deixe a panela morna por longo período.'],
 'A quantidade de água depende do caldo inicial. O tempo não inclui cocção do feijão seco; siga instruções seguras específicas para esse preparo.'),
recipe('Salada de batata, cenoura e ovo','30–45 minutos','Panela, escorredor e tigela',
 [I('batata',300,'g'),I('cenoura',100,'g'),I('ovos',2,'unidade'),I('iogurte natural',70,'g'),I('azeite',10,'ml')],
 ['Lave, descasque quando necessário e corte os vegetais. Cozinhe em água até ficarem macios, sem desmanchar. Escorra com cuidado.',
 'Cozinhe os ovos separadamente até clara e gema firmes. Resfrie para manipular e corte com utensílio limpo.',
 'Misture os ingredientes numa tigela limpa quando os vegetais tiverem perdido o excesso de calor. Acrescente iogurte e azeite.',
 'Refrigere prontamente em recipiente adequado se não for servir. Não espere uma grande quantidade esfriar por horas na bancada; divida em recipientes rasos e cuide da refrigeração.'],
 'Contém ovos e leite. Não é preparação para ficar exposta ao calor numa mesa por tempo prolongado.'),
recipe('Creme rústico de milho','20–30 minutos','Panela e garfo ou amassador',
 [I('milho cozido e escorrido',250,'g'),I('leite',300,'ml'),I('aveia em flocos finos',20,'g'),I('cebola',40,'g'),I('azeite',10,'ml')],
 ['Amasse parte do milho com um garfo, mantendo alguns grãos inteiros. Pique a cebola.',
 'Refogue a cebola no azeite e acrescente o milho. Junte o leite e a aveia aos poucos, mexendo para distribuir.',
 'Cozinhe em fogo baixo até a aveia amaciar e o creme engrossar. Mexa o fundo para evitar que grude.',
 'Ajuste com um pouco de líquido se necessário e sirva quente, em temperatura confortável para consumo. A textura desta versão é rústica, não completamente lisa.'],
 'Contém leite. O milho deve estar cozido ou pronto para consumo conforme a embalagem; não utilizar espiga crua sem adaptar a cocção.'),
recipe('Tofu com brócolis e cenoura','25–35 minutos','Frigideira ampla',
 [I('tofu firme',250,'g'),I('brócolis',200,'g'),I('cenoura',100,'g'),I('molho de soja',15,'ml'),I('azeite',10,'ml'),I('água',50,'ml')],
 ['Confira a conservação e as orientações da embalagem do tofu. Escorra e corte em cubos. Lave os vegetais e corte em pedaços pequenos para facilitar a cocção.',
 'Aqueça o azeite e doure o tofu com cuidado, sem mexer o tempo inteiro. Retire para um recipiente limpo se precisar de espaço.',
 'Acrescente cenoura, brócolis e água à frigideira. Tampe por alguns minutos, cuidando para não secar, até os vegetais ficarem cozidos no ponto desejado.',
 'Junte o tofu e o molho de soja e aqueça de maneira uniforme. Prove antes de acrescentar outro tempero salgado.'],
 'Contém soja; muitos molhos de soja também contêm trigo. Confira os rótulos e não trate esta preparação como garantia de dieta específica.'),
recipe('Peixe de forno com tomate','25–40 minutos','Refratário, forno e termômetro culinário',
 [I('filé de peixe cru',300,'g'),I('tomate',180,'g'),I('cebola',70,'g'),I('suco de limão',15,'ml'),I('azeite',10,'ml')],
 ['Mantenha o peixe refrigerado até o preparo. Se estiver congelado, descongele de forma segura, conforme embalagem e orientação sanitária, sem deixá-lo por horas na bancada.',
 'Disponha cebola e tomate cortados num refratário próprio para forno. Acrescente o peixe, limão e azeite. Confira e retire espinhas quando possível, sem prometer ausência total.',
 'Asse em forno preaquecido a aproximadamente 200 °C. Observe a espessura dos filés e evite que o fundo seque; adicione um pouco de água se necessário.',
 'Confira o ponto com termômetro: o interior do peixe deve atingir 63 °C. Retire com proteção térmica e sirva com cuidado para eventuais espinhas.'],
 'Contém peixe. O tempo muda bastante com espessura e temperatura inicial; limão não substitui cocção segura.'),
recipe('Iogurte com fruta e aveia','10–15 minutos','Tigela e faca',
 [I('iogurte natural',300,'g'),I('banana sem casca',180,'g'),I('aveia em flocos',40,'g')],
 ['Confira validade e conservação do iogurte. Separe tigelas e utensílios limpos.',
 'Prepare a banana perto da hora de servir e corte ou amasse conforme preferência.',
 'Distribua o iogurte, a fruta e a aveia entre as duas porções. Se a aveia precisar de preparo específico indicado na embalagem, siga essa orientação.',
 'Consuma em seguida ou mantenha refrigerado. Para transportar, preserve a cadeia de frio e use recipiente apropriado.'],
 'Contém leite. Esta é uma combinação culinária, não uma recomendação nutricional personalizada nem promessa de controle de peso.'),
recipe('Farofa de cenoura','15–25 minutos','Frigideira ou panela ampla',
 [I('farinha de mandioca pronta para uso',100,'g'),I('cenoura',140,'g'),I('cebola',60,'g'),I('azeite',20,'ml')],
 ['Lave e rale a cenoura. Pique a cebola. Use farinha de mandioca própria para uso culinário conforme o rótulo, não produto cru sem preparo indicado.',
 'Refogue a cebola no azeite em fogo médio. Acrescente a cenoura e mexa até amaciar parcialmente.',
 'Reduza o fogo e acrescente a farinha aos poucos, mexendo para distribuir o azeite e evitar que queime.',
 'Cozinhe brevemente até obter a textura desejada e sirva como acompanhamento. Se preferir uma farofa mais úmida, reduza a farinha em um próximo teste e registre o ajuste.'],
 'As porções são de acompanhamento, não de refeição completa. Observe as características da farinha escolhida, que alteram a absorção.')
]

food={
 'slug':'receitas-faceis','title':'Receitas Fáceis','subtitle':'20 ideias para cozinhar com ingredientes do cotidiano',
 'kind':'recipes','theme':{'ink':'#3D3027','paper':'#FFF6DC','accent':'#B43E29','heading_font':'DejaVu Sans'},
 'validation':'20 formulações culinárias completas com tempos e rendimentos estimados, não testadas em cozinha nesta produção. Teste de preparo e revisão culinária pendentes; não vender como receitas testadas.',
 'recipes':RECIPES,
 'chapters':[c('Uma cozinha possível', '''
Este caderno reúne vinte ideias de preparo, pensadas para duas porções estimadas e ingredientes do cotidiano. Ele combina receitas, planejamento de refeições e uma lista de compras. A proposta é reduzir decisões na hora da fome, sem exigir que você cozinhe todas as opções ou compre uma despensa inteira.

As formulações desta edição foram desenvolvidas editorialmente e ainda precisam de teste em cozinha. Tempos, quantidades finais e desempenho dos equipamentos são estimativas, não medições de uma rodada culinária. As ilustrações não são fotografias das receitas preparadas. Use os registros de teste para ajustar o material antes de apresentar a coleção como validada.

Leia uma receita inteira antes de começar. Confira equipamento, quantidade, cocção de ingredientes prévios e alergênicos. Algumas opções partem de arroz, feijão ou grão-de-bico já cozidos; os tempos dessas receitas não incluem preparar o ingrediente seco.

Não há promessa de emagrecimento, dieta terapêutica ou equivalência nutricional entre substituições. Necessidades alimentares específicas podem exigir orientação individual e produtos adequados.
'''),c('Prepare a bancada e cuide dos alimentos', '''
Lave as mãos e use superfícies e utensílios limpos. Separe alimentos crus de alimentos prontos para consumo. Cuide de tábuas e facas depois de manipular carnes, aves e peixe. Não lave frango cru: os respingos podem espalhar microrganismos pela cozinha.

Vegetais consumidos crus precisam de higienização apropriada. Siga orientação sanitária e o rótulo de produto próprio para alimentos, quando usado. Detergente e produtos de limpeza doméstica não são substitutos. Limão e vinagre usados para dar sabor não garantem higienização.

Use um termômetro culinário quando a segurança depende da temperatura interna. Referências consultadas indicam 74 °C para aves e sobras reaquecidas, 71 °C para pratos com ovos e 63 °C para peixe. Cor, crosta ou vapor visível não comprovam sozinhos que o centro atingiu uma temperatura segura.

Refrigere perecíveis prontamente, em geral dentro de duas horas, ou uma hora quando a temperatura ambiente ultrapassar aproximadamente 32 °C. Mantenha a geladeira a 4 °C ou menos e consulte a conservação específica do alimento. O tempo passado fora de refrigeração durante preparo, transporte e serviço também importa.
'''),c('Escolha duas refeições antes de comprar', '''
Comece verificando o que já existe e suas condições de conservação. Escolha duas refeições que usem algum ingrediente em comum, sem exigir que você repita exatamente o mesmo prato. Cenoura, tomate e cebola aparecem em várias opções, mas alimentos comprados não precisam entrar em todas as receitas.

Separe ingredientes secos dos perecíveis e observe o que precisa estar cozido antecipadamente. Uma lista útil distingue “arroz cru” de “arroz cozido”: são entradas diferentes nas receitas, não pesos intercambiáveis. O planejador digital mantém essa distinção.

No mini-site, escolha refeições e a escala de duas, quatro ou seis porções estimadas. A lista soma quantidades com o mesmo nome e unidade, excluindo a água. Ela não converte automaticamente um ingrediente pronto para peso cru, nem arredonda embalagens ou verifica estoque. Confira a lista antes de comprar.

Escalar ingredientes não garante o mesmo tempo de preparo: mais alimento pode exigir outra panela, várias etapas ou mais tempo de cocção. Prefira testar uma quantidade pequena antes de preparar uma porção maior para outras pessoas.
''',['Duas receitas que quero experimentar','Ingredientes que já tenho','O que precisa de preparo antecipado'])]
}
for n,r in enumerate(RECIPES,1):
    ingredients='\n'.join(f"- {i['quantity']} {i['unit']} de {i['name']}" for i in r['ingredients'])
    steps='\n\n'.join(f'{i}. {s}' for i,s in enumerate(r['steps'],1))
    body=f"**Porções estimadas:** {r['portions']}. **Tempo estimado:** {r['time']}.\n\n**Equipamento:** {r['equipment']}.\n\n## Ingredientes\n\n{ingredients}\n\nSal, ervas e outros temperos são opcionais, conforme seu paladar e as características dos produtos.\n\n## Preparo\n\n{steps}\n\n## Observe\n\n{r['note']}"
    food['chapters'].append(c(f'Receita {n} — {r["title"]}',body,['Data do preparo','Tempo e rendimento que observei','Ajuste que faria no próximo teste'],recipe_index=n-1))
food['chapters'] += [c('Guarde, identifique e reaqueça com cuidado', '''
Distribua sobras em recipientes adequados e rasos para facilitar a refrigeração. Identifique a data e não confie só em cheiro ou aparência para decidir segurança. Sobras cozidas costumam ter referência de três a quatro dias sob refrigeração adequada, mas ingredientes, preparo e condições específicas podem exigir prazo menor. Consulte orientações oficiais e o rótulo; para este cardápio, prefira planejar pequenas quantidades.

Não recupere um alimento mal conservado apenas aquecendo novamente. Reaquecimento não corrige todos os riscos criados antes. Aqueça sobras uniformemente até 74 °C e use utensílio limpo para servir. No micro-ondas, siga o fabricante, mexa ou redistribua quando indicado e confira diferentes pontos.

Descongele perecíveis de maneira segura, por exemplo sob refrigeração, e siga a orientação específica do produto. Não deixe carnes ou peixes por horas na bancada para acelerar o processo. Congelar não apaga problemas de conservação que aconteceram antes.

Para levar uma refeição, planeje como manter a temperatura adequada. Uma embalagem fechada por si só não conserva um preparo perecível durante um dia inteiro sem refrigeração.
'''),c('Seu caderno de testes culinários', '''
Faça uma receita por vez e registre o equipamento, o tamanho dos cortes, o tempo real e o rendimento que observou. Uma alteração no forno ou no tipo de ingrediente pode explicar uma diferença importante. Se a receita não funcionar, descreva onde surgiu a dificuldade antes de mudar vários pontos ao mesmo tempo.

Para concluir a validação desta edição, preparar as vinte formulações e revisar clareza, quantidades, cocção, conservação e alergênicos. Ajustar o texto a partir dos resultados e usar imagens próprias do prato realizado quando a oferta prometer demonstração fotográfica.

Referências de segurança consultadas: FoodSafety.gov, tabelas de temperaturas internas mínimas e de conservação refrigerada. As orientações gerais aqui registradas não substituem necessidades individuais, regras sanitárias locais ou instruções do fabricante.

O conteúdo do complemento digital fica neste navegador. Exporte cardápio e registros antes de apagar os dados ou trocar de dispositivo. Não há compra automática, pedido de mercado ou acompanhamento nutricional.
''',['Receita testada','O que observei','Alteração que recomendo registrar'])]

if __name__=='__main__':core.save([croche,food])
