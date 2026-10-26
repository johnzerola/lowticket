# BRANDOS — BRIEFING MESTRE DE CONTINUIDADE PARA O OKI / WORK / CODEX

**Versão:** 1.0 — 21/10/2026. **Estado:** especificação e pesquisa preliminar; NÃO pressupor que ferramentas estejam instaladas, que existam contas conectadas ou que qualquer produto tenha vendas. **Objetivo imediato:** fazer pesquisa séria de mercado e criar uma prova de conceito local, com baixo custo e uma marca piloto. **Idioma do projeto:** português do Brasil; internacionalização planejada.

> **Instrução ao agente que receber esta mensagem:** trate este documento como a memória inicial completa do projeto. Leia tudo e incorpore como `docs/PROJECT_MASTER_PLAN.md` no repositório. Não me faça repetir o que já está definido. Não instale todos os projetos cegamente; audite, escolha, justifique, teste e implemente por fases. Realize o máximo possível em cada sessão e registre evidências, pendências, URLs, resultados e próximos passos. Não invente resultados de anúncios, vendas, acesso a serviços, permissões ou métricas. Os links são candidatos a inspecionar — não evidências de integração concluída.

## 1. VISÃO DO NEGÓCIO

Construir o **BrandOS**, uma plataforma de marcas editoriais sem apresentador fixo (páginas dark no sentido de conteúdo sem rosto, **não** perfis falsos), focada inicialmente em produtos digitais low ticket (e-books úteis, kits, planners, checklists, fichas, diários, ferramentas simples), com capacidade de operar blogs, Instagram, Facebook, TikTok, YouTube Shorts e Pinterest, inicialmente no Brasil, depois EUA, México, países hispânicos, Polônia, França, Alemanha e outros mercados **a validar**. O sistema pesquisa demanda, recomenda nichos, apresenta propostas, configura marcas, prepara e executa conteúdo, gera vídeos animados por renderizador próprio e acompanha métricas e vendas. Começar sem anúncios; só explorar pequenas campanhas pagas depois de confirmação de demanda, conversões e margem, com autorização e limites. Não prometer faturamento nem ROI.

**Meta estrutural:** uma instalação multi-tenant comportando ~7 marcas e ~10 sites, começando com UMA marca piloto e no máximo 1-2 tarefas de IA simultâneas. Cada marca tem identidade editorial, design system, perfil de público, idioma, região, domínios e contas autorizadas, regras, memória segregada, métricas, produtos, calendário, orçamento e responsável. Especialistas podem ser compartilhados sem misturar dados privados.

**Ambiente inicial:** computador pessoal Windows, sem gasto novo com VPS. Verificar hardware, GPU, espaço, suporte e atualizações do Windows, Codex, Node.js, Python e Git. Ao suspender/desligar o computador, execução local pausa; sites estáticos hospedados externamente permanecem no ar. VPS futura somente quando comprovar necessidade. Um estúdio audiovisual separado, já trabalhado pelo usuário, usa **Hyperframe, EffectCraft/FTFX, FilmCraft, Blender** e ponte **CraftBridge**; seu funcionamento autónomo API/CLI/MCP deve ser auditado, não presumido. Preferência por open source e custos fixos baixos; aceitar opção paga somente com justificativa, consentimento e teto financeiro.

## 2. MISSÃO INICIAL — INTELIGÊNCIA COMERCIAL ANTES DE ESCOLHER NICHO

O PRIMEIRO produto do software será um **Niche & Offer Intelligence Lab**. Não escolher nicho definitivo, e-book ou nome da página sem pesquisa e aprovação. Não começar abrindo dezenas de contas ou produzindo 30 artigos. Pesquisar nichos de forma estruturada e retornar **CINCO oportunidades ranqueadas** com fontes e incertezas.

Pesquisar em português e em idiomas nativos pertinentes: maternidade, gestação/organização familiar (sem conselhos clínicos sem revisão), cuidado com bebês, educação e rotina familiar, pets/filhotes, relacionamento saudável, comunicação entre casais, devocionais originais, espiritualidade, organização doméstica, planejamento financeiro doméstico e materiais educativos. Considerar subnichos e microproblemas, não apenas nichos genéricos. Públicos adultos, inclusive cuidadores e pessoas mais velhas; jamais explorar vulnerabilidades médicas, emocionais ou financeiras. Expandir a geografia somente mediante dados locais — não presumir Polônia, França ou Alemanha menos competitivas.

### 2.1 Fontes obrigatórias e método

