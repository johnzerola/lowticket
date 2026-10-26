"""Original household guide and broadly Christian devotional content."""
import importlib.util
from pathlib import Path
spec=importlib.util.spec_from_file_location('core',Path(__file__).with_name('author_core.py'))
core=importlib.util.module_from_spec(spec);spec.loader.exec_module(core)
chapter,day=core.chapter,core.day

casa={
 'slug':'rainha-da-casa','title':'Rainha da Casa','subtitle':'Organização possível e uma rotina que cabe na sua vida',
 'kind':'household','theme':{'ink':'#6D2838','paper':'#FBF5E9','accent':'#A54E38','heading_font':'DejaVu Serif'},
 'validation':'Guia editorial completo. A adequação a diferentes casas e famílias precisa de teste de uso; produtos e superfícies seguem seus fabricantes.',
 'chapters':[
chapter('Uma casa vivida, não uma vitrine', '''
Uma casa em ordem permite encontrar o que se usa, circular com segurança e cuidar do que é necessário. Isso não exige que todos os ambientes pareçam prontos para uma fotografia. Pessoas trabalham, descansam, cozinham, adoecem e mudam seus planos. Uma rotina doméstica precisa considerar essas condições.

O título deste caderno é um convite a ter mais clareza sobre o cuidado da casa, e não a assumir tudo sozinha. Se há outras pessoas morando com você, existe trabalho para dividir. Se você mora só, a divisão acontece entre os dias, os recursos disponíveis e os limites que deseja respeitar.

Comece pelo que facilita a vida: uma passagem livre, utensílios limpos para a próxima refeição, roupas necessárias e lugares reconhecíveis para os objetos. A aparência pode ser cuidada depois, conforme seu interesse e disponibilidade. Uma rotina útil é aquela que pode ser ajustada sem culpa.
'''),
chapter('Faça um mapa antes de fazer uma lista', '''
Observe a casa sem começar uma faxina. Identifique os ambientes usados com mais frequência e anote onde a falta de organização gera uma dificuldade concreta. Talvez você perca tempo procurando chaves, não encontre espaço para cozinhar ou acumule roupas porque falta um lugar para separá-las.

Escolha uma prioridade de funcionamento e uma de conforto. A primeira pode ser liberar a pia; a segunda, deixar uma cadeira disponível para descansar. Esse recorte evita confundir uma necessidade cotidiana com uma reforma completa.

Observe também os recursos: tempo, mobilidade, ventilação, produtos adequados e ajuda disponível. Um método que depende de subir em lugares altos, mover móveis pesados ou usar produtos incompatíveis não é um bom plano. Adapte as tarefas a quem as fará e peça ajuda quando necessário.

Não compre organizadores nesta etapa. Primeiro identifique o que precisa ser guardado, onde é usado e quais espaços já existem. Uma caixa comprada antes do diagnóstico pode apenas mudar a desordem de lugar.
''',['Ambiente que mais dificulta meu dia','Uma prioridade de funcionamento','Uma melhoria de conforto','Limite ou adaptação necessários']),
chapter('A rotina mínima de um dia ocupado', '''
Defina um pequeno conjunto de tarefas que mantém a casa utilizável. Ele pode incluir cuidar da louça necessária, recolher resíduos, deixar uma passagem livre e separar o que será usado no dia seguinte. Não transforme essa lista em uma obrigação universal: uma casa com crianças pequenas ou uma pessoa em recuperação tem necessidades diferentes.

Faça uma sequência que acompanhe momentos já existentes. Depois de preparar uma refeição, guarde os alimentos de forma adequada e cuide da área utilizada. Ao trocar de roupa, coloque cada peça no destino escolhido: guardar, arejar conforme necessidade ou lavar. Quanto mais clara a decisão, menos objetos ficam esperando uma segunda triagem.

Se o dia estiver difícil, escolha apenas o necessário para segurança e funcionamento. Não deixe de descansar para “zerar” a casa. Tarefas adiáveis podem receber um próximo momento em vez de ocupar a madrugada.

No complemento digital, marque tarefas concluídas para observar sua rotina. O número de marcas não é uma avaliação do seu cuidado ou do seu valor.
''',['Minha rotina mínima','O que pode esperar hoje','O que facilita o começo de amanhã']),
chapter('Cozinha: preparar, usar e encerrar', '''
Divida a cozinha em três funções: preparar alimentos, cozinhar e guardar. Utensílios de uso frequente devem ter um lugar acessível e seguro. Produtos de limpeza precisam ficar separados de alimentos e fora do alcance de crianças e animais.

Antes de cozinhar, retire da bancada objetos que não serão usados e confira se há utensílios limpos. Durante o preparo, mantenha alimentos crus separados dos alimentos prontos e lave as mãos após manusear ingredientes que exigem esse cuidado. Siga orientações de segurança alimentar e do fabricante para superfícies e equipamentos.

Ao encerrar, guarde os alimentos perecíveis com segurança, recolha resíduos e cuide da área de preparo. A limpeza profunda de armários pode ser uma tarefa separada; não precisa acontecer após cada refeição.

Escolha um ponto que costuma acumular objetos, como uma mesa ou bancada. Defina quais itens pertencem ali e o destino dos demais. Uma bandeja pode reunir objetos temporários, mas também precisa de uma regra de saída para não virar depósito permanente.
''',['O que precisa ficar acessível','Um ponto de acúmulo','Minha sequência de encerramento']),
chapter('Banheiro: frequência e produtos adequados', '''
Observe uso, umidade e ventilação para planejar o cuidado do banheiro. Superfícies que ficam visivelmente sujas precisam de atenção; tarefas menos frequentes podem ser distribuídas pela semana. Secar pequenas áreas molhadas, quando seguro e apropriado, ajuda a manter o espaço utilizável.

Use produtos conforme o rótulo, com ventilação e proteção indicadas. Nunca misture água sanitária ou outros produtos de limpeza com amônia, ácidos ou outros limpadores. Não crie misturas caseiras para aumentar o efeito. Mantenha cada produto em sua embalagem identificada.

Separe utensílios destinados ao vaso sanitário dos usados em outras superfícies. Guarde-os de maneira que possam secar e não contaminem itens de uso pessoal. Para materiais delicados, consulte a orientação de conservação antes de aplicar um produto.

Se houver mofo recorrente ou vazamento, uma rotina de limpeza pode não resolver a causa. Identifique a necessidade de manutenção e procure serviço adequado. Evite subir em apoio improvisado ou acessar instalações elétricas/molhadas sem preparo.
''',['Cuidados frequentes','Tarefa semanal possível','Manutenção que precisa ser resolvida']),
chapter('Quarto: guardar o que está em uso', '''
Um quarto funcional precisa oferecer acesso aos itens necessários e espaço para descanso. O primeiro passo não é reorganizar todo o armário: escolha uma superfície ou uma categoria pequena. Pode ser a mesa de cabeceira, uma prateleira ou as roupas usadas durante a semana.

Separe decisões diferentes. Guardar algo que tem lugar definido costuma ser uma ação rápida; decidir se deseja manter um objeto pode exigir mais tempo. Para itens sem destino, crie uma pequena área de decisão com um momento marcado para revisão. Evite espalhar o conteúdo inteiro do armário quando não há tempo para encerrar.

Considere a altura e a frequência de uso. Objetos pesados e itens necessários devem ficar em posições seguras e acessíveis para quem usa o espaço. Não bloqueie saídas ou passagens para acomodar uma solução de armazenamento.

Combine uma regra para roupas usadas que ainda não irão para lavagem, se isso fizer sentido. A regra deve ser clara e compatível com higiene e conservação, sem transformar uma cadeira inteira em um guarda-roupa provisório.
''',['Pequena área escolhida','Objetos que têm destino','Decisão que merece outro momento']),
chapter('Roupas: um fluxo com começo e fim', '''
O trabalho com roupas inclui separar, lavar, secar e guardar. Se uma dessas etapas não cabe no dia, o acúmulo pode aparecer em outra parte do fluxo. Antes de iniciar uma máquina, confira se haverá condição segura de secagem e espaço para finalizar.

Leia as etiquetas das peças e os manuais dos equipamentos. Separe conforme os cuidados necessários e use os produtos nas quantidades indicadas. Não trate todas as roupas como se tivessem o mesmo tecido, cor ou condição de limpeza.

Uma frequência possível depende da quantidade de pessoas, do clima e do que é usado. Pode ser mais útil planejar cargas compatíveis com sua capacidade do que definir um dia fixo que sempre fica sobrecarregado.

Para dividir a responsabilidade, distribua o ciclo completo ou defina claramente a passagem entre etapas. “Eu lavo e você guarda amanhã” é mais concreto do que “alguém cuida da roupa”. Avise se uma etapa não acontecer, para que o restante do plano possa ser ajustado.
''',['Etapa em que costuma haver acúmulo','Capacidade de finalizar uma carga','Como dividir ou distribuir o fluxo']),
chapter('Entradas, papéis e objetos sem destino', '''
Chaves, correspondências e pequenos objetos costumam parar perto de onde entram na casa. Em vez de exigir que todos caminhem até um armário distante, observe o trajeto e escolha um ponto simples de apoio, sem comprometer a circulação.

Para papéis, uma triagem inicial pode usar três destinos: ação necessária, guardar e descartar de forma apropriada. Documentos pessoais e informações sensíveis não devem ser deixados expostos. Antes de descartar, confira se há prazo de guarda ou necessidade de consulta.

Reserve um momento curto para a categoria “ação necessária”. Uma pilha organizada continua pendente se ninguém sabe o que fazer com ela. Registre a próxima ação e o prazo real quando houver.

Na saída, uma pequena conferência pode evitar procura: item necessário, endereço/compromisso e material específico daquele dia. Adapte a lista ao que você realmente usa, sem criar uma inspeção longa antes de cada deslocamento.
''',['Ponto de chegada dos objetos','Destinos dos papéis','Uma ação pendente e seu prazo']),
chapter('Planeje a semana por capacidade', '''
Escolha algumas tarefas que não precisam acontecer todos os dias e distribua-as pelos intervalos disponíveis. Não use o dia com mais tempo como depósito de todas as pendências. Uma semana com trabalho extra, viagem ou cuidado de saúde pede outra distribuição.

Uma proposta inicial: em um dia cuidar de roupas; em outro, de um ambiente úmido; em outro, revisar alimentos e compras. Isso é um exemplo de organização, não frequência sanitária obrigatória. Ajuste conforme uso, sujeira, recursos e orientações técnicas necessárias.

Deixe tarefas de maior esforço para condições adequadas e considere ajuda. Não mova móveis pesados ou trabalhe em altura para cumprir uma marca no calendário. Uma necessidade de manutenção pode virar agendamento de serviço, não tarefa doméstica improvisada.

No planejador digital, escolha responsáveis e dias. A lista serve para combinar e revisar, não para vigiar cada pessoa. Se uma tarefa não acontecer, primeiro observe o motivo e o impacto sobre o restante do plano.
''',['Três tarefas da semana','Dias em que cabem','Responsáveis ou recursos','Espaço para imprevistos']),
chapter('Divida o trabalho com acordos claros', '''
Fazer uma tarefa e lembrar a outra pessoa de fazê-la são trabalhos diferentes. Uma divisão mais clara inclui perceber a necessidade, planejar e encerrar. Se uma pessoa precisa orientar todas as etapas, a carga mental pode continuar concentrada.

Converse sobre necessidades concretas do espaço compartilhado. Defina o resultado esperado, a frequência inicial e como avisar quando algo não puder acontecer. Considere idade, capacidade, saúde e disponibilidade; divisão não precisa significar tarefas idênticas para todos.

Use um encontro curto para ajustar o que não funcionou. Procure descrever o impacto sem transformar o assunto em julgamento de caráter. “Não havia louça limpa para preparar a refeição” aponta uma necessidade; rótulos pessoais não ajudam a redesenhar o acordo.

Se mora só, traduza a conversa para seus próprios limites: o que pode simplificar, contratar quando viável, fazer com menos frequência ou deixar para depois. A ausência de outra pessoa não torna sua capacidade ilimitada.
''',['Necessidade compartilhada','Responsabilidade combinada','Como avisar um impedimento','Quando revisar o acordo']),
chapter('Descarte e compras sem criar outro problema', '''
Antes de comprar uma solução, confirme o que ela precisa resolver. Meça o espaço e observe como o item será usado. Um organizador que bloqueia acesso ou exige manutenção extra pode dificultar a rotina, mesmo que fique bonito.

Para reduzir objetos, escolha uma categoria pequena e separe decisões possíveis. Não descarte pertences de outra pessoa sem acordo. Itens com valor afetivo podem precisar de outro momento; você pode começar pelo que já tem destino claro.

Destine resíduos conforme as regras locais. Pilhas, eletrônicos, medicamentos e produtos químicos não devem ser tratados como descarte doméstico comum sem orientação. Retire informações pessoais de documentos antes da destinação adequada.

Faça uma pequena lista de compras necessárias depois dessa observação. Separe necessidade, reposição e desejo. Uma rotina doméstica não depende de ter todos os acessórios de uma lista; o objetivo é resolver o problema identificado com os recursos disponíveis.
''',['Problema que uma compra resolveria','Alternativa que já possuo','Item a destinar corretamente']),
chapter('Um recomeço em sete movimentos', '''
Quando a casa parecer difícil de retomar, não tente compensar tudo em uma sessão. Use esta sequência flexível, interrompendo quando atingir seu limite:

1. Verifique uma necessidade imediata de segurança ou higiene.
2. Libere uma passagem ou superfície necessária.
3. Reúna resíduos e dê a destinação adequada.
4. Cuide do que será usado na próxima refeição ou compromisso.
5. Devolva uma categoria pequena de objetos ao lugar.
6. Registre uma manutenção ou decisão que não será resolvida hoje.
7. Escolha o próximo momento possível e encerre.

Não há obrigação de completar os sete movimentos de uma vez. Se só o primeiro couber, ele já orienta uma decisão. Ao terminar, observe o que facilitou seu uso da casa em vez de procurar uma transformação visual completa.

O planejador é um apoio, não um padrão de perfeição. Você pode alterar tarefas, responsáveis e horários conforme sua realidade muda.
''',['Meu primeiro movimento hoje','Onde vou encerrar','O que deixo para o próximo momento']),
chapter('Revisão e conservação do seu plano', '''
Uma vez por semana, quando possível, observe se a lista ainda descreve sua casa. Retire tarefas que perderam sentido, adapte frequências e reveja acordos. Se há problemas repetidos, procure a causa: falta de espaço, objeto sem destino, manutenção ou responsabilidade mal combinada.

Guarde uma cópia dos registros digitais antes de limpar os dados do navegador. Este complemento mantém as informações localmente; não compartilha automaticamente o planejamento com outros moradores. Para um acordo coletivo, mostre ou exporte o plano escolhido.

Referência de segurança consultada: CDC, orientação sobre limpeza e desinfecção doméstica. A frequência e o produto adequados dependem do contexto e das instruções do fabricante. Este guia não substitui orientação profissional para reparos, materiais especiais ou riscos sanitários específicos.
''',['O que está funcionando','O que vou mudar','Próxima revisão possível'])]}

