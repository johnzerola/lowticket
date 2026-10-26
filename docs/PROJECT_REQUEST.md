# INICIAR PROJETO BRANDOS — SISTEMA AUTÔNOMO DE MARCAS DIGITAIS

Quero iniciar o desenvolvimento do **BrandOS**, uma plataforma open source para administrar uma rede internacional de marcas digitais, páginas sem apresentador (páginas dark), blogs, criação de conteúdo com IA e venda de produtos digitais low ticket.

**Estou anexando o arquivo `BRANDOS_BRIEFING_MESTRE_PARA_OKI.md`, que contém o planejamento completo. Leia integralmente o documento e trate-o como a especificação principal deste projeto.**

Não tenho interesse em reconstruir ferramentas que já existem. Quero aproveitar repositórios, Skills, MCPs, APIs e aplicações open source, desenvolver apenas as integrações necessárias e adaptar tudo no Codex.

## 1. Objetivo principal

Criar uma operação onde agentes de IA possam:

- Pesquisar nichos e oportunidades comerciais no Brasil e internacionalmente.
- Analisar anúncios públicos, concorrentes, produtos, ofertas, tendências e reclamações de consumidores.
- Recomendar cinco nichos e micronichos com base em evidências.
- Após minha escolha, criar a identidade de uma nova marca digital.
- Preparar seus blogs, landing pages, produtos, calendário e integrações sociais.
- Produzir artigos SEO, carrosséis, Stories, vídeos narrados, vídeos 2D/3D e materiais educativos.
- Integrar meu sistema audiovisual existente com Hyperframe, EffectCraft, FilmCraft, Blender e CraftBridge.
- Agendar e publicar automaticamente por APIs autorizadas, após as verificações necessárias.
- Acompanhar resultados e identificar oportunidades de melhoria.
- Criar e-books, planners, checklists, diários e kits digitais para comercialização.
- Integrar plataformas de checkout, como Cakto, Hotmart ou Kiwify.
- Acompanhar visitas, cliques, vendas, reembolsos, CAC, ROI e ROAS.
- Futuramente, propor campanhas pagas limitadas e expandir para outros países.

O sistema deve operar por rotinas agendadas, com autonomia controlada e dashboard central.

## 2. Começar pela pesquisa de mercado

**Esta será a primeira fase. Não escolha o nicho por mim antes de realizar a pesquisa.**

Crie um módulo chamado `Niche & Offer Intelligence Lab`.

Analise Meta Ad Library, TikTok Creative Center, Google Ads Transparency Center, marketplaces de produtos digitais, Reclame Aqui, Google Trends e páginas públicas de concorrentes.

Pesquise oportunidades nos setores de maternidade, organização familiar, pets, educação, rotina infantil, relacionamentos saudáveis, devocionais, organização doméstica e outros problemas que possam ser resolvidos por produtos digitais acessíveis.

Investigue:

1. Quais produtos e ofertas estão sendo anunciados.
2. Quais anunciantes aparecem repetidamente.
3. Quais padrões de criativos e propostas comerciais são utilizados.
4. Há quanto tempo determinados anúncios estão ativos, quando esse dado estiver disponível.
5. Quais formatos de landing page e funis aparecem.
6. Quais produtos têm sinais verificáveis de demanda.
7. Quais problemas e insatisfações aparecem nas reclamações dos consumidores.
8. Quais oportunidades permanecem mal atendidas.
9. Quais produtos originais podemos desenvolver.
10. Quais mercados internacionais merecem testes posteriores.

**Não invente vendas de concorrentes.** Anúncios ativos, muitas reclamações e diferentes criativos não comprovam lucratividade. Classifique os achados como observações, inferências, hipóteses ou informações indisponíveis.

Entregue cinco recomendações contendo macronicho, nicho, micronicho, país, público, problema, proposta de produto, concorrentes, preços observados, riscos, diferencial e evidências.

Depois dessa apresentação, aguarde minha escolha para iniciar a marca.

## 3. Tecnologia e arquitetura

Priorize os componentes já avaliados:

**Gestão e agentes:** Paperclip como núcleo; OpenSquad para padrões de equipes; Ruflo apenas após testes que comprovem vantagem.

**Memória:** armazenamento inicial do projeto e PostgreSQL; avaliar OpenViking, Agent Memory, pgvector e RuVector posteriormente.