1. **Meta Ad Library (concorrentes):** https://www.facebook.com/ads/library/ . Buscar por PAÍS, categoria, anunciante, palavras e sinônimos na língua nativa. Exemplo de termos de pesquisa editoriais: `planner gestante`, `organização enxoval`, `filhote apartamento`, `adestramento positivo`, `diário devocional casais`, `perguntas para casais`, `rotina visual`, `checklist casa`. Para mercados internacionais: traduzir semanticamente e pesquisar expressões reais. Registrar URL/ID de anúncio, página, anúncio, criativo, data inicial observável, variações, destinos, promessas e padrões. **NÃO inferir vendas, gasto, conversão, CAC, ROAS ou lucro de anúncios comerciais comuns**: esses dados não são públicos. Duração, quantidade de variantes e reedições são SINAIS FRACOS, não prova. Não contornar login, bloqueios ou termos de plataformas.
2. **Meta Ad Library API oficial:** https://www.facebook.com/ads/library/api/ . Verificar elegibilidade, cobertura e dados disponíveis: informações extras de gasto/impressões são limitadas a categorias especiais e/ou anúncios veiculados na UE/Reino Unido; não prometer API comercial irrestrita.
3. **TikTok Creative Center Top Ads:** https://ads.tiktok.com/business/creativecenter/ — pesquisar por região, indústria, objetivo e criativo. Algumas informações são selecionadas e sujeitas a autorização dos anunciantes; dados não representam todas as campanhas.
4. **Google Ads Transparency Center:** https://adstransparency.google.com/ — comparar anunciante, site e criativos. Sem números privados de vendas de terceiros.
5. **Marketplaces de produtos digitais:** https://hotmart.com/pt-br/marketplace , https://kiwify.com.br/ , https://www.cakto.com.br/ . Para Kiwify, analisar o marketplace de afiliados quando disponível; a documentação pública do ranking informa relação com faturamento recente, reembolso e chargebacks e requisito de R$5 mil acumulados para exposição pública, entre outros. Interpretar a inclusão/ranking como sinal, não divulgação exata do faturamento. Para Hotmart, ler avaliações e apresentação sem inventar números. Confirmar se Cakto oferece catálogo público pesquisável antes de supor que sim. Listar preços verificáveis, posicionamento, promessa, bônus, conteúdo e transparência da oferta.
6. **Reclame Aqui:** https://www.reclameaqui.com.br/ . Investigar reclamações publicamente acessíveis de produtos, vendedores ou plataformas; classificar problemas recorrentes (produto genérico, não entrega, promessas, reembolso, cobrança, suporte). Reclamações mostram dores e riscos; **volume absoluto não prova número de vendas**; procurar denominadores verificáveis e reputação, evitar confundir crítica à plataforma com crítica a cada curso hospedado.
7. **Google Trends:** https://trends.google.com/trends/ , **Google Search Console** (apenas nossas propriedades autorizadas), buscas públicas, autocomplete quando permitido, Reddit público, YouTube público, marketplaces, Pinterest Trends quando disponível. Não prometer volumes de busca precisos se a fonte não fornecer; registrar data/localização. Ferramentas como OpenSEO/DataForSEO são opcionais e podem custar.
8. **Landing pages públicas dos concorrentes:** inspecionar páginas de venda, recursos, preço, público, diferenciais, checkout e política de reembolso, sem copiar conteúdo protegido ou coletar dados pessoais.
9. **Contexto regulatório e moeda:** estudar elegibilidade local de checkout, VAT/IVA, regras de consumidor, LGPD/GDPR, localização cultural, autorizações de anúncios e obrigações do titular.

### 2.2 Repositórios candidatos ao Ads Intelligence Lab

**Para pesquisa/experimentos, auditar qualidade, licença, API, custo e conformidade:**
- https://github.com/Hiberius/competitor-ad-intelligence — Skill MIT para pontuar padrões observáveis (longevidade/variantes/localidades etc). A própria pontuação é HIPÓTESE e NÃO comprova performance.
- https://github.com/thenavidm/facebook-ad-library-mcp-cli — MCP/CLI comunitário de Meta Ad Library; verificar backend, limites, dependências e termos antes de usar.
- https://github.com/kalilfagundes/meta-ads-competitor-tracker — histórico self-hosted por coleta; usa automação/scraping e Docker, exige revisão de termos, segurança, direitos de mídia e estabilidade. NÃO depender na primeira fase.
- https://github.com/gntrs/swipefile — biblioteca visual de criativos/concorrentes; conferir funcionalidades reais e dependências.
- https://github.com/mdaywick/meta-ads-analyzer — leitura de **nossa própria conta Meta Ads autorizada**, não dados privados dos concorrentes; requer token e infraestrutura, avaliar ao iniciar anúncios.
- https://github.com/Synero/meta-ads-analyzer — Skill/CLI de leitura de conta própria; candidato mais leve para testar com dados autorizados.
- https://github.com/facebook/facebook-python-business-sdk — SDK oficial Meta Marketing API para nossa conta e eventos de conversão.
- https://github.com/fly0pants/awesome-ad-intelligence — diretório de pesquisa, não motor pronto.

**Regra anti-falsificação:** cada relatório distingue `observado`, `inferência`, `hipótese` e `indisponível`. Não usar extensões ou coletores para burlar proteção, limites, privacidade ou termos da plataforma. Detectores de pixel/tech-stack de sites podem revelar tecnologias adotadas, NÃO volume de vendas.

### 2.3 Entrega da pesquisa

Devolver `market_research/2026-.../`: fontes linkadas e datadas, matriz de concorrentes e ofertas, ad swipe file com metadados/resumo original (não repostar criativos), evidências por país, dúvidas e sinais negativos, opções de produtos úteis e lacunas não atendidas.

Gerar **ranking de 5** com: macronicho, nicho, micronicho, problema específico, país/idioma, pessoa adulta atendida, concorrentes/URLs, faixa de preço **observada**, tipos de anúncio, demanda orgânica, riscos, diferenciação possível, complexidade de produção, tipo de produto e justificativa. Propor método de score 0–100 (pesos explícitos, pontuação com confiança separada); não vender escore como verdade do mercado. Mostrar 1 hipótese favorita + 4 alternativas e AGUARDAR minha escolha antes de fixar a marca.

