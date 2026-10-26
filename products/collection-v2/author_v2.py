"""Original editorial revision: preserve v1 and write seven v2 source manuscripts."""
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
OUT=Path(__file__).resolve().parent

def ch(title,body,fields=()):
    return dict(title=title,body=body.strip(),fields=list(fields))

def save(book):
    book['edition']='2.0'
    folder=OUT/book['slug'];folder.mkdir(parents=True,exist_ok=True)
    (folder/'book.json').write_text(json.dumps(book,ensure_ascii=False,indent=2)+'\n')

ADDITIONS={
'rotina21':[
ch('Quando o planejamento encontra o dia real', '''
Imagine estas situações como exemplos fictícios, sem um resultado prometido. Você pode usar a que se aproxima do seu dia para revisar uma escolha.

## Chegou uma urgência

Lúcia havia reservado quinze minutos para organizar comprovantes, mas precisou acompanhar uma consulta. Antes de sair, anotou “os comprovantes estão no envelope azul; falta conferir março”. Ela pode retomar desse ponto sem reconstruir tudo. Se nem essa anotação for possível, a próxima sessão começa pela localização dos materiais.

## A tarefa continua grande

“Estudar para a prova” ainda contém muitas decisões. Troque por uma ação que deixa algo observável: selecionar um assunto, ler duas páginas ou responder uma questão. Se a ação exigir um material que você não tem, conseguir esse material passa a ser o próximo passo.

## Nada do caderno está ajudando

Repare se a dificuldade envolve tempo, renda, cuidado de outra pessoa, saúde ou uma condição de trabalho. Um planner não resolve sozinho essas barreiras. Você pode deixar de usar uma atividade, pedir apoio ou procurar orientação adequada. O registro serve para enxergar uma situação, sem medir seu valor pessoal.
''',['Situação que reconheci','Barreira que depende de apoio','Próximo passo que realmente cabe']),
ch('Cartão de retomada para guardar', '''
Copie este roteiro em uma página que consiga encontrar. Ele pode substituir um planejamento completo nos dias difíceis.

1. **Onde parei?** Procure a última referência disponível. Se não houver, escreva o que lembra, sem tentar recuperar todos os dias.
2. **O que preciso fazer agora?** Nomeie uma ação e deixe as outras em uma lista separada.
3. **O que significa encerrar?** Escolha um ponto de parada que possa reconhecer.
4. **Qual apoio falta?** Separe o que depende de você do que exige conversa, recurso ou decisão de outra pessoa.
5. **Onde vou retomar?** Ao parar, deixe a próxima ação e a localização do material.

Na revisão semanal, compare o plano com o que aconteceu. Você pode observar “defini melhor a tarefa” mesmo quando ela não terminou. Um dia sem registro não precisa ser preenchido retroativamente. Se escrever se tornou mais uma obrigação, reduza o caderno a uma frase ou faça uma pausa. Vinte e um dias delimitam este percurso editorial; não representam um prazo científico para criar qualquer hábito.
''',['Minha referência de retomada','Uma prática para manter','Uma exigência para retirar'])],
'rainha-da-casa':[
ch('Uma conversa para dividir o trabalho', '''
Organizar envolve perceber, planejar e acompanhar, além de executar. Se uma pessoa precisa lembrar todas as outras, a distribuição continua desigual. Escolha uma tarefa frequente e converse em um momento possível, fora de uma discussão urgente.

**Exemplo fictício:** “Quando a roupa fica acumulada, eu preciso separar, lembrar e conferir. Você consegue assumir a lavagem de quarta, incluindo verificar o cesto, seguir as etiquetas e guardar o que estiver seco? Se o dia não funcionar, combinamos quando revisar.” A resposta precisa ser um acordo real. Não anote o nome de alguém como responsável antes dessa conversa.

Definam o resultado esperado, os materiais e quando pedir ajuda. Leve em conta idade, deficiência, trabalho, descanso e condições de cada morador. Crianças só participam de tarefas adequadas à idade e supervisionadas; produtos de limpeza, objetos cortantes e aparelhos oferecem riscos e ficam sob responsabilidade adulta.

Depois de uma semana de uso, conversem sobre o que ficou difícil. Uma tarefa esquecida pode revelar que o combinado estava vago ou inviável. Escolham um ajuste concreto, preservando respeito e segurança. O título deste livro não torna uma mulher responsável por todo o serviço doméstico.
''',['Tarefa completa, do planejamento ao fim','Acordo confirmado','Quando revisar']),
ch('Plano para uma semana apertada', '''
Quando o tempo diminui, priorize circulação segura, acesso ao banheiro, preparo de alimentos e descarte adequado de lixo. A ordem depende da casa; alguém com uma necessidade de saúde pode ter orientações adicionais. Aparência de revista pode esperar.

Faça uma passagem curta pelo espaço usado para a próxima atividade. Retire um obstáculo do caminho sem bloquear outra passagem. Separe uma superfície para a refeição. Leve o lixo ao destino adequado e deixe objetos essenciais acessíveis. Se houver risco elétrico, vazamento ou mofo extenso, a solução pode exigir manutenção ou serviço especializado.

Não improvise misturas para ganhar tempo. Siga o rótulo dos produtos, mantenha ventilação quando indicada e guarde-os na embalagem original, longe de crianças e animais. Luvas ou pano não tornam qualquer combinação segura.

Para retomar depois, escolha um ambiente e um ponto de parada. Uma casa com criança pequena ou pessoa dependente muda ao longo do dia. O plano pode acompanhar essa realidade sem prometer que tudo ficará sempre em ordem. Leia também a orientação do CDC sobre limpeza doméstica nas referências desta edição.
''',['Essencial nesta semana','O que pode esperar','Apoio ou manutenção necessários'])],
'21-dias-com-deus':[
ch('Quando a leitura parece distante', '''
Haverá dias em que você não encontrará palavras para escrever. Você pode ler a referência, fazer uma oração breve ou deixar o caderno fechado. A atividade é um convite de reflexão cristã; não mede fé, merecimento ou proximidade com Deus.

Ao encontrar uma passagem difícil, consulte o contexto do capítulo e uma tradução em que confia. Pergunte quem fala, para quem e em qual situação. Uma frase isolada pode ser compreendida de maneira diferente conforme a tradição. Procure conversar com alguém de sua comunidade que respeite suas perguntas e seus limites.

Se uma leitura despertar sofrimento, interrompa e procure companhia segura. Apoio espiritual pode caminhar com cuidado psicológico e médico. Este livro não orienta suspender tratamento, suportar violência ou retornar a uma relação insegura. A proteção de quem está em risco vem antes de cumprir o exercício do dia.

**Exemplo fictício:** depois de uma perda, Ester escolhe apenas escrever o nome de uma pessoa com quem pode conversar. Ela não precisa transformar a experiência em uma lição nem encontrar uma resposta pronta. Seu registro pode conter uma dúvida que continuará aberta.
''',['Pergunta que quero levar à leitura','Pessoa ou comunidade de apoio','Limite que preciso respeitar']),
ch('Um encontro de leitura em companhia', '''
Se desejar usar este caderno com outra pessoa, combinem antes o que será compartilhado. O registro pessoal pode continuar privado. Ninguém precisa mostrar uma oração, contar uma experiência íntima ou concordar com a interpretação de quem conduz.

Escolham uma referência do percurso e leiam na tradução que vocês usam. Cada participante pode mencionar uma palavra que chamou sua atenção, uma pergunta ou uma ação de cuidado que faça sentido no contexto. Evitem corrigir o relato pessoal do outro ou oferecer uma explicação rápida para seu sofrimento.

Ao final, decidam se haverá outro encontro. Uma conversa curta pode ser suficiente. Uma situação que envolva risco, abuso ou sofrimento intenso pede apoio adequado além do grupo de leitura; não deve virar assunto de exposição coletiva.

As reflexões deste livro são textos originais do BrandOS, de orientação cristã geral. As referências bíblicas indicam onde ler, sem reproduzir uma tradução licenciada. A edição ainda precisa de leitura teológica dentro da tradição escolhida e de teste com leitores. Você pode manter sua tradução habitual e registrar interpretações diferentes com respeito.
''',['Referência escolhida','O que desejo compartilhar','O que prefiro guardar'])],
'croche-do-zero':[
ch('Oficina de erros: o que observar primeiro', '''
Antes de desfazer uma peça inteira, encontre a última etapa em que você conhecia a contagem. Use um marcador no início da volta e compare com o registro. A verificação fica mais fácil quando você muda uma coisa por vez.

**A base está ondulando:** confira se fez aumentos extras ou confundiu a mesma entrada com dois pontos diferentes. A tensão do fio e a combinação fio/agulha também interferem no formato. A contagem correta, sozinha, não garante que o cesto terá o caimento desejado.

**A base está fechando antes da hora:** confira se pulou entradas, apertou demais ou deixou de fazer um aumento previsto. Releia a sequência da volta sem acrescentar aumentos aleatórios para corrigir a aparência.

**Não sei onde recomeça a volta:** pare, localize o marcador e conte a partir dele. Neste projeto as voltas são contínuas; não acrescente uma união ao final de cada volta. A finalização é feita somente quando indicada.

Fotografe sua própria peça para comparar etapas e pedir orientação. A ilustração de capa não substitui uma amostra executada. O molde precisa ser tecido e conferido por pessoa experiente antes de ser anunciado como projeto testado.
''',['Última volta com contagem conhecida','Erro que consegui localizar','Uma mudança para testar']),
ch('Como levar uma dúvida para uma crocheteira', '''
Uma dúvida fica mais fácil de responder quando mostra o material e o ponto em que surgiu. Separe fio, agulha, anotação da volta e sua amostra. Se enviar uma imagem, mostre a região do problema com boa luz, sem esticar a peça para esconder o formato.

Você pode perguntar: “Estou na volta cinco, deveria ter trinta pontos e contei vinte e nove. Marquei o início aqui. Você consegue me ajudar a localizar a entrada que perdi?” Isso dá mais informação do que apenas dizer que o cesto não ficou bom.

Confira também a terminologia. Este livro usa nomes em português e descreve o ponto baixo. Abreviações de fontes em inglês podem variar entre convenções dos Estados Unidos e do Reino Unido. O quadro do Craft Yarn Council nas referências usa a convenção dos Estados Unidos e serve como consulta, sem substituir a explicação em português.

Faça pausas e ajuste o apoio das mãos. Dor persistente pede interrupção e avaliação adequada; o aprendizado não exige suportá-la. Agulhas, tesouras, marcadores e pedaços de fio devem ficar fora do alcance de crianças pequenas e animais.
''',['Materiais utilizados','Minha pergunta com a contagem','Orientação recebida para conferir'])],
'receitas-faceis':[
ch('Uma bancada pronta antes do fogo', '''
Leia a receita inteira e separe os ingredientes medidos, os utensílios e o recipiente de destino. Confira se haverá tempo para preparar e guardar os alimentos com segurança. Se faltar um item essencial, escolha outra receita em vez de improvisar no meio do preparo.

Antes de cozinhar para outra pessoa, pergunte sobre alergias e restrições. Uma substituição pode alterar textura, tempo, segurança e presença de alérgenos. Este livro não garante preparos livres de alergênicos nem fornece dietas para condições clínicas. Utensílios e superfícies também podem transferir resíduos.

Se houver crianças por perto, um adulto mantém controle de fogo, facas, líquidos quentes e eletrodomésticos. Cabos e recipientes quentes ficam protegidos de puxões e esbarrões. As preparações desta edição são destinadas à cozinha doméstica geral, sem adaptação para bebês ou crianças com dificuldades alimentares.

Os vinte preparos são formulações originais a testar, com porções e tempos estimados. Nem a capa nem o texto documentam um teste em cozinha. Antes de vender como receita testada, registre ingredientes usados, equipamento, duração real, rendimento e ajustes. Mudar a quantidade pode exigir mudar o tamanho da panela e o tempo de cozimento.
''',['Ingredientes e equipamento conferidos','Alergias ou restrições a verificar','O que falta antes de começar']),
ch('Ficha de teste e aproveitamento seguro', '''
Teste uma receita por vez. Anote o tamanho da panela, a intensidade de fogo usada e os tempos observados. Descreva rendimento em uma medida que possa repetir, sem estimar calorias ou nutrientes pelo aspecto do prato. Se alguma etapa ficou ambígua, registre a dúvida antes de alterar a formulação.

Use termômetro culinário quando necessário. As referências FoodSafety.gov indicam 74 °C para aves e reaquecimento de sobras, 71 °C para pratos com ovos e 63 °C para peixe. Esses parâmetros tratam de segurança e não substituem orientações específicas para situações de saúde ou produtos particulares.

Guarde perecíveis em até duas horas; em calor acima de 32 °C, o limite é uma hora. Divida grandes volumes em recipientes menores e rasos e mantenha a geladeira a 4 °C ou menos. Consulte a tabela oficial para o tempo de conservação de cada alimento. Cheiro e aparência agradáveis não comprovam segurança.

No cardápio digital, selecionar a mesma receita duas vezes significa dois preparos e soma os ingredientes. Se pretende aproveitar uma sobra, deixe o segundo campo sem preparo e escreva sua intenção nas observações, considerando armazenamento e reaquecimento seguros. A lista não conhece seu estoque nem suas condições de refrigeração.
''',['Receita e data do teste','Tempo e rendimento observados','Ajuste necessário e destino das sobras'])]
}