**Sites:** Astro para blogs portáteis e otimizados; ChatGPT Sites como alternativa experimental e ferramenta de prototipagem.

**Conteúdo:** Publishing Skills, Humanizer, Instagram Skills, TikTok Skills, YouTube Skills, Facebook Skills, Codex SEO e Diagram Design.

**Design e vídeo:** frontend-design, GSAP Skills, Lottie Motion Design, Remotion, ComfyUI quando o hardware permitir, e integração com meu sistema Hyperframe/CraftBridge.

**Publicação:** Postiz e APIs oficiais, quando houver autorização e compatibilidade.

**Métricas:** Umami, Search Console, Meta Marketing API, banco de dados central e dashboard próprio.

**Pagamentos:** Cakto inicialmente como candidata, com arquitetura preparada para outras plataformas.

**Visualização:** escritório 2D de agentes, preferencialmente reaproveitando Agent Virtual Office, alimentado por tarefas e eventos reais.

A especificação contém os links dos repositórios e das documentações oficiais.

## 4. Agentes e subagentes

Cada marca terá um gestor independente, mas poderá utilizar especialistas compartilhados:

- Pesquisador de mercado e concorrentes.
- Estrategista editorial.
- Redator.
- Especialista SEO.
- Designer.
- Diretor de motion graphics.
- Diretor de vídeo e operador de renderização.
- Revisor de fatos, segurança e direitos.
- Publicador.
- Analista de métricas.
- Criador de produtos digitais.
- Especialista em conversão e landing pages.

Os agentes devem comunicar-se por tarefas rastreáveis, delegar responsabilidades e utilizar memória pertinente à marca.

Podem criar subagentes temporários dentro de limites definidos e propor novos agentes permanentes, sujeitos à aprovação.

As melhorias de Skills, estratégias e código devem ser versionadas, avaliadas e testadas antes de entrar em produção.

Não permitir execução ilimitada, gastos inesperados ou alterações críticas sem autorização.

## 5. Criar uma marca e produzir conteúdo para 30 dias

Depois que eu escolher um nicho, desenvolva um processo chamado `Brand Factory`.

Ele deve preparar nome, identidade visual, posicionamento, proposta de valor, blog, landing page, link na bio, equipe de agentes, calendário de 30 dias e materiais iniciais.

As contas do Instagram, Facebook, TikTok e YouTube devem ser conectadas por processos legítimos e autorizados, respeitando verificações de titularidade e requisitos de cada plataforma.

Os agentes devem gerar pautas originais e produzir os diferentes formatos conforme a linguagem de cada canal.

Cada marca deve ter memória própria, identidade própria e métricas separadas.

A rotina diária precisa pesquisar novas oportunidades, produzir, revisar, publicar quando autorizado e acompanhar resultados.

Não publicar conteúdo irrelevante apenas para cumprir quantidade.

## 6. Produção audiovisual

Meu projeto audiovisual já foi desenvolvido parcialmente com Hyperframe, EffectCraft/FTFX, FilmCraft, Blender e CraftBridge.

Audite o que realmente funciona e desenvolva um adaptador de mídia com submissão de tarefas, acompanhamento de status e recuperação do arquivo final.

Os agentes precisam conseguir solicitar vídeos narrados, animações 2D, motion graphics, vídeos 3D, versões verticais e thumbnails.

A ferramenta deve selecionar o melhor motor conforme complexidade, disponibilidade, custo e qualidade.

Não considere a integração concluída apenas porque algum MCP respondeu. Exija renderização real e arquivo reproduzível.

## 7. E-books e produtos low ticket

Desenvolva uma `Ebook & Digital Product Factory`.

Ela deve receber oportunidades comerciais identificadas na pesquisa e preparar:

- Conceito e proposta de valor.
- Sumário e estrutura pedagógica.
- Pesquisa e fontes.
- Redação original.
- Revisão técnica quando pertinente.
- Identidade gráfica, capa e diagramas.
- PDF e EPUB.
- Materiais complementares, como checklists e planners.
- Amostras gratuitas.
- Landing page demonstrando o produto.
- Integração com o checkout autorizado.
- Métricas de compra, reembolso e satisfação.

Não produza material genérico apenas para aumentar o catálogo. Os produtos devem entregar valor real, com promessas verificáveis.

Conteúdos de saúde, desenvolvimento infantil ou outros assuntos sensíveis exigem revisão especializada quando apropriado.

