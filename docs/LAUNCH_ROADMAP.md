# BrandOS: plano para lançar e operar os produtos

Plano de execução baseado no estado real do projeto. Primeiro mercado: Brasil, em português. Primeiro produto: Rotina Blindada. Compra única como proposta inicial; duração do acesso, preço, suporte e condições precisam ser definidos antes da oferta pública. “Mini-SaaS” aqui significa um aplicativo privado de apoio ao material; assinatura não é requisito para entregar a primeira versão.

## Estado de partida

Capa final visual salva em `.data/artifacts/covers/rotina-blindada-capa-final.png`. Manuscrito em amostra: três dias desenvolvidos e pautas dos demais. Exportações de amostra em PDF/DOCX/EPUB testadas; EPUB aprovado pelo EPUBCheck. A última capa ainda não foi incorporada às exportações anteriores. Planner local funciona com registros individuais de teste. Há cinco páginas de proposta e cinco artigos locais em Astro, ainda como rascunhos/noindex. Não há checkout, webhook de compra, e-mail transacional, conta Instagram ou hospedagem de produção conectados.

## Produto inicial e experiência do comprador

Pacote proposto: guia completo de 21 dias em PDF, EPUB de leitura e mini-site para escrever e acompanhar o planejamento. PDF e EPUB permanecem úteis sem conexão; o mini-site permite sincronização entre dispositivos. EPUB refluível não será vendido como formulário sincronizado. Os campos digitais pertencem ao mini-site.

Fluxo: página de vendas → checkout Cakto ou Kiwify → confirmação autenticada da compra → direito de acesso ao produto → e-mail com link de entrada → escolha de objetivo/tempo possível → atividade diária → registro e revisão semanal → plano de continuidade. Redirecionamento de checkout não comprova pagamento.

Cada dia terá explicação curta, exemplo, ação concreta, campos de resposta e alternativa de retomada. Personalização inicial por objetivo, tempo disponível, data de início e respostas do usuário; não depender de geração por IA para a entrega contratada. O calendário de 21 dias organiza a prática, sem promessa de formar um hábito em prazo fixo.

## Ordem de execução

| Etapa | Entrega concreta | Critério de conclusão |
|---|---|---|
| 1. Conteúdo Rotina Blindada | Desenvolver dias 4–21; revisar dias 1–3, introdução, revisões semanais e continuidade. Alinhar exercícios do livro e aplicativo. | Sem capítulos em pauta apresentados como concluídos; instruções executáveis, exemplos específicos e alegações revisadas. |
| 2. Edições e validação editorial | Aplicar capa final, concluir diagramação PDF e versão EPUB/DOCX, revisar todas as páginas e links. | Texto sem cortes/erros conhecidos, campos com espaço adequado, arquivos abrindo, EPUBCheck sem erros; fontes e ativos com direitos compatíveis. |
| 3. Mini-site de produção | Interface mobile, autenticação gerenciada, direitos por produto, banco, arquivos privados, progresso, retomada, exportação de registros e recuperação de acesso. | Compradores distintos não acessam dados alheios; dados persistem entre sessões/dispositivos; acesso revogado deixa de permitir consultas privadas. |
| 4. Piloto de uso | Grupo inicial sugerido de 5–8 pessoas do público, com tarefas observáveis e registro de problemas. É meta de recrutamento, não teste já realizado. | Pessoas conseguem entrar, entender a atividade, registrar e retomar; problemas críticos corrigidos. O piloto não comprova transformação ou eficácia clínica. |
| 5. Venda e entrega | Página de vendas completa, produto no checkout escolhido, webhook, e-mail, suporte e teste ponta a ponta. | Pagamento confirmado concede acesso uma vez; reembolso/chargeback tratam o direito corretamente; compra e acesso conciliáveis. Usar sandbox quando disponível; compra real só dentro da autorização aplicável. |
| 6. Lançamento inicial | Publicar oferta/área privada prontas; acompanhar pagamentos, acesso, falhas, suporte e uso. | Operação monitorada e recuperação testada. Vendas e margem passam a ser medidas; não deduzidas da aprovação técnica. |
| 7. Próximos produtos | Reutilizar acesso e infraestrutura; produzir conteúdo e funções específicas na ordem proposta abaixo. | Cada produto tem revisão técnica e critérios próprios; não multiplicar cinco sites incompletos. |
| 8. Blog e Instagram | Publicar conteúdo útil do produto lançado; preparar e agendar carrosséis com integração oficial. | Site indexável e medido; fila social com status real de publicação e tratamento de falhas. Crescimento e ranking são resultados a medir. |

A página de vendas é preparada junto com o produto e concluída antes de cobrar. A estrutura SEO nasce no site; publicação contínua de artigos começa com o lançamento. Blog e Instagram do Rotina podem operar enquanto o segundo produto é produzido, sem esperar a conclusão dos cinco.

## Próximos produtos: formato e prioridade

| Ordem sugerida | Produto | E-book | Mini-site útil | Dependência de validação |
|---|---|---|---|---|
| 1 | Rotina Blindada | Guia e atividades de 21 dias | Objetivo, tempo, registros diários, progresso, revisões e retomada | Completar conteúdo; teste de compreensão/usabilidade; produção e compra/acesso. |
| 2 | Rainha da Casa | Rotinas por ambiente e frequência | Planejador semanal, seleção por tempo disponível e divisão de tarefas | Testar se a organização cabe em diferentes casas e não concentra todo o trabalho em uma pessoa. |
| 3 | 21 Dias para se Reconectar com Deus | Leituras e reflexões originais | Leitura do dia, diário privado e progresso | Definir tradição/abordagem e tradução bíblica com licença; revisão adequada. Áudios só entram na oferta quando produzidos. |
| 4 | Crochê do Zero | Guia visual e primeiro projeto | Checklist de materiais, etapas, vídeos e marcador de carreira | Executar a peça, testar molde e instruções com iniciantes; fotos/vídeos úteis e reais do processo. |
| 5 | Receitas Fáceis | Receitas e porções revisadas | Cardápio e lista de compras com base no catálogo testado | Preparar as receitas; conferir rendimento, equipamento, tempos e segurança alimentar. Não gerar receitas não testadas como se fossem verificadas. |