OLD_SOURCES={
'rainha-da-casa':[('CDC — limpeza e desinfecção doméstica','https://www.cdc.gov/hygiene/about/when-and-how-to-clean-and-disinfect-your-home.html')],
'croche-do-zero':[('Craft Yarn Council — abreviações de crochê, convenção dos EUA','https://www.craftyarncouncil.com/standards/crochet-abbreviations')],
'receitas-faceis':[('FoodSafety.gov — temperaturas mínimas','https://www.foodsafety.gov/food-safety-charts/safe-minimum-internal-temperatures'),('FoodSafety.gov — conservação refrigerada','https://www.foodsafety.gov/food-safety-charts/cold-food-storage-charts'),('FoodSafety.gov — quatro passos de segurança alimentar','https://www.foodsafety.gov/keep-food-safe/4-steps-to-food-safety')]
}

def upgrade_existing():
    for slug,extra in ADDITIONS.items():
        book=json.loads((ROOT/'products'/slug/'book.json').read_text())
        book['chapters']+=extra
        if slug in OLD_SOURCES:
            links='\n\n'.join('- ['+label+']('+url+')' for label,url in OLD_SOURCES[slug])
            book['chapters'].append(ch('Referências e revisão desta edição',f'''Estas referências foram consultadas na preparação editorial da coleção. Elas sustentam orientações gerais e a terminologia indicada, sem validar automaticamente cada atividade, receita ou molde. As páginas podem ser atualizadas; confira a fonte quando precisar de um detalhe específico.\n\n{links}\n\nA edição 2.0 acrescenta exemplos de dificuldades, roteiros de uso e campos de registro. O texto foi conferido editorialmente, mas a execução prática e o teste com leitores continuam pendentes. Não foram realizados estudos de eficácia ou vendas nesta produção. Fontes estrangeiras foram resumidas em português, sem copiar seu conteúdo integral.'''))
        save(book)