casa['house_tasks']=[
 {'id':'pia','label':'Cuidar da louça necessária para a próxima refeição','frequency':'Conforme uso'},
 {'id':'bancada','label':'Limpar a área utilizada no preparo de alimentos','frequency':'Após uso'},
 {'id':'residuos','label':'Verificar resíduos e descarte adequado','frequency':'Conforme necessidade'},
 {'id':'passagens','label':'Liberar passagens e saídas','frequency':'Verificação frequente'},
 {'id':'banheiro','label':'Planejar o cuidado do banheiro','frequency':'Conforme uso e condições'},
 {'id':'roupas','label':'Finalizar um ciclo de roupas','frequency':'Conforme demanda'},
 {'id':'papel','label':'Tratar uma ação pendente nos papéis','frequency':'Revisão semanal proposta'},
 {'id':'alimentos','label':'Conferir alimentos e lista de compras','frequency':'Antes de comprar'},
 {'id':'superficie','label':'Organizar uma superfície escolhida','frequency':'No intervalo disponível'},
 {'id':'manutencao','label':'Registrar ou acompanhar uma manutenção','frequency':'Conforme necessidade'},
 {'id':'acordos','label':'Rever a divisão de tarefas','frequency':'Revisão combinada'},
 {'id':'amanha','label':'Separar o necessário para o próximo compromisso','frequency':'Quando útil'}]