Os três últimos podem trocar de ordem conforme disponibilidade de revisão e material técnico. Nenhum precisa receber mini-site apenas para parecer mais completo: a função digital deve facilitar uma tarefa recorrente. O checkout e o backend podem ser comuns, com identidade visual e conteúdo específicos por marca.

## Hospedagem e acesso

Arquitetura recomendada: manter Astro nas páginas públicas/blog e usar backend gerenciado com Supabase Auth, PostgreSQL/RLS e storage privado para compradores. Frontend em hospedagem compatível com Astro; recomendação inicial de implantação em Netlify, sujeita a conferir plano, limites e custos para este uso. Webhooks e operações privilegiadas no backend, nunca no navegador público.

Um aplicativo compartilha o código; registros e direitos são separados por usuário/produto. Não criar um site por comprador. Um comprador de dois produtos usa a mesma identidade e recebe direitos independentes. Domínios/seções por marca podem apontar para a mesma infraestrutura. Não publicar o servidor Python local como autenticação de produção.

Antes de provisionar, registrar custos recorrentes, domínio, responsável pela conta e limites de uso. Configurar e-mail, variáveis secretas, backups/restauração, monitoramento, recuperação e exclusão/exportação dos dados. Diário e tokens de acesso não entram em analytics. A arquitetura detalhada está em `docs/BUYER_ACCESS_ARCHITECTURE.md`.

## Checkout: Cakto ou Kiwify

O usuário fará o cadastro/integração comercial no provedor escolhido. Preparar antes: nome, descrição, preço, prazo de acesso, entrega, suporte, condições aplicáveis e página de vendas. Integrar um provedor primeiro. A implementação deve usar sua documentação e credenciais reais; não presumir que ambos usam os mesmos eventos ou mecanismo de autenticação.

Backend: autenticar evento, mapear compra/produto, registrar idempotência, conciliar estados e conceder/revogar direitos. Eventos duplicados ou fora de ordem não podem restaurar acesso indevidamente. Testar também cliente já existente, segunda compra, múltiplos produtos e recuperação de acesso. Detalhes comerciais e custos ainda não foram definidos; preços atuais são hipóteses.

## Blog e SEO

Começar com um núcleo coerente do Rotina Blindada: escolher uma prioridade, planejar tempo possível, reduzir interrupções, retomar e revisar a semana. Pacote inicial proposto: um guia principal e quatro artigos específicos, com exemplos originais e ligação para a amostra. Rever as pautas por intenção de busca antes da publicação; não assumir volume conhecido.

Cada marca recebe seu contexto editorial. Não misturar culinária, fé e crochê em um único fluxo de artigos sem organização. Lançar apenas as seções que tenham conteúdo e oferta prontos. Configurar canonical, sitemap, metadados, autoria/revisão real, links internos e Search Console da propriedade autorizada. Remover noindex apenas do que estiver pronto; área privada e dados de compradores seguem fora do índice. Ranking não é garantido e não depende só de quantidade de posts.

## Instagram e carrosséis automáticos

Primeiro formato: um assunto do produto → roteiro curto → carrossel legível com identidade própria → legenda/CTA → fila de agendamento. Proposta inicial de três posts semanais, ajustável pela capacidade de revisão e pelos resultados. Gerar um lote e aprovar linha editorial/calendário; depois automatizar as repetições dentro desse escopo.

Publicação depende de conta profissional, integração oficial e permissões disponíveis no fluxo escolhido. Implementar estados de rascunho, pronto, agendado, publicado e falhou, com ID da plataforma, logs sem credenciais e prevenção de duplicatas. Se falhar, registrar e corrigir sem marcar como publicado. Os geradores locais atuais preparam arquivos; não existe publicação automática conectada hoje.

Conteúdo deve usar o material validado, com exemplos, demonstrações e convite para amostra. Não fabricar depoimentos ou alegar resultados pessoais. Medir interesse qualificado, visita, compra conciliada e uso; seguidores/curtidas isolados não validam a oferta.

## O que significa validado

**Editorial/técnico:** conteúdo revisado, arquivos íntegros e experiência funcionando. **Usabilidade:** pessoas do público conseguem executar as tarefas no contexto observado. **Comercial:** compradores reais, acesso entregue, reembolsos e custos conhecidos, margem acompanhada. **Resultado de aprendizagem/rotina:** exige observação específica e evidência proporcional à alegação. Nenhuma dessas dimensões substitui as outras.

## Primeiro pacote de trabalho

1. Redigir os 21 dias completos e fechar o roteiro do mini-site com os mesmos exercícios.
2. Integrar capa final e exportar edição completa, com revisão página a página.
3. Transformar o planner local em área de compradores com backend gerenciado.
4. Fazer piloto de uso, corrigir e preparar página/checkout/entrega ponta a ponta.

Datas dependem do volume final de conteúdo, testes humanos e contas/configurações externas. Este plano não provisionou hospedagem, publicou conteúdo, criou contas ou cobrou compradores.