NEWBORN_SOURCES=[
('NICHD — ambiente de sono seguro','https://safetosleep.nichd.nih.gov/reduce-risk/safe-sleep-environment'),
('NHS — sinais de doença grave em bebês','https://www.nhs.uk/conditions/baby/health/is-your-baby-or-toddler-seriously-ill/'),
('NHS — febre em crianças','https://www.nhs.uk/conditions/fever-in-children/'),
('NHS — amamentação nos primeiros dias','https://www.nhs.uk/baby/breastfeeding-and-bottle-feeding/breastfeeding/the-first-few-days/'),
('NHS — banho e higiene do bebê','https://www.nhs.uk/conditions/baby/caring-for-a-newborn/washing-and-bathing-your-baby/'),
('Ministério da Saúde — Caderneta da Criança','https://www.gov.br/saude/pt-br/assuntos/saude-de-a-a-z/s/saude-da-crianca/caderneta'),
('NICHD — recomendações para reduzir riscos no sono','https://safetosleep.nichd.nih.gov/reduce-risk/reduce'),
('OMS — alimentação de lactentes e crianças pequenas','https://www.who.int/news-room/fact-sheets/detail/infant-and-young-child-feeding'),
('NHS — acolher o choro e nunca sacudir','https://www.nhs.uk/baby/caring-for-a-newborn/soothing-a-crying-baby/'),
('Ministério da Saúde — SAMU 192','https://www.gov.br/saude/pt-br/composicao/saes/samu-192')]