## 3. FÁBRICA DE MARCAS — BRAND FACTORY

Após escolher um micronicho, criar `brand.yaml`: país, idioma, nome provisório, posicionamento, referências, persona adulta, dores e interesses, proposta de valor, políticas, termos proibidos, voz, fontes aprovadas, orçamento, site, contas, calendário, objetivos, eventos de conversão, canais.

Fluxo: pesquisar disponibilidade de nome/domínio/identidade -> apresentar 3 nomes e conceitos -> selecionar -> construir logo e brandbook simples (tokens de cores, tipografia licenciada, templates, iconografia) -> site/blog/landing page -> kit de links da bio -> configurar gestor de marca e especialistas compartilhados -> preparar 30 dias de pauta e posts adaptados -> conectar contas reais criadas/autorizadas por titular elegível. NÃO criar perfis falsos; não assumir que a IA pode fazer cadastro, autenticação, captcha ou obter aprovação da plataforma automaticamente. Manual humano para etapas de titularidade, OAuth, consentimentos e verificação.

Cada marca terá agente gestor com nome, personalidade operacional, orçamento, memória, metas, papéis subordinados, calendário, informações de acesso mínimas; agente designer e redator são compartilhados. Atividades ficam registradas por `brand_id`.

## 4. ORGANIZAÇÃO MULTIAGENTE — AUTONOMIA GOVERNADA

**Paperclip** https://github.com/paperclipai/paperclip como centro de hierarquia, tarefas, rotinas, auditoria, orçamento, aprovação, estado e execução, após teste de instalação local. **OpenSquad** https://github.com/renatoasse/opensquad como fonte de padrões de equipes e Skills; NÃO criar outro orquestrador principal. **Ruflo** https://github.com/ruvnet/ruflo somente em laboratório isolado para tarefas complexas/subagentes caso prove ganhos; não instalar por padrão. **LangGraph** https://github.com/langchain-ai/langgraph opcional para fluxos persistentes complexos. **Node-RED** https://github.com/node-red/node-red opcional para horários e integrações; evitar duplicar schedulers.

Cargos: Diretor da operação, gestor da marca, pesquisador de mercado, analista de concorrentes, editor estrategista, redator, SEO, designer de carrosséis, motion designer, diretor de vídeo, operador CraftBridge, fact checker, auditor editorial, responsável pelas publicações, analista de tráfego, analista de conversões, gerente de produtos, autor de e-book, designer editorial, localizador de idiomas, técnico de infraestrutura.

Agentes conversam via mensagens vinculadas a tarefas com `task_id`, `brand_id`, `parent_task`, dependências, deadline, arquivo produzido, status e justificativa. Não criar bate-papo infinito. Subagentes temporários com limites de quantidade, custo e TTL; novos permanentes exigem proposta com necessidade/economia, teste e aprovação humana. Mudanças de código e Skills só por branch + testes + revisão, com rollback. Permissões por papel, armazenamento de segredos separado, logs, tarefas idempotentes.

**Memória:** começar com Paperclip + PostgreSQL/arquivos e banco por marca; depois comparar https://github.com/volcengine/OpenViking , https://github.com/Threesided-Studios/Agent-Memory , https://github.com/pgvector/pgvector e https://github.com/ruvnet/ruvector . Escolher UMA estratégia de memória avançada após benchmark; não instalar 4 memórias concorrentes. Registrar fontes, resultados experimentais e validade temporal; aprendizado de agentes significa feedback e atualização de memória/Skills com teste, não pesos de modelo autoajustados.

**Escritório 2D:** https://github.com/KbWen/agent-virtual-office ; alternativa https://github.com/harishkotra/agent-office ; visual oficial OpenSquad pode ser examinado. Status de personagens deve derivar de **tarefas e eventos reais** (trabalhando, bloqueado, concluído, aguardando), nunca fingir trabalho. 3D opcional muito depois.

## 5. CONTEÚDO ORGÂNICO — 30 DIAS POR MARCA

Calendário rolante de 30 dias com bancos separados de: pilares editoriais, artigos de blog, carrosséis, Reels, Shorts, TikTok, Stories, Facebook/Pinterest, CTA, link de destino, experimentos de gancho, fontes, metas e orçamento. Não obrigar 30 posts se não houver qualidade: escolher cadência sustentável. Plano preliminar para cada marca: 4 pilares x 7–8 ideias = 28–32 pautas; converter as melhores em formatos específicos. A IA apresenta planejamento inicial, aprova-se a política e só depois conteúdos seguros seguem publicação automatizada. Materiais sensíveis exigem revisão humana/especializada.

Ciclo diário: buscar métricas maduras, checar conectores e orçamento, monitorar tendências/fontes, pesquisar pautas, gerar conteúdo original e fact-check, verificar direitos/duplicidade, renderizar, revisar arte, criar metadados/UTMs, publicar por API autorizada, registrar IDs e erros, coletar métricas ao longo de dias, analisar hipóteses semanais. Status `idea->research->brief->draft->qa->approved->queued->publishing->published->metrics_pending->reviewed` com `failed/retry/human_review`.