## 8. Tracking e tráfego pago futuro

Quero desenvolver um acompanhamento semelhante, em conceito, à UTMify, sem copiar seu software proprietário.

Registrar origem dos visitantes, UTMs, campanha, conteúdo, cliques, eventos, compras, reembolsos e receita por marca.

Pesquise os projetos de rastreamento mencionados no briefing, incluindo soluções com Meta Marketing API, Conversions API, webhooks e dashboards open source.

Não atribua uma venda a uma campanha sem evidências adequadas.

Depois da fase orgânica, apresente uma análise para decidir se vale a pena testar anúncios.

Caso uma operação esteja devidamente autorizada e com produto validado, um orçamento hipotético inicial poderá ser de R$ 20 por dia, sujeito à aprovação prévia e a um limite total.

**Nunca inicie campanhas, aumente limites ou gaste dinheiro sem minha autorização.**

Calcule margem de contribuição, CAC, ROAS e retorno líquido levando em conta taxas, reembolsos e custos variáveis.

## 9. Mercado internacional

Prepare a arquitetura para múltiplos países, moedas e idiomas.

Os mercados candidatos incluem Brasil, Estados Unidos, México, outros países da América Latina, Espanha, Polônia, França e Alemanha.

Pesquise cada mercado separadamente antes de recomendar entrada. Não presuma baixa concorrência ou custo de anúncio reduzido.

Considere idioma nativo, hábitos de consumo, termos de busca, concorrência, poder de compra, custos, elegibilidade do checkout e obrigações de consumidor e privacidade.

Uma marca regional deve ter conteúdo culturalmente adaptado, não uma tradução automática de outra.

## 10. Desenvolvimento no computador pessoal

Quero começar sem contratar uma VPS.

Primeiro, verifique o ambiente local, hardware, memória, GPU, armazenamento, versão do Windows, Node.js, Python, Git e Codex.

Preserve os projetos existentes e não instale serviços pesados sem avaliar recursos.

Comece com uma marca e poucos agentes simultâneos. Só amplie após testes de estabilidade.

A arquitetura precisa permitir migração futura para uma VPS ou servidor dedicado.

## 11. Como desenvolver

Trabalhe por fases e com evidências reais.

**Fase 0:** pesquisa comercial, auditoria dos repositórios e diagnóstico local.

**Fase 1:** escolha do nicho e criação da primeira marca.

**Fase 2:** Paperclip, agentes e memória inicial.

**Fase 3:** blog Astro, SEO e landing page.

**Fase 4:** conteúdo e carrosséis para 30 dias.

**Fase 5:** Hyperframe, narração, motion graphics e vídeos.

**Fase 6:** publicação autorizada e métricas sociais.

**Fase 7:** e-book e materiais digitais.

**Fase 8:** checkout, tracking de conversões e dashboard.

**Fase 9:** avaliação comercial e possível teste pago autorizado.

**Fase 10:** escritório virtual, melhoria contínua e novas marcas.

**Fase 11:** internacionalização gradual.

**Fase 12:** migração de infraestrutura, se necessária.

Cada fase precisa de testes, resultados documentados, logs, limitações e critérios de aceitação.

## 12. O que fazer agora

**Comece imediatamente pela Fase 0.**

Leia o briefing completo, analise os repositórios e fontes oficiais, organize a arquitetura e execute a pesquisa de mercado que propus.

Sua primeira entrega deverá ser:

**A.** Auditoria técnica com projetos prontos, adaptações necessárias, licenças, custos e riscos.

**B.** Relatório de inteligência comercial com cinco oportunidades de nicho e micronicho, baseado em fontes verificáveis e comparações por país.

**C.** Recomendação de qual marca piloto merece começar primeiro, explicitando o grau de confiança.

**D.** Lista de ações para preparar o computador e o repositório sem prejudicar os projetos existentes.

**E.** Plano detalhado da primeira implementação funcional.

Após me apresentar as cinco oportunidades, solicite minha decisão sobre o nicho. Não crie contas comerciais, anúncios pagos ou ofertas reais antes das autorizações necessárias.

**O objetivo é construir uma operação reutilizável que produza marcas digitais de qualidade, aprenda com métricas e possa crescer de forma sustentável, sem depender de trabalho manual diário ou de promessas irreais de renda passiva.**