def newborn():
    book=dict(slug='primeiros-dias',title='Primeiros Dias',subtitle='Cuidados com o recém-nascido: um guia para famílias',kind='care',theme=dict(ink='#214E58',paper='#FAF5ED',accent='#A4543D',heading_font='DejaVu Serif'),validation='Material educativo para famílias de recém-nascidos, do nascimento aos 28 dias. Não substitui consulta, alta ou plano individual. Conferência editorial de fontes realizada; revisão por pediatra e teste com famílias ainda pendentes. Prematuros e bebês com condições de saúde exigem orientações próprias.',planner_fields=['Perguntas para a próxima consulta, sem dados de identificação','Orientações da equipe que preciso confirmar','Apoio prático combinado com outro adulto','Ajuste para tornar o ambiente mais seguro'],chapters=[])
    book['chapters']=[
ch('Antes de usar este guia', '''
Este livro acompanha adultos que cuidam de um bebê nos primeiros 28 dias de vida, período chamado neonatal. O bebê pode precisar de uma conduta diferente conforme idade gestacional, peso, alimentação e condições de saúde. Em caso de dúvida, siga a equipe que acompanha sua família e peça esclarecimento. Não adapte o plano de alta por conta própria.

Comece pelos sinais de alerta e pelo ambiente de sono. Depois, consulte o capítulo que responde à necessidade do momento. Você pode ler aos poucos e levar perguntas à consulta. As atividades servem para organizar apoio e lembrar dúvidas; não avaliam o desenvolvimento nem calculam se o bebê está saudável.

As fontes institucionais estão no final e aparecem com códigos de consulta ao longo do texto. Este é um material editorial original, ainda sem revisão por pediatra. Não há doses, técnicas de reanimação ou diagnóstico. O guia sobre TDAH e autismo pertence a outro público e não deve ser usado para interpretar o comportamento de um recém-nascido.
''',['Dúvida para levar à equipe','Orientação da alta a confirmar']),
ch('Sinais de alerta: procure atendimento', '''
**Procure atendimento de urgência imediatamente** se o bebê tiver dificuldade importante para respirar, pausas respiratórias com alteração de cor, lábios ou língua azulados, ficar muito flácido, não responder como de costume ou apresentar convulsão. Em emergência no Brasil, ligue **SAMU 192** e siga as instruções. Não espere terminar uma anotação ou testar uma rotina do livro. [B2]

**Bebê com menos de três meses e temperatura de 38 °C ou mais precisa de avaliação médica urgente.** O recém-nascido está nessa faixa. Se você suspeita de febre, está inseguro sobre a medição ou percebe que ele está diferente, procure orientação sem atrasar o atendimento. Este guia não ensina a corrigir a temperatura com medicamentos. [B3]

Também procure avaliação rápida se houver dificuldade nova para acordar ou mamar, recusa persistente de alimentação, fraldas muito menos molhadas do que o habitual, vômito verde, aparência muito pálida ou pele amarelada que preocupa. Temperatura muito baixa ou bebê frio e abatido também exigem atenção. Esses sinais não formam uma lista completa. Um bebê pequeno pode adoecer sem febre. Se a sua preocupação persiste, busque atendimento mesmo sem um item desta página. [B2]
''',['Serviço de referência e forma de chegar, sem nome do bebê']),
ch('Voltando para casa', '''
Antes da alta, confirme com a equipe como será a alimentação, quando ocorrerá o retorno e quem procurar se surgir uma dúvida. Guarde os documentos de saúde em um local protegido e leve a Caderneta da Criança aos atendimentos. Verifique quais exames, vacinas ou avaliações foram realizados e o que ainda precisa ser agendado. A equipe local deve conferir o calendário vigente; uma lista impressa pode ficar desatualizada. [B6]

Em casa, prepare uma superfície própria e segura para o sono e um local de troca com os materiais ao alcance de um adulto. Você pode dispensar acessórios que só aumentam o trabalho de limpar ou ocupam espaço. Itens necessários dependem da casa e das orientações de alta.

Combine quem ajuda com alimentação dos adultos, louça, compras e deslocamentos. A pessoa que cuida do bebê também precisa comer, tomar água e descansar. Se o retorno para casa envolver insegurança alimentar, falta de moradia adequada ou dificuldade de transporte, conte à equipe da UBS ou maternidade para buscar os recursos disponíveis. Um checklist não resolve sozinho essas necessidades.
''',['Retorno e serviço a confirmar','Ajuda necessária nesta semana']),
ch('Sono seguro em toda soneca', '''
Coloque o bebê **de barriga para cima em todo sono**, de dia e de noite, sobre superfície firme, plana e não inclinada, própria para o sono infantil e usada conforme o fabricante. Use lençol bem ajustado. Mantenha o espaço vazio: sem travesseiros, protetores acolchoados, ninhos, bichos, mantas soltas ou posicionadores. Produtos pesados, como cobertores com peso, não são recomendados para o sono do bebê. [B1, B7]

O bebê deve ter sua própria superfície de sono no quarto dos responsáveis. Compartilhar cama aumenta riscos; sofá e poltrona são especialmente perigosos para adormecer com um bebê. Se perceber sono durante uma mamada ou no colo, procure colocar o bebê em seu espaço seguro e peça apoio. Bebê-conforto e cadeirinhas não substituem um local de sono habitual; ao terminar o transporte, transfira para uma superfície adequada quando possível. [B1]

Evite superaquecimento, fumaça e exposição à nicotina. Observe a recomendação de roupas para o ambiente sem acrescentar objetos soltos. Não use monitores comerciais como garantia contra morte relacionada ao sono. Bebês com refluxo também costumam precisar dormir de barriga para cima; mudanças individuais de posição só com orientação médica específica. [B1]
''',['Um risco no espaço que posso retirar','Adulto que pode ajudar se eu adormecer']),
ch('Alimentação: observe e peça ajuda cedo', '''
Os primeiros dias são de aprendizagem para bebê e adultos. Sinais como procurar o peito, levar as mãos à boca e movimentar a boca podem indicar interesse em mamar; chorar pode ser um sinal mais tardio. Procure apoio para posicionamento e pega se houver dor, lesão, dificuldade persistente ou dúvida sobre a transferência de leite. Não é preciso suportar dor para provar que está se esforçando. [B4]

O acompanhamento avalia alimentação, peso, hidratação e condições do bebê em conjunto. Uma anotação de mamadas não substitui essa avaliação. Se ele estiver difícil de despertar, mamando muito menos ou molhando muito menos fraldas do que o habitual, procure assistência. Siga o plano individual quando a equipe orientar acordar para mamar ou acompanhar mais de perto. [B2, B4]

O aleitamento materno exclusivo até seis meses é a recomendação geral da OMS, com exceções que dependem de avaliação e das diretrizes brasileiras, incluindo condições maternas que contraindicam amamentar. Quando houver uso de fórmula, receba orientação da equipe e siga rigorosamente o rótulo sobre produto, medidas, higiene e preparo. Não dilua além do indicado, não concentre, não faça fórmulas caseiras e não acrescente cereal. Recém-nascidos não precisam de água ou chás por iniciativa da família. Dificuldade de acesso à alimentação adequada exige ajuda do serviço de saúde, sem culpa ou julgamento dos responsáveis. [B8]
''',['Pergunta sobre alimentação','Onde buscar apoio presencial']),
ch('Fraldas e observações sem virar uma planilha de diagnóstico', '''
Use a troca para observar o bebê e cuidar da pele. Prepare antes fralda limpa e itens de higiene. Mantenha uma mão protetora e atenção contínua; uma superfície alta pode oferecer risco de queda mesmo quando o bebê ainda parece imóvel. Se precisar buscar algo, leve o bebê a um local seguro em vez de se afastar.

Higienize com cuidado e seque suavemente, respeitando orientação profissional para produtos e irritações. Lave as mãos antes e depois. Sangue, piora importante da pele, sinais de dor ou mudança que preocupa merecem orientação. Não use medicamentos ou substâncias caseiras na pele por sugestão de redes sociais. [B5]

O padrão de urina e fezes muda nos primeiros dias e depende da alimentação. Em vez de usar uma regra isolada da internet para concluir que tudo está bem, pergunte à equipe o que observar para a idade do seu bebê. Uma redução marcante de fraldas molhadas, associada ou não a pouca disposição para mamar, precisa de avaliação. Anote uma dúvida curta se isso ajudar, mas não adie atendimento para completar números. [B2, B4]
''',['Mudança que quero relatar, sem imagens íntimas','Pergunta sobre o padrão esperado']),
ch('Banho e cuidado com o umbigo', '''
Separe tudo antes e escolha um ambiente confortável. A pessoa que dá o banho precisa conseguir manter o bebê apoiado e supervisionado o tempo todo. Confira a temperatura da água com cuidado e evite jatos ou fontes quentes ao alcance. Nunca deixe o bebê sozinho na água, nem por poucos segundos, e não confie em assentos como substitutos de supervisão. [B5]

O banho não precisa virar uma tarefa longa ou uma rotina rígida. A limpeza delicada de áreas que sujam pode ser suficiente em alguns momentos. Siga a orientação recebida para a pele e o coto umbilical. Mantenha o coto limpo e seco conforme o plano da equipe; protocolos de cuidado podem variar. Não puxe, não cubra com faixas e não aplique pó, moedas, ervas ou outras receitas caseiras.

Se aparecer vermelhidão que se espalha ao redor do umbigo, secreção com odor desagradável, sangramento que preocupa ou alteração do estado do bebê, procure o serviço de saúde. Evite interpretar uma fotografia como diagnóstico. A consulta permite avaliar também temperatura, alimentação e outros sinais que uma imagem não mostra.
''',['Orientação recebida para umbigo e pele','Material que preciso deixar ao alcance']),
ch('Choro: acolher e proteger', '''
O choro é uma forma de comunicação e pode ter várias causas. Confira alimentação, fralda, temperatura do ambiente e necessidade de colo. Reduza estímulos se o ambiente estiver barulhento. Observe se o choro é diferente do habitual ou vem com dificuldade para respirar, alimentação ruim, febre ou pouca resposta; nesses casos, busque avaliação. [B2]

Se você estiver no limite, coloque o bebê de barriga para cima em seu espaço de sono seguro e peça a outro adulto confiável para assumir. Afaste-se por um breve momento para recuperar o controle, mantendo o bebê em segurança. **Nunca sacuda o bebê.** Irritação e cansaço merecem apoio; não devem se transformar em risco. [B9]

**Exemplo fictício:** André percebe que está ficando muito tenso durante um período de choro. Ele coloca o bebê no berço vazio, chama uma pessoa de apoio e explica que precisa de alguns minutos. Se o choro continuar preocupante, a família procura orientação, sem testar medicamentos, chás ou técnicas dolorosas.

Um recém-nascido não precisa aprender a ficar sem acolhimento para ser “independente”. A família pode dividir os cuidados e preservar limites seguros, inclusive pedindo ajuda profissional quando o cansaço se torna difícil de manejar.
''',['Pessoa para chamar antes de eu chegar ao limite','Como deixar o bebê seguro enquanto peço ajuda']),
ch('Colo, vínculo e pequenas interações', '''
Segure o bebê com apoio da cabeça e do pescoço. Fale em tom tranquilo e observe seus sinais de conforto, cansaço ou necessidade de pausa. Você pode descrever o que está fazendo durante a troca e a alimentação. Não há necessidade de comprar materiais educativos, usar telas ou realizar uma sequência de estímulos para acelerar o desenvolvimento.

O vínculo pode se construir aos poucos, especialmente depois de parto difícil, internação ou privação de sono. A ausência de uma sensação imediata de encantamento não autoriza julgar um responsável. Se houver tristeza intensa, ansiedade persistente, medo incapacitante ou dificuldade importante para cuidar de si ou do bebê, procure a equipe de saúde. Risco de ferir a si ou outra pessoa exige ajuda urgente.

O tempo de barriga para baixo é uma atividade acordada e supervisionada, diferente da posição de dormir. Peça demonstração da equipe sobre como começar de forma adequada ao bebê; prematuros e crianças com condições específicas podem precisar de adaptações. Para dormir, mantenha a recomendação de barriga para cima. [B1]

Seu registro pode ser uma frase: “Hoje ele ficou confortável com uma voz baixa e fizemos uma pausa quando se irritou”. A observação não precisa virar comparação com outros bebês.
''',['Interação tranquila que percebi','Dúvida sobre como apoiar o bebê']),
ch('Visitas, mãos limpas e ambiente', '''
Combine visitas de acordo com a disposição da família e as orientações recebidas. Pessoas com sintomas de infecção devem adiar o contato e procurar orientação quando necessário. Peça higiene das mãos antes de tocar no bebê. Quem deseja ajudar pode levar uma refeição, resolver uma compra ou cuidar da casa sem exigir que a família receba visitas longas.

Mantenha o ambiente livre de fumaça e nicotina. Não permita que o bebê fique perto de fontes de calor, cordões, sacolas ou objetos pequenos. Produtos de limpeza e medicamentos precisam ficar protegidos e em embalagem original. Não deixe animais sozinhos com o bebê, mesmo que sejam dóceis.

**Uma frase possível:** “Estamos ajustando a rotina. Hoje precisamos de uma visita curta e de ajuda com o almoço. Se você estiver resfriado, vamos combinar para depois.” Os responsáveis podem recusar colo ou fotografias. Não publique imagens íntimas e considere a privacidade futura da criança ao compartilhar sua história.

Imunizações e orientações de proteção devem ser revistas com a UBS e a Caderneta da Criança, usando as recomendações brasileiras vigentes. O livro não substitui o calendário individual nem recomenda adiar vacina por conta própria. [B6]
''',['Acordo de visitas que ajuda','Risco doméstico a retirar']),
ch('Consultas, exames e perguntas úteis', '''
Leve a Caderneta da Criança e os documentos solicitados pela equipe. Antes do encontro, escolha as dúvidas mais importantes. Se estiver muito cansado, outra pessoa de confiança pode ajudar a lembrar as respostas, com seu consentimento. [B6]

Você pode perguntar: “Como vamos acompanhar o peso e a alimentação?”, “Quais sinais exigem procurar atendimento antes do retorno?”, “O que falta dos exames e vacinas?”, “Se surgir uma dúvida à noite, onde devo ir?” Peça que expliquem uma orientação com palavras simples e repita o que entendeu para confirmar.

Não use o mini-site como prontuário. Ele não monitora sinais vitais nem avisa se algo está errado. As anotações servem como lembrete para uma conversa. Guarde documentos clínicos nos meios apropriados e evite inserir nome completo, CPF, laudo ou fotografia íntima da criança.

Se uma orientação do livro parecer diferente da que você recebeu, leve a dúvida à equipe. Bebês prematuros, com baixo peso, internação ou condições de saúde podem precisar de outro acompanhamento. A conduta individual não deve ser alterada porque um exemplo do guia parece mais simples ou mais conveniente.
''',['Três perguntas para a consulta','O que entendi e preciso confirmar']),
ch('Uma rede de cuidado que consegue descansar', '''
Liste quem pode ajudar com tarefas concretas, sem pressupor que todos têm disponibilidade ou que a família tem dois responsáveis em casa. Apoio pode vir de parentes, amigos, vizinhança e serviços públicos. Prefira um pedido com começo e fim: preparar uma refeição, acompanhar uma consulta ou assumir a casa enquanto você descansa.

Quem segura ou alimenta o bebê também precisa conhecer os cuidados de sono e o plano de alimentação. Um turno de ajuda não pode depender de alguém sob efeito de álcool, substâncias ou tão sonolento que não consiga cuidar com segurança. Quando houver exaustão, coloque o bebê em seu espaço seguro e procure apoio.

**Exemplo fictício:** a tia combina de lavar a louça e deixar o jantar pronto, enquanto a pessoa responsável se deita por um período possível. A ajuda não exige separar o bebê de quem o alimenta nem trocar o plano de cuidados sem acordo.

Se não existe uma rede disponível, informe à UBS que você precisa de suporte. O cuidado pós-parto inclui a saúde de quem pariu e de quem cuida. Não transforme o caderno em mais uma cobrança: uma anotação curta pode bastar.
''',['Um pedido específico de ajuda','Com quem posso confirmar esse apoio']),
ch('Cartão para deixar à vista', '''
Copie apenas os contatos e os acordos necessários em um local privado e acessível aos adultos que cuidam do bebê. Confira os números e o caminho até o serviço antes de precisar deles.

- **Emergência no Brasil:** SAMU 192. Dificuldade importante para respirar, coloração azulada, falta de resposta ou convulsão pedem ajuda imediata.
- **Febre:** menos de três meses e temperatura de 38 °C ou mais exigem avaliação médica urgente. Não espere a próxima consulta. [B2, B3]
- **Sono:** barriga para cima, superfície própria, firme, plana e vazia, no quarto dos responsáveis. [B1]
- **Alimentação:** seguir o plano da equipe e buscar ajuda diante de dificuldade para mamar ou mudança preocupante. [B2, B4]
- **Adulto no limite:** bebê em lugar seguro; chamar apoio. Nunca sacudir.

Preencha em papel o serviço de referência, a alternativa fora do horário e quem pode ajudar com transporte. O cartão não reúne todos os sinais de doença nem substitui a avaliação. Se algo estiver diferente e você continuar preocupado, procure orientação. Não publique os contatos particulares ou dados da criança em uma página aberta.
''',['Serviço de referência','Alternativa fora de horário','Apoio para deslocamento']),
ch('Fontes e limites de uso', '''
As orientações foram resumidas a partir das fontes abaixo, consultadas na revisão editorial desta edição em outubro de 2026. Os códigos permitem localizar a origem das recomendações de sono, alimentação e busca de atendimento. As fontes estrangeiras não substituem a equipe brasileira nem o calendário de vacinas vigente.

'''+ '\n\n'.join(f'- **B{i+1}** — [{label}]({url})' for i,(label,url) in enumerate(NEWBORN_SOURCES))+'''

O texto original do BrandOS foi preparado como material educativo e não passou por revisão pediátrica independente. Antes de publicação comercial, é necessário revisar segurança, adequação ao contexto brasileiro e exemplos com profissional habilitado, além de testar a leitura com famílias. Não houve atendimento de pacientes, validação clínica ou teste de resultados nesta produção. A capa é ilustração editorial.
''')]
    save(book)