**Skills confirmadas como candidatas:**
- https://github.com/sergebulaev/instagram-skills — 9 Skills: caption writer, carousel planner, hook extractor, hashtag strategist, humanizer, content planner, repurposer, profile optimizer, audience insights. Alguns fluxos usam Apify/Publora/Pixfaro e não são totalmente grátis. Adaptar sem assumir que a Skill gera mídia ou publica sozinha.
- https://github.com/sergebulaev/tiktok-skills ; https://github.com/sergebulaev/youtube-skills ; https://github.com/sergebulaev/facebook-skills — adaptar conteúdo nativo por plataforma.
- https://github.com/AutomateLab-tech/publishing-skills — pesquisa de tópicos, calendário, SEO writer, figuras.
- https://github.com/blader/humanizer — melhorar clareza/naturalidade, não para esconder autoria nem substituir fatos.
- https://github.com/imustitanveer/codex-seo ; https://github.com/every-app/open-seo — auditoria/SEO, este último depende de dados externos possivelmente pagos.
- https://github.com/cathrynlavery/diagram-design — diagramas SVG/HTML para artigos, carrosséis, e-books e vídeos.
- https://github.com/greensock/gsap-skills ; https://github.com/LottieFiles/motion-design-skill — direção de animação e motion.
- https://github.com/remotion-dev/skills — boas práticas de vídeo (ver licença do motor de renderização).
- https://github.com/anthropics/skills/tree/main/skills/frontend-design — site, landing page e dashboard; verificar modo de instalação no Codex.
- https://github.com/obra/superpowers — disciplina de desenvolvimento, teste, planejamento e revisão, não marketing em si.
- https://github.com/K-Dense-AI/scientific-agent-skills — selecionar APENAS Skills de pesquisa e evidências úteis; não substituir revisão de profissionais.
- https://github.com/yenanjing/awesome-harness-engineering — REFERÊNCIA de repositórios e padrões, não motor executável.

**Skills internas a desenvolver:** `brand-factory`, `niche-research`, `offer-analysis`, `ads-library-research`, `marketplace-research`, `complaint-patterns`, `competitor-creative-analysis`, `evidence-scoring`, `editorial-director`, `blog-topic-research`, `seo-blog-writer`, `sources-fact-check`, `carousel-storyboard`, `carousel-render`, `video-brief`, `hyperframe-render-adapter`, `voiceover-director`, `publish-router`, `content-qa`, `tracking-audit`, `analytics-analyst`, `growth-experiments`, `ebook-architect`, `ebook-writer`, `ebook-layout`, `ebook-qa`, `landing-page-conversion`, `product-catalog`, `localized-market-research`, `agent-evaluation`, `agent-recruitment-proposal`.

**Marketing sem manipulação:** usar conteúdo original; analisar estruturas de criativos sem copiar, não fazer testemunhos inventados, FOMO enganoso, promessas de cura, manipulação emocional ou falsa escassez. Não coletar dados de menores para segmentação.

## 6. FÁBRICA VISUAL E VIDEOS — MEDIA PRODUCTION ADAPTER

`creative_brief.json`: `brand_id`, `language`, `platform`, `duration`, `aspect_ratio`, `scene_list`, `hook`, `narration_script`, `style_tokens`, `assets_provenance`, `template_id`, `preferred_engine`, `deadline`, `output_formats`. Escolher motor por capacidade e custo.

**Carrosséis:** Instagram Skills gera storyboard -> React/SVG HTML + Diagram Design/Penpot tokens -> Playwright/Sharp export PNG por slide -> verificação ortografia, tamanho, corte, contraste e CTAs -> publicar. Link: https://github.com/penpot/penpot (MCP opcional). Criar templates únicos por marca, não slides clonados de terceiros.

**Motion 2D:** https://github.com/remotion-dev/remotion (ver termos/licença comercial), https://github.com/remotion-dev/skills , GSAP e Lottie Motion Skill. Renderizar vídeos com títulos, gráficos, imagens originais e narração. Preferir renders leves para cadência diária.

**Hyperframe / CraftBridge:** inventariar interfaces já disponíveis: `submit_job`, `job_status`, `result_download`, `webhook` ou CLI, garantir filas/pastas/logs/timeouts. Não presumir que MCP em uma conversa significa API autônoma. Usar Hyperframe para animação 2D/3D mais avançada, filmcraft/effectcraft/blender conforme trabalho; exportar MP4 e thumbnail em 9:16 (redes), e variações 1:1/16:9 quando necessário. Implementar idempotência, capacidade limitada e substituição por template simples se o motor estiver indisponível, com revisão.

**Imagens locais:** https://github.com/Comfy-Org/ComfyUI se houver GPU/VRAM viáveis; comparar https://github.com/wide-trace/open-higgsfield (a interface é gratuita, execução dos 38 modelos pode exigir API paga). Não confiar em afirmações de geração gratuita. Fooocus apenas alternativa a avaliar. TTS local como Piper https://github.com/rhasspy/piper (validar repositório vigente/licenças/vozes), Coqui TTS ou alternativas em manutenção; áudio produzido com voz licenciada, sem imitar pessoas sem consentimento. Revisar pronúncia pt-BR/es-ES/en-US. FFmpeg https://github.com/FFmpeg/FFmpeg para áudio, legendas, transcodificação, thumbnails e verificação de arquivos.

**Publicação:** https://github.com/gitroomhq/postiz-app + https://github.com/gitroomhq/postiz-agent ou APIs oficiais, com autenticação legítima por conta. Postiz pode exigir PostgreSQL/Redis/Temporal e carga considerável; fase posterior. Não inferir que toda plataforma aceita qualquer tipo de post via API. Distinguir `draft`, `scheduled`, `published` e falhas; nunca declarar sucesso antes da API confirmar.