faith={
 'slug':'21-dias-com-deus','title':'21 Dias para se Reconectar com Deus','subtitle':'Leitura, oração e reflexão no cotidiano',
 'kind':'daily','theme':{'ink':'#303B5B','paper':'#F8F2E9','accent':'#876332','heading_font':'DejaVu Serif'},
 'validation':'Reflexões originais de abordagem cristã geral, sem reprodução de tradução bíblica. Revisão de adequação religiosa e leitura com o público ainda não realizadas.',
 'chapters':[chapter('Um convite à presença', '''
Este percurso reúne 21 propostas de leitura, oração e escrita. Ele não estabelece um prazo para alcançar uma experiência espiritual nem mede sua fé pela quantidade de páginas preenchidas. A intenção é oferecer um lugar para prestar atenção ao que você vive e levar isso à reflexão diante de Deus.

A abordagem é cristã e geral. As referências bíblicas indicam passagens para ler em uma tradução que você já possui ou pode acessar legitimamente. Não reproduzimos o texto de uma tradução específica. Os comentários e as propostas de oração são originais; não devem ser confundidos com versículos ou mensagens recebidas diretamente de Deus.

Você pode adaptar a linguagem à sua tradição e procurar acompanhamento em uma comunidade de confiança. O diário é pessoal. Não há obrigação de registrar detalhes que você não deseja guardar, nem de compartilhar o que escreveu.

Em situações de violência, sofrimento intenso ou necessidade de cuidado, a prática espiritual pode coexistir com busca de proteção e ajuda profissional. Este livro não orienta interromper tratamentos nem permanecer em relações que coloquem sua segurança em risco.
'''),chapter('Como usar este diário', '''
Escolha um momento possível, leia a passagem no contexto e observe o que ela desperta. O roteiro diário oferece uma reflexão, uma ação pequena, uma proposta de oração e perguntas. Você não precisa concordar imediatamente com todas as interpretações; anote também dúvidas e leve-as a uma leitura mais cuidadosa ou a uma conversa de confiança.

Uma pausa curta pode ser suficiente para começar. Se o dia não permitir leitura e escrita, retome quando houver condição. Não compense uma interrupção transformando a prática numa corrida para preencher páginas.

No complemento digital, suas anotações ficam neste navegador. Exporte uma cópia se quiser preservá-las; escolha um local privado para o arquivo. Não são enviados pedidos de oração ou mensagens a terceiros.
''',['O que me trouxe a este percurso','Momento possível para a leitura','Como quero cuidar da privacidade do diário'])]
}
F=[
('Começar com o que você tem','Lucas 10:38–42','A cena de Marta e Maria convida a observar a tensão entre muitas demandas e a atenção ao encontro. Não precisamos usá-la para desvalorizar o trabalho de cuidado: esse trabalho existe e precisa ser repartido. Para esta leitura, pergunte o que ocupa sua atenção e o que você deseja escutar com mais presença.','Separe alguns minutos e nomeie uma preocupação sem tentar resolvê-la inteira. Leia a passagem antes de abrir outras tarefas.','Deus, acolhe meu começo possível. Ajuda-me a perceber o que pede atenção neste momento.',['O que ocupa minha atenção','O que desejo trazer à oração']),
('Reconhecer limites','Salmo 46','O salmo fala de refúgio em meio a abalos, não de uma vida sem dificuldade. Reconhecer limites não exige abandonar responsabilidades; pode significar distinguir o que cabe a você do que não pode controlar. Procure ler o salmo completo, observando as imagens e o movimento do texto.','Escreva uma coisa sobre a qual pode agir e outra que hoje precisa entregar à oração sem prometer uma solução imediata.','Deus, dá-me clareza para agir no que é possível e humildade diante do que não controlo.',['Onde posso agir','O que não está sob meu controle']),
('Escutar antes de responder','Tiago 1:19–27','A passagem aproxima escuta, fala e ação. É possível ouvir apenas para preparar uma resposta, sem compreender a outra pessoa. A leitura de hoje convida a diminuir a pressa, mantendo discernimento: escutar não significa aceitar agressão ou abrir mão de limites necessários.','Numa conversa segura, procure compreender uma ideia antes de responder. Se não houver conversa hoje, releia uma mensagem importante com atenção ao que está realmente escrito.','Deus, ajuda-me a ouvir com atenção e a responder com responsabilidade.',['O que percebi ao escutar','Que resposta merece mais cuidado']),
('Olhar para dentro com honestidade','Salmo 139:23–24','Uma oração de exame não precisa se tornar acusação permanente. Olhar para dentro pode revelar gratidão, incoerências, desejos e necessidades de mudança. A honestidade que procuramos não exige uma imagem perfeita de nós mesmos, mas disposição para reconhecer o que está acontecendo.','Nomeie uma atitude que deseja compreender melhor. Descreva um acontecimento concreto, evitando rótulos sobre toda a sua pessoa.','Deus, acompanha meu olhar sobre mim. Que a verdade abra espaço para cuidado e mudança.',['Situação que desejo compreender','Mudança pequena que posso considerar']),
('Apresentar as preocupações','Filipenses 4:4–9','O convite à oração e à gratidão aparece numa carta escrita em contexto de dificuldades. Não é uma fórmula para impedir ansiedade ou substituir cuidado de saúde. Levar preocupações à oração pode ser parte de uma vida que também procura apoio, conversa e ações práticas.','Escreva sua preocupação em uma frase e identifique uma pessoa ou recurso a que pode recorrer, se precisar.','Deus, receba o que pesa hoje. Ajuda-me a reconhecer caminhos de cuidado e apoio.',['Preocupação que apresento','Apoio que posso buscar']),
('Dar lugar ao lamento','Salmo 13','O salmo inclui perguntas, demora e pedido de ajuda. A linguagem da fé também pode acolher tristeza e incerteza. Você não precisa substituir um sentimento difícil por uma frase otimista para que sua oração seja válida. Leia o percurso inteiro do salmo, sem apagar o início.','Escreva uma pergunta honesta. Se preferir não registrar, permaneça um momento em silêncio e reconheça o que sente.','Deus, escuta também minhas perguntas. Acompanha-me no que ainda não sei nomear.',['Pergunta que carrego','O que preciso hoje']),
('Descansar sem transformar tudo em tarefa','Marcos 6:30–32','Na passagem, o movimento de recolher-se vem depois de atividade e relato. O descanso não precisa ser prêmio por terminar todas as demandas. Respeitar o corpo e os limites pode fazer parte de uma vida de cuidado, mesmo quando as condições não permitem um dia inteiro livre.','Procure uma pausa possível e segura. Na revisão da semana, escolha uma prática que ajudou e uma exigência que pode ser reduzida.','Deus, ensina-me a receber o descanso possível e a respeitar meus limites.',['O que ajudou nesta semana','Uma pausa possível','Exigência que posso rever']),
('Habitar o dia de hoje','Mateus 6:25–34','O texto fala de preocupação e atenção ao presente dentro de um ensinamento maior. Ele não deve ser usado para censurar quem enfrenta insegurança real de alimento, moradia ou renda. A reflexão de hoje é sobre como agir no presente sem exigir de si o controle de todo o futuro.','Escolha uma ação necessária para hoje e separe uma preocupação futura que pode ser revisada em outro momento.','Deus, ajuda-me a viver este dia com responsabilidade e a buscar apoio para minhas necessidades.',['O que pede uma ação hoje','O que pode esperar uma revisão']),
('Vestir o cuidado nas relações','Colossenses 3:12–17','As imagens de compaixão, bondade e paciência dizem respeito a atitudes concretas, não apenas a sentimentos agradáveis. Elas não eliminam conflitos nem exigem tolerar violência. Pergunte como um valor pode aparecer numa escolha pequena e responsável em uma relação segura.','Escolha uma atitude de cuidado: falar com clareza, agradecer uma ajuda ou reconhecer um limite.','Deus, que meu cuidado apareça nas escolhas e nas palavras de hoje.',['Valor que desejo praticar','Ação concreta que escolhi']),
('Perceber quem está perto','Lucas 10:25–37','A parábola do samaritano desloca a atenção para o cuidado de alguém em necessidade. Leia-a sem reduzir as pessoas a exemplos ou a destinatários de um gesto que só valoriza quem ajuda. Pergunte o que é necessário, o que você pode oferecer e quais recursos são mais adequados.','Observe uma necessidade próxima e considere uma ajuda possível, respeitando consentimento, capacidade e segurança.','Deus, abre meus olhos para as pessoas e orienta meu modo de ajudar.',['Necessidade que percebi','Ajuda possível e seus limites']),
('Encontrar palavras para orar','Mateus 6:5–13','Jesus trata da oração dentro de um ensino que também questiona a exibição religiosa. A oração não precisa impressionar nem reproduzir uma experiência alheia. Leia a passagem na sua tradução e observe os temas que organiza: relação com Deus, necessidades, perdão e orientação.','Use palavras simples para apresentar uma necessidade e agradecer algo concreto. Não é necessário escrever uma oração longa.','Deus, recebe minhas palavras simples e também o que não consigo dizer.',['Uma necessidade','Um agradecimento','Uma frase de oração própria']),
('Cuidar da maneira de falar','Provérbios 15:1–4','Provérbios reúne ensinamentos de sabedoria que pedem atenção ao contexto. Uma resposta cuidadosa pode ajudar uma conversa, mas não garante que outra pessoa reagirá bem. Você é responsável pelo que escolhe dizer, não pelo controle de todas as reações.','Reescreva uma frase difícil de modo mais claro e respeitoso. Preserve a informação e o limite que precisam ser comunicados.','Deus, ajuda-me a falar com verdade e cuidado, sem esconder o que precisa ser dito.',['Frase que desejo rever','Como posso comunicá-la melhor']),
('Receber a possibilidade de retorno','Lucas 15:11–24','A parábola apresenta afastamento, necessidade e acolhimento. Ela não exige que você transforme toda situação familiar numa reprodução literal da história. Para a leitura de hoje, observe o movimento de reconhecer onde está e considerar uma volta possível, com responsabilidade e discernimento.','Identifique uma prática de fé que deseja retomar, sem se impor compensar todo o tempo em que ela não aconteceu.','Deus, acompanha meu retorno possível. Ajuda-me a começar com honestidade.',['O que desejo retomar','Primeiro passo que cabe hoje']),
('Caminhar com outras pessoas','Hebreus 10:19–25','O texto associa perseverança, encontro e encorajamento. Comunidade não significa ausência de perguntas nem autorização para invasão de privacidade. Relações de confiança permitem apoio, responsabilidade e limites. Se você não encontra hoje um espaço seguro, essa necessidade merece cuidado.','Pense em alguém ou num grupo com quem possa conversar sobre a caminhada. Você escolhe o que deseja compartilhar.','Deus, ajuda-me a encontrar vínculos de cuidado e a respeitar os limites das pessoas.',['Apoio que reconheço','O que quero compartilhar ou preservar','Revisão desta segunda semana']),
('Reconhecer o caminho percorrido','Salmo 121','O salmo usa imagens de caminho e proteção. Uma leitura responsável não transforma essas imagens em promessa de que nenhum sofrimento ocorrerá. Você pode reconhecer apoios e pedir cuidado sem negar perdas ou incertezas que fazem parte da sua história.','Anote um apoio concreto que recebeu recentemente e, se desejar, uma maneira possível de agradecer.','Deus, obrigado pelos cuidados que reconheço. Sustenta-me também no que permanece difícil.',['Um cuidado que reconheci','Como desejo responder a ele']),
('Aproximar fé e responsabilidade','Miqueias 6:6–8','A passagem questiona a ideia de reduzir a relação com Deus a ofertas ou demonstrações exteriores. Sua linguagem reúne justiça, misericórdia e humildade. Observe como esses temas podem orientar decisões pequenas sem virar uma lista para julgar a vida inteira de outra pessoa.','Escolha uma decisão cotidiana em que possa agir com mais justiça ou reconhecer um erro.','Deus, orienta minhas escolhas para que minha fé também apareça na responsabilidade.',['Decisão que pede justiça','O que preciso aprender ou reconhecer']),
('Dar nome ao peso','Mateus 11:28–30','O convite de Jesus aos cansados pode acolher quem percebe sua carga. Não precisa ser usado para dizer que uma pessoa de fé nunca ficará exausta. Nomear o peso ajuda a considerar descanso, apoio, reorganização e cuidado, sem exigir uma solução imediata.','Liste uma carga e uma forma de buscar apoio. Se estiver em risco ou sofrimento importante, priorize proteção e ajuda adequada.','Deus, acompanha meu cansaço e ajuda-me a reconhecer quem pode caminhar comigo.',['Peso que consigo nomear','Apoio ou limite necessário']),
('Transformar intenção em cuidado','Tiago 2:14–18','O texto aproxima palavra e ação diante de uma necessidade concreta. Não é um convite a medir valor pela produtividade religiosa. Pergunte se um gesto é útil a quem recebe e compatível com sua capacidade, evitando prometer uma ajuda que você não poderá sustentar.','Faça uma ação pequena de cuidado ou planeje-a de forma responsável, com data e recurso realistas.','Deus, que minhas intenções encontrem caminhos honestos de ação.',['Cuidado que desejo oferecer','O que realmente posso cumprir']),
('Cultivar paz com limites','Romanos 12:9–18','A passagem inclui sinceridade, hospitalidade e busca de paz. A expressão de limite presente no próprio texto merece atenção: nem tudo depende de uma pessoa. Buscar paz não exige encobrir dano, aceitar violência ou reabrir um contato inseguro.','Escolha uma atitude que dependa de você: reparar uma palavra, esclarecer um acordo ou manter um limite necessário.','Deus, ajuda-me a buscar paz sem abandonar verdade, proteção e responsabilidade.',['O que depende de mim','Limite que preciso preservar']),
('Reconhecer sentido no percurso','Lucas 24:13–35','A narrativa de Emaús apresenta caminho, conversa e reconhecimento. Leia-a como uma história situada, sem exigir de sua própria vida o mesmo ritmo ou a mesma experiência. Às vezes uma conversa ajuda a compreender algo; outras vezes a pergunta permanece aberta.','Volte a um registro do começo e observe uma pergunta que mudou, um cuidado recebido ou uma dúvida que continua.','Deus, acompanha meu caminho e meu modo de compreender o que vivi.',['O que percebo ao reler','Pergunta que continua comigo']),
('Continuar sem encerrar a busca','João 15:1–8','A imagem da videira fala de vínculo e permanência. O fim destes 21 encontros não encerra uma relação nem exige começar outro desafio imediatamente. Você pode escolher uma leitura, uma oração simples ou um espaço de comunidade que deseje cultivar com liberdade e responsabilidade.','Escreva um plano pequeno de continuidade e uma maneira de retomar depois de uma pausa.','Deus, recebe o que vivi nestes dias. Ajuda-me a continuar com presença, humildade e cuidado.',['Prática que quero manter','Momento possível de continuidade','Como vou retomar após uma pausa'])]
for i,(title,ref,reflection,action,prayer,fields) in enumerate(F,1):
    faith['chapters'].append(chapter(f'Dia {i} — {title}',f'**Leitura sugerida:** {ref}. Leia na tradução de sua preferência, considerando a passagem no contexto.\n\n{reflection}\n\n## Uma ação possível\n\n{action}\n\n## Proposta de oração\n\n{prayer}',fields,day=i,reference=ref))
faith['chapters'].append(chapter('Seu diário continua', '''
Você pode voltar a qualquer uma das leituras, explorar seu contexto e procurar interpretações responsáveis em sua comunidade. Um comentário breve não substitui o estudo de um livro bíblico inteiro, e uma pergunta honesta não precisa ser apressadamente encerrada.

Preserve apenas os registros que deseja guardar. Se compartilhar algo, escolha com quem e com qual finalidade. A experiência espiritual não precisa ser transformada em depoimento público ou promessa comercial.

As referências bíblicas desta edição são indicações de leitura. Reflexões, exercícios e propostas de oração são texto original. Nenhum trecho é apresentado como reprodução de uma tradução bíblica protegida.
'''))

if __name__=='__main__':core.save([casa,faith])