LEARNING_SOURCES=[
('CDC — tratamento do TDAH','https://www.cdc.gov/adhd/treatment/index.html'),
('CDC — TDAH na sala de aula','https://www.cdc.gov/adhd/treatment/classroom.html'),
('NICE CG170 — apoio a crianças e jovens autistas','https://www.nice.org.uk/guidance/cg170/chapter/recommendations'),
('NICE NG87 — reconhecimento e manejo do TDAH','https://www.nice.org.uk/guidance/ng87/chapter/recommendations'),
('CDC — apoios e tratamentos no autismo','https://www.cdc.gov/autism/treatment/index.html'),
('Brasil — Lei 14.254/2021, acompanhamento de educandos com TDAH e transtornos de aprendizagem','https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2021/lei/l14254.htm')]

def inclusive():
    book=dict(slug='cada-crianca',title='Cada Criança, Um Caminho',subtitle='Apoio cotidiano para crianças com TDAH ou autismo: família e escola',kind='education',theme=dict(ink='#49384F',paper='#FAF4E9',accent='#276765',heading_font='DejaVu Serif'),validation='Guia educativo para adultos que acompanham crianças aproximadamente entre 3 e 12 anos. TDAH e autismo são condições distintas e podem coexistir. O material não faz rastreio, diagnóstico ou prescrição. Revisão especializada e teste com famílias, crianças e educadores ainda pendentes.',planner_fields=['Interesses e forma de comunicação preferida, sem identificação','Situação concreta em que precisamos de apoio','Uma adaptação escolhida com a criança','Combinado entre família e escola e momento de revisar'],chapters=[])
    book['chapters']=[
ch('A criança vem antes do rótulo', '''
Este guia se destina a adultos que acompanham crianças da pré-escola e dos primeiros anos escolares, aproximadamente entre 3 e 12 anos. As propostas precisam acompanhar a comunicação, o desenvolvimento e a realidade de cada criança. A idade indicada não serve para estabelecer um diagnóstico. O guia do recém-nascido é um material separado, com outros cuidados.

TDAH é a sigla de transtorno do déficit de atenção com hiperatividade. Autismo também é chamado de transtorno do espectro autista, ou TEA. São condições distintas, que podem coexistir. Uma dificuldade de atenção não basta para concluir TDAH; um interesse intenso ou uma preferência por brincar sozinho não confirma autismo. A avaliação reúne informações do desenvolvimento, do cotidiano e de diferentes contextos, por profissionais habilitados. [E1, E3, E4]

Vamos falar de necessidades de apoio, barreiras e participação. Algumas pessoas preferem “criança autista”; outras, “criança com autismo”. Respeite a preferência da pessoa e da família, preservando a voz da criança conforme ela puder se expressar. O objetivo das atividades é facilitar comunicação, segurança e aprendizagem, sem prometer que todas as crianças passarão a agir da mesma maneira.
''',['Uma força ou interesse que reconheço','Uma situação em que a criança precisa de apoio']),
ch('TDAH: apoios para atenção e organização', '''
No TDAH, dificuldades persistentes de atenção, impulsividade e/ou atividade podem interferir na vida diária. A forma de apresentação varia. Uma criança pode parecer muito inquieta; outra pode perder etapas de uma instrução e passar despercebida. Cansaço, ansiedade, dificuldades de aprendizagem e outras condições também precisam ser considerados na avaliação. [E1, E4]

Em casa ou na escola, experimente uma instrução curta, material já separado e uma referência visível de onde começar. Pergunte o que ajuda e observe uma mudança por vez. Permitir movimento, reduzir distrações e dividir tarefas são possibilidades, com utilidade variável conforme a criança. Acomodação não é garantia universal. [E2]

**Exemplo fictício, anos iniciais:** em vez de “arrume tudo para estudar”, o adulto combina “coloque o caderno na mesa”. Depois confere se a criança sabe qual página abrir. Na pré-escola, a mesma ideia pode ser oferecer um objeto por vez na brincadeira, com apoio próximo e pausas.

TDAH não se resolve com bronca ou força de vontade. Programas de orientação e treinamento de responsáveis, apoio escolar e tratamentos clínicos têm papéis que dependem da idade e da avaliação. Este livro oferece organização cotidiana, sem substituir esses cuidados. [E1]
''',['Etapa que costuma se perder','Primeira instrução que vamos simplificar']),
ch('Autismo: compreender comunicação e ambiente', '''
Crianças autistas podem apresentar diferenças na comunicação, interação, interesses e processamento sensorial, com necessidades de apoio muito diversas. Algumas falam bastante; outras usam gestos, imagens, escrita ou comunicação aumentativa e alternativa. Falar não informa sozinho quanto a pessoa compreende ou qual apoio precisa. [E3, E5]

Procure saber como a criança expressa escolha, desconforto, recusa e pedido de ajuda. Observe se o ruído, a luz, o tempo de espera ou uma mudança inesperada dificulta sua participação. Recursos visuais e ajustes do espaço podem ajudar quando fazem sentido para ela. [E3, seção 1.1.9]

**Exemplo fictício:** uma criança cobre os ouvidos ao entrar no refeitório. O adulto verifica o barulho e combina um lugar menos movimentado, em vez de interpretar o gesto como provocação. A criança pode aceitar ou indicar outra preferência. O ajuste precisa ser revisto se aumentar desconforto ou isolamento.

Não exija contato visual como prova de atenção e não retire movimentos repetitivos inofensivos apenas para tornar a aparência mais típica. Apoios devem favorecer bem-estar, autonomia e acesso ao convívio. Dor, dificuldade de sono ou mudança de comportamento também merecem avaliação; não atribua tudo ao autismo. [E3]
''',['Como a criança mostra desconforto','Uma barreira do ambiente a investigar']),
ch('Observar sem fazer diagnóstico', '''
Escolha uma situação específica e descreva o que alguém poderia ver ou ouvir. “Na hora de copiar três linhas, levantou duas vezes e disse que a mão doía” é mais útil que “não quer nada”. A descrição abre espaço para verificar dor, exigência motora, compreensão da tarefa e ambiente.

Registre o que aconteceu antes, como a criança se comunicou e o que mudou depois de um apoio. Não é preciso vigiar todos os comportamentos nem contar cada movimento. Um registro breve ajuda a levar uma pergunta concreta a professores e profissionais. [E2, E3]

Inclua o que a própria criança relata. Pergunte de modo acessível: “O que ficou difícil?”, “Quer mostrar?”, “Qual destas opções ajuda?” Se ela usa outro sistema de comunicação, mantenha-o disponível. Silêncio ou ausência de fala não equivalem a concordância.

Perda de habilidades que já existiam, mudança importante e persistente, dor, dificuldades de alimentação ou sono e prejuízo que preocupa justificam avaliação. Diante de perigo imediato, lesão grave, dificuldade para respirar ou risco de autoagressão, procure urgência; no Brasil, SAMU 192 em emergência. Nenhuma ficha deste livro interpreta sinais como diagnóstico nem substitui atendimento.
''',['Situação observável, sem nome completo','O que a criança comunicou','Pergunta para a equipe']),
ch('Conhecer interesses e possibilidades de escolha', '''
Comece pelo que a criança gosta e consegue fazer com conforto. Ela pode gostar de trens e preferir desenhar a brincar com miniaturas; pode gostar de histórias e precisar de uma forma diferente de acompanhar a leitura. Um interesse não precisa virar prêmio condicionado a obedecer.

Ofereça escolhas verdadeiras e manejáveis. “Quer começar desenhando ou escolhendo as figuras?” dá duas possibilidades que o adulto pode cumprir. Evite perguntar se quer fazer algo quando a única resposta aceita é sim. Em tarefas necessárias, explique o motivo e ofereça escolha sobre como participar, sem ameaças.

**Pré-escola:** separar dois materiais seguros e deixar a criança indicar qual usar, pelo gesto, olhar espontâneo, fala ou seu recurso habitual. **Anos escolares:** combinar se prefere responder por escrito, oralmente ou com apoio visual, quando a tarefa e os acordos pedagógicos permitirem.

Registre também o que ela prefere não fazer e por quê, quando for possível compreender. Interesses e limites mudam. A participação na decisão deve continuar ao longo do tempo, conforme recomenda o NICE para o cuidado de crianças autistas. Não presuma que uma escolha feita uma vez vale para todas as situações. [E3, seção 1.1.13]
''',['Interesse atual','Duas opções reais para oferecer','Como a criança poderá escolher']),
ch('Comunicar uma instrução de cada vez', '''
Aproxime-se de forma respeitosa e verifique se é um momento possível. Diga a ação com palavras concretas: “guarde o lápis nesta caixa”. Evite várias ordens na mesma frase, perguntas vagas ou ironia. Dê tempo para processar e responder, sem repetir mais alto a cada segundo. [E2, E3]

Se a criança não começar, confira se entendeu a palavra, localizou o material e consegue executar o movimento. Mostre a primeira etapa ou use um apoio visual significativo. Pergunte se quer ajuda; sempre que possível, prefira demonstrar a conduzir fisicamente o corpo dela.

Comunicação aumentativa e alternativa, também chamada CAA, inclui recursos que complementam ou substituem a fala conforme a necessidade. O sistema individual deve ser planejado com profissionais e pessoas que conhecem a criança. Não retire pranchas ou dispositivos de comunicação como castigo. [E5]

**Exemplo fictício:** a professora diz “vamos começar”, mas a criança não sabe qual material usar. Ela troca por “pegue a folha com seu desenho” e aponta o local. Se ainda houver dificuldade, verifica a compreensão e a proposta, sem concluir que a criança está desafiando. Entender uma instrução não exige olhar nos olhos.
''',['Instrução longa que vou simplificar','Palavra ou imagem que faz sentido para a criança']),
ch('Rotina visual com espaço para mudar', '''
Uma rotina visual pode usar objetos, desenhos, fotografias ou palavras, conforme o que a criança compreende. Ela serve para antecipar o que vem a seguir e permitir consulta, sem exigir uma agenda cheia. Um painel com informação demais pode criar outra barreira. [E2, E3]

Para começar, escolha dois ou três momentos conhecidos. Por exemplo: “chegar, guardar a mochila, escolher uma atividade”. Mostre a sequência e confira se os símbolos são reconhecidos. A criança pode apontar, mover um cartão ou apenas consultar. Não é obrigatório completar todas as etapas da mesma forma todos os dias.

Inclua uma maneira de representar mudança ou pausa. Se o passeio for cancelado, explique com antecedência quando possível e mostre a alternativa. Reconheça a frustração; anunciar uma mudança não garante que ela será fácil.

**Exemplo fictício:** na pré-escola, uma foto do parque é substituída por desenho de brincadeira interna porque está chovendo. O adulto avisa, oferece duas atividades possíveis e acompanha a transição. Nos anos escolares, uma lista curta na agenda pode cumprir a mesma função. Evite usar relógios ou contagens regressivas se eles aumentarem ansiedade; escolha o recurso com a criança.
''',['Sequência curta que vamos mostrar','Como representar uma mudança','Sinal acessível de pausa']),
ch('Transições: encerrar e começar com apoio', '''
Sair de uma atividade interessante para outra pode exigir ajuda, especialmente quando a próxima etapa está pouco clara. Antecipe a mudança com uma referência que faça sentido: “vamos guardar depois desta parte” ou um aviso visual combinado. Nem toda criança compreende minutos da mesma maneira. [E2, E3]

Ajude a preservar o ponto de retorno. Uma foto de uma construção, uma marca no desenho ou uma nota sobre onde parou pode ser útil, com consentimento. Explique o destino do material para evitar que guardar pareça perder o que estava fazendo.

Se a transição travar, verifique cansaço, fome, ruído, dificuldade da próxima tarefa e compreensão do aviso. Em vez de acumular ordens, reduza a fala e ofereça um primeiro passo viável. A criança pode precisar de mais tempo ou de uma adaptação diferente.

**Exemplo fictício:** ao sair da biblioteca, uma criança quer terminar o livro. A professora marca a página, combina onde ele ficará e oferece levar a ficha até a porta. O apoio não depende de ameaçar retirar a biblioteca no dia seguinte. Depois, a equipe revê se o tempo de leitura e o aviso foram adequados. Uma transição difícil informa algo sobre a situação; não define o caráter da criança.
''',['Transição que costuma ser difícil','Aviso que a criança compreende','Como preservar o ponto de retorno']),
ch('Aprender em etapas e poder se mover', '''
Divida uma tarefa longa em partes com começo e fim reconhecíveis. Mostre apenas a etapa necessária naquele momento quando isso reduzir a confusão. Confira se a divisão mantém o objetivo pedagógico e se a criança consegue demonstrar o que sabe por um meio acessível. [E2]

**Pré-escola:** numa atividade de colagem, o adulto pode separar poucos materiais e demonstrar uma ação, permitindo exploração e pausa. **Anos escolares:** em uma folha com muitas questões, a professora pode apresentar um grupo menor por vez e combinar como pedir esclarecimento. Não existe um número universal de minutos de atenção válido para todas as crianças.

Pausas e oportunidades de movimento podem fazer parte do planejamento. Elas não devem ser retiradas como punição. Algumas crianças aprendem melhor mudando de posição ou manipulando um objeto seguro; para outras isso distrai. Observe junto com elas, sem impor um acessório por causa do diagnóstico. [E2]

Dê retorno concreto: “você encontrou os dois materiais que faltavam” informa mais que elogios genéricos. A aprendizagem precisa ser revisada por educadores, sobretudo quando há dificuldade persistente de leitura, escrita ou matemática. Reduzir uma folha não substitui ensino adequado nem avaliação das barreiras.
''',['Objetivo de aprendizagem','Primeira etapa acessível','Pausa ou movimento que vamos combinar']),
ch('Ajustes sensoriais sem uma receita única', '''
Barulho, claridade, cheiros, tecidos e proximidade física podem ser vividos de maneiras diferentes. Observe o que a criança relata e em quais situações aparece desconforto. Um recurso útil para uma pessoa pode ser desagradável para outra. Ajustes do ambiente devem respeitar essas diferenças. [E3, seção 1.1.9]

Você pode testar um lugar menos barulhento, retirar uma luz direta ou oferecer distância durante uma conversa. Mude uma condição possível e veja se a participação fica mais confortável. Registre também quando a tentativa não ajuda. Não provoque desconforto intencional para “acostumar” a criança sem avaliação e acompanhamento adequados.

Protetores de ouvido, objetos de manipulação e outros recursos precisam ser escolhidos com atenção à segurança, à idade e à capacidade de ouvir avisos importantes. Cobertores com peso e equipamentos não são soluções universais nem precisam fazer parte deste guia. Dor, problemas auditivos ou visuais e mudanças novas exigem avaliação, sem atribuição automática à sensibilidade sensorial.

**Exemplo fictício:** uma criança aceita ficar na sala quando pode sentar longe de uma caixa de som. A equipe mantém o acesso à atividade e combina como ela sinaliza se quiser sair por um momento, com supervisão adequada. O objetivo é participação com conforto, sem isolamento obrigatório.
''',['Estímulo ou situação a observar','Ajuste possível e seguro','Como saberemos se foi confortável']),
ch('Sobrecarga: reduzir exigências e proteger', '''
Em uma situação de sobrecarga, a criança pode chorar, gritar, se afastar, ficar imóvel ou perder temporariamente a capacidade de responder como costuma. Evite exigir explicações imediatas. Dor, doença, medo e outras causas também precisam ser consideradas. Não use o rótulo de crise para deixar de avaliar uma alteração importante. [E3, seção 1.4]

Reduza ruído, público e fala. Ofereça uma saída para um lugar mais tranquilo quando isso for seguro e aceito, com acompanhamento adequado. Preserve acesso à comunicação e observe distância e toque: algumas crianças querem companhia próxima; outras precisam de espaço. Retire riscos do entorno sem encurralar, trancar ou humilhar.

Este guia não ensina contenção física. Não use punição, ameaça ou exigência de contato visual para interromper a situação. Em risco imediato de lesão grave, dificuldade para respirar ou impossibilidade de manter segurança, peça ajuda de emergência. No Brasil, SAMU 192. Um plano individual para situações recorrentes deve ser construído com profissionais e a escola.

Depois que a criança se recuperar, ofereça descanso e escuta acessível. A equipe pode revisar o que antecedeu a situação e qual apoio faltou. O registro deve servir para prevenir sofrimento, sem expor a criança em vídeos ou transformar o episódio em exemplo público.
''',['Sinais de que precisamos reduzir exigências','O que costuma acolher, segundo a criança','Com quem elaborar um plano seguro']),
ch('Brincadeira, convivência e consentimento', '''
Brincar pode incluir conversar, construir, alinhar, observar, repetir movimentos ou explorar materiais. Conheça o interesse da criança antes de propor outra forma de participação. Entrar na brincadeira exige perceber se ela aceita companhia. Um adulto pode oferecer uma possibilidade e esperar, sem controlar todo o enredo. [E3]

Na escola, combine oportunidades de convívio com acesso a pausas. Não obrigue abraço, toque, apresentação em público ou participação em grupo como prova de socialização. Ensine colegas a respeitar recusas e formas diferentes de comunicação. A responsabilidade por impedir bullying pertence aos adultos e à instituição, sem exigir que a criança esconda suas diferenças.

**Exemplo fictício:** uma criança gosta de organizar carrinhos. Um colega pergunta se pode escolher uma cor para a próxima fila; ela pode aceitar ou recusar. A interação pode ser curta e ainda ter valor. O adulto observa acesso e respeito, em vez de avaliar se a brincadeira parece típica.

Situações de violência, humilhação ou exclusão precisam ser registradas e levadas à coordenação pelos canais adequados. Preserve informações pessoais e procure a rede de proteção quando necessário. Não atribua o problema apenas a uma suposta falta de habilidade social da criança.
''',['Brincadeira que a criança escolhe','Como ela pode aceitar ou recusar companhia','Barreira de convivência a conversar com a escola']),
ch('Alimentação, sono e autocuidado', '''
Dificuldades de sono, alimentação, uso do banheiro e cuidados pessoais merecem acolhimento e investigação quando prejudicam saúde ou participação. Dor, constipação, condições médicas, ansiedade e barreiras sensoriais podem estar envolvidas. Não conclua que uma recusa é teimosia nem atribua tudo a TDAH ou autismo. [E3, E4]

Organize uma etapa acessível de cada vez e proteja a privacidade. Uma sequência visual pode ajudar a lembrar lavar as mãos; roupas mais fáceis de manejar podem facilitar autonomia. Peça consentimento para ajudar e explique o que vai fazer. Cuidados íntimos exigem proteção e adultos responsáveis, sem exposição para ensinar outras pessoas.

Não force alimentação, não retenha água, comida, banheiro ou comunicação para conseguir uma resposta. Engasgos, perda de peso, ingestão muito restrita ou sofrimento intenso precisam de avaliação. Não inicie dietas de exclusão, suplementos ou medicamentos com promessa de tratar autismo ou TDAH. O NICE não recomenda dietas de exclusão para características centrais do autismo. [E3, seção 1.3.2]

Problemas persistentes de sono devem ser discutidos com a equipe. O guia não recomenda melatonina nem outras substâncias por conta própria. A prioridade é compreender a dificuldade e elaborar um plano individual seguro.
''',['Etapa de autocuidado que precisa de adaptação','Pergunta sobre saúde para levar à equipe']),
ch('Família e escola: uma reunião com decisões', '''
Leve uma situação concreta, um interesse da criança e a pergunta que deseja responder. Se houver relatórios profissionais, compartilhe apenas o necessário pelos canais adequados. Uma conversa produtiva termina com um acordo pequeno, quem vai colocá-lo em prática e quando rever. [E1, E2, E3]

**Exemplo fictício:** a família relata sofrimento na chegada. A escola observa barulho e espera no portão. Com participação da criança, combinam um ponto de entrada mais tranquilo, um adulto de referência e uma imagem da primeira atividade. Definem uma data de conversa para verificar conforto e presença, sem estabelecer que ela precisa parar de demonstrar incômodo.

No Brasil, a Lei 14.254/2021 trata de acompanhamento integral a educandos com dislexia, TDAH ou outro transtorno de aprendizagem, articulando educação e saúde. Consulte o texto e os procedimentos da rede. Ela não significa que todas as condições têm os mesmos critérios de acesso a todo serviço. Direitos relacionados ao autismo e à deficiência têm outros marcos; a orientação individual deve vir dos canais competentes. [E6]

As páginas do CDC descrevem serviços e leis dos Estados Unidos. As ideias pedagógicas podem informar uma conversa, mas os programas IEP e 504 citados nessas páginas não são nomes de direitos brasileiros. O plano deste livro é um registro de apoio, sem substituir documentos oficiais da escola.
''',['Situação para a reunião','Acordo, responsável e data de revisão','Pergunta sobre os recursos da rede']),
ch('Tratamentos e promessas: o que perguntar', '''
Antes de aceitar uma proposta, pergunte qual necessidade ela pretende atender, quais evidências existem para aquela idade e como serão acompanhados benefícios e efeitos indesejados. Peça que expliquem a participação da criança e como sua comunicação e recusa serão respeitadas. O nome de uma técnica, sozinho, não garante qualidade. [E1, E3, E4]

No TDAH, recomendações de tratamento variam com a idade. O CDC, citando a AAP, destaca treinamento de responsáveis como primeira linha para menores de seis anos; crianças maiores podem ter combinação de apoios e tratamento medicamentoso conforme avaliação. O NICE tem diretrizes próprias. Essas referências informam a conversa com o profissional no Brasil e não autorizam iniciar, interromper ou ajustar medicamentos. [E1, E4]

No autismo, apoios devem considerar comunicação, participação, autonomia e condições associadas. Não existe uma intervenção única adequada a todas as crianças. Desconfie de cura garantida, desintoxicação, restrições alimentares universais, pressão para comprar imediatamente ou orientação para abandonar cuidado de saúde. [E3, E5]

Uma boa pergunta é: “Qual mudança de bem-estar ou acesso esperamos observar, e como saberemos se esta proposta está causando sofrimento?” Guarde a resposta e discuta dúvidas com profissionais habilitados, sem basear a decisão apenas em depoimentos de redes sociais.
''',['Objetivo que quero compreender','Pergunta sobre evidência e riscos','Como a criança participará da decisão']),
ch('Plano de apoio: um exemplo preenchido', '''
Este exemplo é fictício e não descreve tratamento individual. Ele mostra como um acordo pode ser específico sem usar dados de identificação ou transformar comportamento em pontuação.

**Situação:** uma criança dos anos iniciais fica angustiada ao receber uma folha cheia de exercícios. Ela relata que “não sabe por onde começar”. Gosta de desenhar e consegue explicar ideias oralmente.

**Barreira a investigar:** quantidade de informação apresentada e clareza da primeira etapa. A equipe também observa se há dificuldade de leitura, sem presumir um diagnóstico pelo episódio.

**Adaptação combinada:** a professora mostra uma questão por vez, explica o objetivo e oferece resposta oral quando isso for compatível com a atividade. A criança escolhe um sinal para pedir pausa ou ajuda. A pausa não depende de atingir um número de acertos.

**Como rever:** família, criança e professora conversam na data combinada sobre conforto, compreensão e acesso à tarefa. Se não ajudar, mudam a proposta e verificam outras barreiras. O registro não conclui que a criança “melhorou o autismo” ou “controlou o TDAH”. Ele descreve uma situação de aprendizagem e o apoio experimentado. Profissionais responsáveis decidem se é necessária avaliação adicional.
''',['Situação e interesse da criança','Adaptação e escolha possível','Quem acompanha e quando revisar']),
ch('Um percurso flexível de quatro encontros', '''
Você pode organizar a leitura em quatro encontros curtos, sem prazo obrigatório e sem promessa de resultado. Pause sempre que a conversa ficar cansativa. A criança participa de forma acessível, conforme sua vontade e possibilidade, sem precisar ouvir todas as discussões adultas.

**Primeiro encontro:** identifiquem interesses e uma situação concreta de dificuldade. Releiam os capítulos sobre observação e comunicação. Escolham uma pergunta que ainda precisa de resposta.

**Segundo encontro:** proponham uma adaptação pequena, como uma instrução mais clara ou um lugar menos ruidoso. Confiram se a criança aceita e se há condições de segurança e recursos para aplicá-la.

**Terceiro encontro:** escutem como foi. O registro pode dizer que nada ajudou. Isso orienta a revisão e não significa falha da criança ou da família. Procurem apoio especializado quando a necessidade ultrapassar o ajuste cotidiano.

**Quarto encontro:** decidam o que manter, mudar ou interromper e quem vai acompanhar. Reorganizar os encontros é permitido. A conclusão das leituras no mini-site marca apenas páginas que você leu; não representa desenvolvimento, adesão ao tratamento ou avaliação de uma criança.
''',['Encontro que faz sentido agora','Pergunta pendente','Próxima conversa de revisão']),
ch('Fontes, linguagem e revisão pendente', '''
As fontes abaixo foram consultadas na elaboração editorial em outubro de 2026. Os códigos usados nos capítulos identificam recomendações de saúde, ajustes escolares e o texto legal brasileiro. As adaptações e exemplos são propostas educativas, cuja utilidade precisa ser observada com cada criança. Não constituem um programa clínico validado.

'''+ '\n\n'.join(f'- **E{i+1}** — [{label}]({url})' for i,(label,url) in enumerate(LEARNING_SOURCES))+'''

O texto original do BrandOS ainda precisa de revisão por profissionais habilitados em desenvolvimento infantil e educação inclusiva, com participação de famílias e pessoas com experiência vivida. Não houve diagnóstico, atendimento, teste de eficácia ou revisão clínica independente nesta produção. A conferência de arquivos e fontes não substitui essas etapas. Evitamos a expressão “problemas especiais” para descrever crianças; necessidades de apoio são específicas e podem mudar. A capa é uma ilustração editorial.
''')]
    save(book)

if __name__=='__main__':
    upgrade_existing();newborn();inclusive()