## 7. BLOGS, SITES, FUNIS E E-BOOKS

**Sites:** https://github.com/withastro/astro (MIT) como base de produção portátil: conteúdo original em Markdown/MDX, URLs estáveis, metadata, canonical, schema.org aplicável, imagem otimizada, sitemap, robots, links internos, newsletter/lead magnet quando legalmente aplicável, landing page e páginas de oferta, rodando em plano gratuito compatível (por exemplo Cloudflare Pages sujeito a cotas). **ChatGPT Sites:** testar como alternativa para criar blogs, ferramentas e protótipos, porém NÃO depender para volume industrial antes de provar API programática de atualização, sitemap, indexação, exportação e limites; não é open source. Sem spam de SEO: a política Google proíbe publicação em escala sem valor.

**Fábrica de e-books e kits:** demanda validada -> produto específico -> promessa verificável -> sumário original -> fontes citadas -> texto pedagógico claro -> revisão factual/especializada quando necessário -> capa e gráficos próprios/licenciados -> PDF acessível e EPUB -> QA em mobile/desktop -> amostra gratuita -> landing page com demonstrações e informações reais -> checkout via plataforma autorizada -> entrega via checkout -> suporte/reembolsos -> métricas de satisfação. Ferramentas: https://github.com/jgm/pandoc , https://github.com/Kozea/WeasyPrint , Astro, SVG, gerador de imagens autorizado. Produto ideal resolve problema concreto, preferir kits/planners/checklists + explicação a PDF genérico. Produtos iniciais são HIPÓTESES: Kit Primeiros 30 Dias com Filhote; Kit Organização do Primeiro Ano; Diário Devocional Original para Casais; Perguntas para Comunicação Respeitosa; Rotina Visual Personalizável para Responsáveis. Não dar conselhos clínicos sem profissionais.

**Checkout:** preferir plataforma que gerencie pagamento e entrega: https://www.cakto.com.br/developers (API/webhooks/MCP), https://developers.hotmart.com/docs/pt-BR/ (API/webhooks), https://ajuda.kiwify.com.br/pt-br/article/como-funcionam-os-webhooks-2ydtgl/ . Criar abstração `PaymentProvider`, consumir `purchase_approved`, `refund`, `chargeback` etc. Confirmar webhooks autenticados, assinatura, idempotência, reconciliar com dados reais, não coletar dados de cartão no próprio sistema. Plataforma reduz tarefas técnicas, NÃO elimina deveres do vendedor, direitos de consumidores, impostos, elegibilidade e suporte. Contas financeiras e anúncios somente por responsável legal elegível, respeitando idade e políticas; nunca ensinar a contornar verificações.

## 8. UTMIFY-LIKE TRACKING, CRM E DASHBOARD

A ferramenta mencionada ao longo do projeto é provavelmente **UTMify** https://www.utmify.com.br/ , que faz atribuição de campanhas e vendas; queremos alternativa interna gradual sem copiar software proprietário.

**Mensuração inicial:** https://github.com/umami-software/umami para tráfego/eventos; GA4 + Google Search Console para nossos sites autorizados; https://github.com/metabase/metabase opcional para BI; CRM https://github.com/twentyhq/twenty somente quando houver leads e clientes suficientes.

**Candidatos para fase paga:** https://github.com/gustavokrob/krob-tracking-stack (server-side tracking Meta/GA4/Google e webhooks Hotmart/Kiwify, **ver licença** e revisar declarações de rastreio e conformidade; não presume suporte Cakto), https://github.com/facebook/facebook-python-business-sdk (Marketing API/Conversions API oficial), https://github.com/mdaywick/meta-ads-analyzer (nossa conta Ads, leitura), https://github.com/Synero/meta-ads-analyzer . Também considerar PostHog ou Matomo conforme necessidade, evitando vários trackers simultâneos.

Modelo de dados: `brand`, `market`, `source`, `competitor`, `ad_observation`, `offer`, `product`, `site`, `content`, `publication`, `creative`, `campaign`, `click_event`, `consent_event`, `lead`, `checkout_session`, `payment`, `refund`, `agent`, `task`, `tool_call`, `cost`, `experiment`, `learning`, `approval`. Chaves `brand_id`, `market_id`, `content_id`, `campaign_id`, `utm_source`, `utm_medium`, `utm_campaign`, `utm_content`, `click_id`, `purchase_id`, `amount`, `currency`, `occurred_at`. Não registrar PII desnecessária. Sem origem conhecida, marcar atribuição como DESCONHECIDA, nunca estimar como fato.

Dashboard por marca/país: alcance por rede onde autorizado, visitantes e origem, impressões/cliques Google, artigos indexados quando confirmado, CTR, visitas à oferta, checkout iniciado, vendas aprovadas, reembolsos, receita bruta/líquida estimada, taxa conversão, AOV, CAC, ROAS, ROI/resultado líquido (com modelo contábil explicitado), produção, custo de ferramentas, pendências/erros, aprendizados, versões de criativos. Painel de tarefas ao lado do escritório 2D com status REAL de agentes. Alertas de webhook falho, post não publicado, custo acima do teto, contas desconectadas, CTR anormal.

**ROI/CAC/ROAS:** ticket baixo + taxas fixas podem inviabilizar paid ads. Não ampliar gastos somente por cliques, views ou curtidas; medir margem de contribuição real = receita líquida da venda menos taxa checkout, custos variáveis, reembolsos/chargebacks e CAC, com impostos conforme modelo. ROAS = receita atribuída/custo anúncios; ROI calculado sobre retorno líquido e investimento, nunca misturar. Guardar relatórios por janela, timezone e moeda.

## 9. TESTE ORGÂNICO DE 30 DIAS E DECISÃO DE ANÚNCIOS

**Dias 1–7:** marca piloto aprovada, site funcional, produto provisório/lead magnet testável, contas autorizadas, pixels/eventos e baseline, templates, conteúdo inicial com QA.

**Dias 8–15:** publicação orgânica conforme calendário, coleta de sinais, correção de problemas técnicos, pequenos testes de títulos, ganchos e CTA; não confundir engajamento com intenção de compra.

**Dias 16–23:** introduzir/validar material gratuito e página de produto, se houver autorização e elegibilidade para vender, testes de landing page; registro de cliques e interesse; avaliação de qualidade e feedback.

**Dias 24–30:** relatório de métricas, custos, problemas, evidência de demanda, taxa de clique e conversão, dados suficientes ou insuficientes, decisão `continuar`, `iterar`, `pausar` ou `novo teste`. 30 dias NÃO garantem SEO nem volume estatístico para decidir lucratividade. Definir limiares de decisão antes do teste e registrar incerteza. Só considerar teste de Meta Ads quando houver produto real, checkout autorizado e mensuração íntegra. Exemplo de teto proposto R$20/dia sujeito a autorização prévia e orçamento total; **nunca iniciar anúncios autonomamente**.

**Meta Ads própria:** Ads Manager e Marketing API são para contas controladas por nós, não concorrentes. Quando autorizado, agente sugere criativos, segmentações permitidas, orçamento e hipóteses, operador aprova, campanha de teste, leitura por API, análise CPA/ROAS/margem. Sem execução de gasto não aprovado. Evitar atributos sensíveis e políticas restritivas de saúde/finanças etc.

## 10. INTERNACIONALIZAÇÃO: MUNDO TODO, PASSO A PASSO

Primeiro Brasil e um nicho. Criar matriz de possíveis países (EUA, México, Colômbia, Chile, Peru, Espanha, Polônia, França, Alemanha etc.) baseada em pesquisa real e não em impressões. Para cada: tamanho do público, idioma, preço local, facilidade de pagamento, marketplace, demanda de busca, incidência de anúncios e concorrência, custos criativos/tradução, expectativa de suporte, direitos de consumidor, VAT/GDPR/LGPD, legislação de saúde/educação e elegibilidade de conta/plataforma. Escolher 1 país externo piloto após validação do modelo Brasil. Não traduzir literalmente: localizar exemplos culturais, pesquisa, criativos, idioma, moeda, checkout e SEO/hreflang. Avaliar fornecedores merchant-of-record para obrigações comerciais específicas, sem presumir que resolvam todos os impostos. Não afirmar que determinada região tem CPM menor sem dados de campanha e da temporada.

## 11. SEGURANÇA, CONFORMIDADE E QA

- Nenhum processo ignora confirmação de políticas, login, titularidade, idade mínima ou verificação de plataformas; nunca contornar CAPTCHA/banimentos, scrapers invasivos ou bloqueios.
- Nunca replicar anúncios, vídeos, fotos, e-books protegidos apenas trocando palavras; criar trabalhos originais e registrar fontes/licenças.
- Não vender aconselhamento individual de saúde, infertilidade, condições médicas, saúde mental ou desenvolvimento infantil gerado automaticamente como se fosse profissional. Informações educacionais gerais revisadas por especialista quando necessárias. Não direcionar campanhas a vulnerabilidades sensíveis.
- Conversas e conteúdo de usuários devem respeitar privacidade; WhatsApp/Direct só pelas interfaces autorizadas, com consentimento, sem disparos em massa ou respostas clínicas automáticas.
- Controle de custos, snapshots de configurações, alertas, backups e testes de restauração; segredos fora do Git, armazenamento seguro, princípio de menor privilégio, auditoria de dependências e versões fixadas.
- Apps que exponham dados para venda e lucro ficam em ambientes separados do teste de Skills/repositórios comunitários, sem credenciais reais.
- Revisão humana para criação de marcas/perfis, anúncios pagos, publicação de conteúdo sensível, preços/ofertas/reembolsos, acesso a dados e alterações de código de produção.

## 12. CATÁLOGO CONSOLIDADO DE REFERÊNCIAS EXISTENTES

**Core e agents**:
- Paperclip https://github.com/paperclipai/paperclip
- OpenSquad https://github.com/renatoasse/opensquad
- Ruflo https://github.com/ruvnet/ruflo
- LangGraph https://github.com/langchain-ai/langgraph
- Activepieces https://github.com/activepieces/activepieces
- Node-RED https://github.com/node-red/node-red
- Agent Virtual Office https://github.com/KbWen/agent-virtual-office
- AgentOffice https://github.com/harishkotra/agent-office
- OpenViking https://github.com/volcengine/OpenViking
- Agent Memory https://github.com/Threesided-Studios/Agent-Memory
- pgvector https://github.com/pgvector/pgvector
- RuVector https://github.com/ruvnet/ruvector

**SEO/blogs/research**:
- Astro https://github.com/withastro/astro
- Publishing Skills https://github.com/AutomateLab-tech/publishing-skills
- Humanizer https://github.com/blader/humanizer
- Codex SEO https://github.com/imustitanveer/codex-seo
- OpenSEO https://github.com/every-app/open-seo
- Contentbit https://github.com/agonist/contentbit
- Unlighthouse https://github.com/harlan-zw/unlighthouse
- changedetection.io https://github.com/dgtlmoon/changedetection.io
- Scientific Skills https://github.com/K-Dense-AI/scientific-agent-skills

**Redes, criação e ferramentas visuais**:
- Instagram Skills https://github.com/sergebulaev/instagram-skills
- TikTok Skills https://github.com/sergebulaev/tiktok-skills
- YouTube Skills https://github.com/sergebulaev/youtube-skills
- Facebook Skills https://github.com/sergebulaev/facebook-skills
- Postiz https://github.com/gitroomhq/postiz-app
- Postiz Agent https://github.com/gitroomhq/postiz-agent
- Remotion https://github.com/remotion-dev/remotion
- Remotion Skills https://github.com/remotion-dev/skills
- ComfyUI https://github.com/Comfy-Org/ComfyUI
- OpenHiggsfield https://github.com/wide-trace/open-higgsfield
- Diagram Design https://github.com/cathrynlavery/diagram-design
- GSAP Skills https://github.com/greensock/gsap-skills
- LottieFiles Motion https://github.com/LottieFiles/motion-design-skill
- Penpot https://github.com/penpot/penpot
- Playwright MCP https://github.com/microsoft/playwright-mcp
- Browser Use https://github.com/browser-use/browser-use
- Superpowers https://github.com/obra/superpowers
- Frontend Design https://github.com/anthropics/skills/tree/main/skills/frontend-design
- Awesome Harness Engineering https://github.com/yenanjing/awesome-harness-engineering

**Métricas e vendas**:
- Umami https://github.com/umami-software/umami
- Metabase https://github.com/metabase/metabase
- Twenty CRM https://github.com/twentyhq/twenty
- Uptime Kuma https://github.com/louislam/uptime-kuma
- LinkStack https://github.com/LinkStackOrg/LinkStack
- Meta Business SDK https://github.com/facebook/facebook-python-business-sdk
- Meta Ads Analyzer (própria) https://github.com/mdaywick/meta-ads-analyzer
- Cakto API https://www.cakto.com.br/developers
- Hotmart Developers https://developers.hotmart.com/docs/pt-BR/
- Kiwify webhooks https://ajuda.kiwify.com.br/pt-br/article/como-funcionam-os-webhooks-2ydtgl/
- UTMify referência comercial https://www.utmify.com.br/

**Opcionais e referências apenas**:
- Vee https://github.com/Virlo-AI/vee — depende de APIs comerciais e adoção limitada; estudar padrões, não tratar como solução completa.
- Meta Ads Competitor Tracker https://github.com/kalilfagundes/meta-ads-competitor-tracker — auditar coleta e custos.
- Competitor Ad Intelligence https://github.com/Hiberius/competitor-ad-intelligence — pontua sinais públicos.
- Facebook Ad Library MCP/CLI https://github.com/thenavidm/facebook-ad-library-mcp-cli — candidato sob auditoria.
- Swipefile https://github.com/gntrs/swipefile — candidato à biblioteca de criativos.
- PanDoc https://github.com/jgm/pandoc ; WeasyPrint https://github.com/Kozea/WeasyPrint
- FFmpeg https://github.com/FFmpeg/FFmpeg (confirmar capitalização/redirecionamento oficial antes de instalar)
- GitHub MCP https://github.com/github/github-mcp-server
- MCP servers de referência https://github.com/modelcontextprotocol/servers

**Importante:** não tentar instalar nomes de screenshots sem link e conteúdo reais: `automation-master`, `research-agent`, `content-writer`, `design-automation`, `overclock-mkt`, `sydra`, `caveman` podem ser materiais privados, imprecisos ou apenas diretórios. Criar nossas Skills próprias se necessário. `CLAUDE.md`/`AGENTS.md` são instruções do projeto, não banco de memória empresarial.

## 13. ROTEIRO DE DESENVOLVIMENTO — FASES E CRITÉRIOS DE ACEITAÇÃO

**Fase 0 — Diagnóstico e pesquisa:** ler este briefing, inventariar PC e projetos já existentes, auditar dependências/licenças/segredos/versões, organizar repo, fazer pesquisa multi-fonte e entregar cinco nichos com matriz de evidências. Não criar contas nem gastar dinheiro. **Aceite:** relatório reprodutível, fontes e limitações, 5 recomendações.

**Fase 1 — Escolha e marca piloto:** escolher micronicho e país, criar nome/visual/brandbook/brand.yaml, configurar Paperclip local, equipe mínimo gestor-pesquisador-redator-revisor, criar backlog de 30 dias. **Aceite:** 1 marca configurada, rotinas simuladas, logs, aprovações.

**Fase 2 — Blog/site:** gerar Astro com conteúdo original, sitemap/SEO, hospedar teste estático, integrar GA4/GSC/Umami conforme autorizado, criar ferramenta ou lead magnet simples. **Aceite:** 1 artigo público e 1 landing page auditados (ou ambiente preview se não autorizados).

**Fase 3 — Fábrica editorial:** ativar Skills Instagram e redação, criação de 1 carrossel completo, 1 roteiro e calendário 30 dias em rascunhos. **Aceite:** arquivos finais originais e QA passando.

**Fase 4 — Vídeo:** verificar Hyperframe/CraftBridge; executar `submit/status/result` e renderizar 1 short animado com locução, legendas e thumbnail, ou documentar bloqueio real e usar fallback. **Aceite:** vídeo reproduzível + logs.

**Fase 5 — Publicação multicanal:** conectar **uma** conta legítima Instagram/Facebook/TikTok/YouTube conforme permissões reais; testar publicar sem duplicação e coletar ID. **Aceite:** post confirmado ou restrição documentada.

**Fase 6 — Pesquisa e experimentação:** executar conteúdo por até 30 dias respeitando quality gate, acompanhar métricas e aprendizado, comparar canais; nenhum agente decide ROI sem dados. **Aceite:** relatório com hipótese, dados, incertezas e decisão.

**Fase 7 — Fábrica de produtos:** gerar e-book/kit original para demanda mais promissora; QA, protótipo de página de vendas e oferta; checkout apenas após cadastro elegível e autorização. **Aceite:** PDF/EPUB inspecionados, prova de fluxo de entrega sandbox quando disponível.

**Fase 8 — Tracking UTMify-like:** webhooks Cakto/Hotmart/Kiwify autorizados, UTM, eventos deduplicados, análise de conversão, reembolso, taxas e margem. **Aceite:** compras sintéticas/testes documentados e reconciliação sem dupla contagem.

**Fase 9 — Anúncios opcionais:** somente após validação, autorização, titularidade, regras e orçamento total; se autorizado, teste limitado proposto (por exemplo, R$20/dia) e acompanhamento sem ajuste autônomo de gastos. **Aceite:** métricas próprias por campanha, demonstração de custo e retorno sem fabricar ROAS.

**Fase 10 — Escritório virtual e autoaperfeiçoamento:** 2D vinculado a eventos reais; experimentos de prompts/templates, versionamento e rollout revisado; solicitações de novos agentes sob aprovação. **Aceite:** histórico e melhorias auditáveis.

**Fase 11 — Multiplicar marcas e internacionalizar:** provar template de marca repetível, inserir segunda marca, depois outros países e idiomas conforme oportunidades e obrigações locais. **Aceite:** isolamento entre marcas e suporte a moedas/idiomas/fusos.

**Fase 12 — Migração para servidor:** só após necessidade, backup/restauração, HTTPS, tarefas resilientes, monitoramento, custos e segurança.

## 14. ENTREGAS IMEDIATAS DO OKI

1. Criar projeto `BrandOS` e salvar este texto no repositório.
2. Produzir `docs/ARCHITECTURE_DECISIONS.md`, `docs/REPO_AUDIT.md` e `docs/MARKET_RESEARCH_PROTOCOL.md` com prós/contras e dependências.
3. Executar **pesquisa comercial Fase 0**: consultar Meta Ad Library, TikTok Creative Center, Google Transparency Center, Hotmart/Kiwify/Cakto conforme disponibilidade, Reclame Aqui, tendências, landing pages, ferramentas/Skills relevantes; registrar dados reais e não inventados. Informar claramente o que não pôde acessar.
4. Entregar CINCO sugestões de macro/nicho/micronicho, preço observado e fonte, ideia de produto original, diferenciação, país e dificuldades, com score e confiança. **Esperar minha decisão de nicho** antes de gerar marca oficial.
5. Em paralelo, se existir acesso ao meu computador, fazer inventário não destrutivo de hardware e instalação, e localizar CraftBridge/Hyperframe sem sobrescrever os projetos atuais.
6. Apresentar plano técnico de implementação priorizado, com instalação apenas do necessário para começar.
7. Não prometer execução autônoma real antes dos testes e não criar/alterar anúncios ou vender sem autorização.

**Critério geral:** substitua suposições por testes. Se algo já existir e estiver funcional, REUTILIZE. Se estiver incompleto, construa somente o adaptador necessário. Qualquer fase deve terminar com evidência reproduzível, custos, riscos, escolhas e próximas tarefas.

### FONTES INSTITUCIONAIS A LER ANTES DE CONCLUIR
- Meta Ad Library oficial: https://www.facebook.com/ads/library/ ; documentação API: https://www.facebook.com/ads/library/api/
- Meta Marketing SDK: https://github.com/facebook/facebook-python-business-sdk
- TikTok Top Ads oficial: https://ads.tiktok.com/business/creativecenter/
- Google Ads Transparency: https://adstransparency.google.com/
- Regras Google conteúdo de IA e escala: https://developers.google.com/search/docs/fundamentals/using-gen-ai-content
- Kiwify ranking: https://ajuda.kiwify.com.br/pt-br/article/como-funciona-o-ranking-de-produtos-no-marketplace-de-afiliados-1883uom/
- Checkout Cakto: https://www.cakto.com.br/developers
- Hotmart API: https://developers.hotmart.com/docs/pt-BR/
- Kiwify webhooks: https://ajuda.kiwify.com.br/pt-br/article/como-funcionam-os-webhooks-2ydtgl/

**FIM DO BRIEFING MESTRE.**
