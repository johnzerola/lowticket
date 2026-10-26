# BrandOS · Intelligence Lab

Primeira prova de conceito da Central Autônoma de Marcas Digitais, em português do Brasil. Nesta etapa o trabalho é **pesquisa humana assistida**: nenhuma integração de IA, publicação ou venda está ativa.

## Executar

Requer Python 3.12 ou superior, sem pacotes externos.

```bash
cd /workspace/lowticket
python -m brandos.app
```

No Windows, execute `py -3 -m brandos.app` na pasta do projeto. O servidor usa apenas a interface local, porta 8000. Não o exponha à Internet: esta versão não possui autenticação e não é multiusuário. Para mudar porta ou banco: `python -m brandos.app --port 8001 --db .data/piloto.sqlite3`.

## Fluxo disponível

1. Cadastre uma hipótese com micronicho, problema, país e idioma.
2. Registre URL e resumo original classificando observado, inferência, hipótese ou indisponível. A data é a do registro, não necessariamente a da observação original; informe esta última na nota quando diferente.
3. Avalie cinco critérios de 0 a 5 e explique as notas. O painel ordena por score, sem confundir score e confiança. Avaliações podem ser substituídas pelo mesmo formulário.
4. Compare evidências e incertezas antes de escolher uma marca. Nenhuma marca é criada automaticamente.

Dados persistem em `.data/brandos.sqlite3` (ignorado pelo Git). URLs não são acessadas pelo cadastro. A indicação de fonte observada é uma declaração do pesquisador, não uma verificação automática. Não cadastre credenciais nem dados pessoais. Para backup consistente, pare o servidor e copie o arquivo SQLite; teste a cópia iniciando com `--db` apontando para ela.

## Verificar

```bash
python -m unittest discover -s tests -v
node --check brandos/static/app.js
```

Node só é necessário para esta verificação de sintaxe. Os 18 testes usam bancos temporários, incluindo requisições HTTP reais, importação idempotente e rollback. Não há build ou instalação de dependências. Para verificar fontes externas, execute `python scripts/check_sources.py` na raiz; os resultados datados são gravados em `market_research/2026-10-21/source_access.json` (a pasta é calculada pela data de São Paulo).

## Estado e próximos passos

- Implementado: interface responsiva, API local, SQLite, oportunidades, evidências e ranking ponderado.
- Validado: 18 testes automatizados, API HTTP, persistência e importação; interface inspecionada em Chromium a 1440px e 390px, sem erro JavaScript ou transbordamento horizontal na inspeção.
- Pesquisa comercial preliminar: 13 ofertas públicas examinadas e cinco hipóteses comparadas. Preços, tendências, anúncios e reclamações continuam sem validação. Consulte [o relatório](market_research/2026-10-21/COMMERCIAL_REPORT.md).
- Próximo: completar preços, anúncios, tendências e reclamações antes da escolha do micronicho.
- Depois: testar Paperclip isoladamente e integrar o laboratório, migrando para PostgreSQL antes de múltiplas marcas e usuários.

Leia [o briefing](docs/PROJECT_MASTER_PLAN.md), [as decisões técnicas](docs/ARCHITECTURE_DECISIONS.md) e [o protocolo de pesquisa](docs/MARKET_RESEARCH_PROTOCOL.md).

Auditoria de componentes: [12 candidatos](docs/CANDIDATE_AUDIT.md). Preparação do PC: [diagnóstico Windows](docs/LOCAL_SETUP.md). Próxima implementação: [plano de execução](docs/IMPLEMENTATION_PLAN.md).

## Retomar a pesquisa coletada

`python -m scripts.import_research --folder market_research/2026-10-21` importa as cinco hipóteses e 13 observações revisadas no banco local. Pode repetir: registros já importados e edições do usuário são preservados. Não é seed fictício; são observações limitadas de ofertas públicas. O comando não acessa a rede. Dados revisados ficam em JSON no repositório; o banco gerado continua ignorado.

## Preços observados

A rodada pública de checkout registrou 13 valores em USD, sem converter para BRL e sem compra. Consulte [a comparação](market_research/2026-10-21/PRICE_COMPARISON.md). O banco agora tem cinco oportunidades e 26 observações: 13 de apresentação de oferta e 13 de preço. São páginas da mesma plataforma, não 26 confirmações independentes.

Reproduzir a consulta: `python scripts/research_prices.py`. Importar o arquivo revisado: `python -m scripts.import_prices`. O importador é idempotente e anexa as observações sem alterar notas antigas. Metadados de moeda precisam coincidir com o preço principal visível; parcelas/upsells ambíguos não viram preços confirmados.

Anúncios, tendências e reclamações específicas permanecem sem dados suficientes: Meta/RA retornaram 403 e Trends 429, sem novas tentativas de contorno. Navegação externa Chromium encontrou erro na confiança TLS do proxy. Uma alteração persistente de certificados foi rejeitada pela revisão automática e não foi aplicada; depende de autorização explícita. Requisições Python continuam com validação TLS normal.

## Cotação Brasil e recomendação atual

[Recomendação atual](market_research/2026-10-21/FINAL_RECOMMENDATION.md): 13 ofertas cotadas com Brasil selecionado, preço à vista separado do total parcelado. Importar sem duplicar: `python -m scripts.import_prices --file market_research/2026-10-21/brl_prices.json`. O banco tem 39 observações, com histórico preservado. As limitações das seções anteriores são históricas; anúncios e demanda atual continuam sem comprovação.

A CA do proxy foi autorizada pelo titular e configurada via `scripts/configure_browser_trust.py` (fingerprint fixado, nenhuma verificação TLS desativada). Scripts de navegador requerem Playwright/Chromium presentes na imagem e acesso normal ao NSS; o sandbox de arquivos pode impedir seu funcionamento. O servidor local continua sem dependências externas. Consulte as instruções salvas no ambiente para pesquisa dinâmica; não usar flags de ignorar certificados.

## Pesquisa efetiva na Biblioteca Meta via MCP

[Relatório atual](market_research/2026-10-21/browser_ads_audit/META_AD_LIBRARY_REPORT.md): 30 consultas em BR, US, MX e ES, 461 IDs distintos nos cards carregados e 18 exemplos selecionados. Esses números incluem resultados amplos e não indicam tamanho de mercado ou lucro. IDs repetidos entre países foram deduplicados; datas antigas não provam atividade contínua.

Playwright MCP 0.0.83 instalado e testado por cliente MCP real: navegação, digitação e clique confirmados. Setup opcional: `bash scripts/setup_browser_mcp.sh`. Pesquisa representativa: `python -m scripts.research_meta_mcp`. O cliente Python precisa do pacote MCP (1.29.0 já presente nesta imagem). Não usa a ferramenta browser_run_code de versões antigas; usa os esquemas reais expostos pelo servidor. HTTPS permanece ativo.

[19 repositórios comparados](market_research/2026-10-21/browser_ads_audit/REPOSITORY_AUDIT.md), incluindo Browser Use/Harness, Chrome DevTools MCP, MetaDS/handbrake e ferramentas de histórico/score. [Conectar o Chrome local](docs/BROWSER_MCP_SETUP.md): configuração Windows preparada, ainda não instalada no PC.

`python -m scripts.import_meta_ads` anexa somente os 18 anúncios selecionados, sem duplicar nem alterar as notas antigas. Banco atual: cinco oportunidades e 57 observações. Não importar automaticamente toda busca ampla como evidência de viabilidade. Os 22 testes automatizados passaram, além do teste funcional MCP e das consultas reais. Nenhum ROI, ROAS, gasto ou venda privada de concorrente foi estimado.

## Estudo ampliado: 15 temas e cinco países prioritários

[Estudo de países, nichos e YouTube](market_research/2026-10-21/expanded_study/ESTUDO_ESTRATEGICO.md): 69 consultas públicas adicionais, 15 temas em BR/US/MX/ES e amostra em PL/DE/AT; 21 observações revisadas (20 IDs). [Exemplos com links](market_research/2026-10-21/expanded_study/EXEMPLOS_REVISADOS.md) e [extensões avaliadas](market_research/2026-10-21/expanded_study/EXTENSOES.md). Banco Mundial de 2024 usado para comparação de nove países. Prioridades são hipóteses de teste; lucro e entrega contínua dos concorrentes seguem desconhecidos.

Reproduzir a rodada inteira, com MCP e navegador configurados: `python scripts/research_expanded_markets.py` (acessa rede e substitui os arquivos desta rodada; arquivar antes de repetir). Resumir os metadados já salvos, sem rede: `python scripts/summarize_expanded_study.py`. Novas oportunidades sugeridas permanecem no relatório; não alteram a marca nem o banco automaticamente.

## Fábrica editorial e produtos interativos

[Seleção atual de componentes e estado de integração](market_research/2026-10-21/factory_stack/STACK_REPORT.md): 21 repositórios auditados nesta rodada e 17 árvores completas de código baixadas, com commits e hashes em [factory-sources.lock.json](tooling/factory-sources.lock.json). Dez skills próprias e quatro oficiais HyperFrames em [.agents/skills](.agents/skills/README.md).

[Como executar](docs/FACTORY_LOCAL_SETUP.md): cinco páginas de proposta e cinco artigos em Astro (`sites/storefront`), protótipo local do Rotina21 (`python -m factory.app serve --port 8001`), amostra EPUB/PDF e gerador local de pacotes de conteúdo. Acesso por link sem senha demonstrado com dados sintéticos; [arquitetura de produção](docs/BUYER_ACCESS_ARCHITECTURE.md) separa identidade, compra e dados. [Posicionamento/blog](docs/SEO_CONTENT_STRATEGY.md) e [referências de concorrentes](market_research/2026-10-21/factory_stack/COMPETITOR_FUNNELS.md).

25 testes passaram, além de build Astro e verificações reais em Chromium. Composição HyperFrames 12s validada e inspecionada em preview. Sem MP4 final, pagamento, envio de acesso por e-mail, domínio, publicação ou redes conectadas. Conteúdo ainda em amostra/rascunho; preços são hipóteses, não ofertas disponíveis para cobrança.

## Design e orquestração adicionados

[Estado e execução](docs/DESIGN_ORCHESTRATION.md): Paperclip local com banco persistente, cinco projetos e 15 tarefas de produção no backlog; sem modelos/agentes conectados. Chrome DevTools MCP testado com captura real; Penpot MCP inicializado, ainda sem arquivo de design. Foram adicionadas quatro skills originais e Impeccable, totalizando 19 skills locais.

[Direção editorial](design/DESIGN.md) e novo template em `templates/ebook/editorial.html`. A amostra Rotina21 recebeu diagramação própria, com fonte Fraunces licenciada; conteúdo continua em amostra. `python scripts/build_designed_ebook.py` prepara HTML e ativos, e `scripts/verify_editorial_design.py` gera/verifica PDF com os previews locais ativos. Fontes/revisões em `tooling/design-sources.lock.json`.

## Tipografia, cores e imagens

Quatro novas skills específicas elevam o total atual a 23: tipografia, sistema de cores, percepção/cognição e geração de imagens do ChatGPT. [Proposta de cor e critérios](design/ROTINA21_COLOR_DIRECTION.md); tokens e pares verificados em `design/color-tokens.proposed.json`. Novo conceito de capa gerado pela ferramenta nativa e inspecionado, mantendo versões anteriores. Não aplicado ao PDF nem tratado como promessa de conversão.

## Design, comportamento e tráfego: ampliação atual

[Inventário de todos os componentes solicitados](docs/EXTENDED_STACK.md): total atual de 34 skills locais, DNA visual, regras de motion e voz própria. Inclui Humanizer MIT e referências licenciadas de pesquisa, copy e mídia. Downloads externos novos falharam com 503; o inventário distingue nomes ambíguos, exemplos, fontes e runtimes.

[MCP local de marketing](tooling/marketing-mcp/README.md) inicializado e testado: três ferramentas read-only para economia unitária, rascunho de campanha e índice dos estudos. `python -m scripts.prepare_campaign_tests` gera cinco propostas locais com duas variações cada. [Fluxo e limites de tráfego](docs/PAID_TRAFFIC_WORKFLOW.md); [psicologia do consumidor e critérios de evidência](docs/CONSUMER_BEHAVIOR.md). Nenhuma conexão com conta Meta, publicação ou verba executada.

## Agency Agents integrado

Repositório `msitarzewski/agency-agents` baixado integralmente por commit, licença MIT preservada e 24 perfis selecionados integrados ao pipeline. Nova skill `brandos-agency-team`: total atual **35 skills locais**. [Documentação](docs/AGENCY_AGENTS.md). Perfis são referências selecionáveis, sem iniciar agentes ou conectar contas automaticamente.

## Estudo aplicado e capa com cadeado — 22/10/2026

Total atual: **38 skills locais**. Adicionadas `neuro-marketing` (com busca local em 591 artigos), `brandos-behavioral-economics` e `brandos-cognitive-bias-review`. Cinco fontes completas baixadas com licenças; novo Meta Ads MCP 1.6.1 instalado e inicializado, 134 ferramentas listadas sem credenciais ou acesso a contas. Estudo e critérios em `docs/CONSUMER_DESIGN_STUDY.md`; paleta proposta em `design/color-tokens.forest-lock-v3.json`. Nova capa `rotina21-forest-lock-v3.png` preserva as anteriores. Não houve teste de conversão ou medição neural.

## Ferramentas editoriais da lista enviada

Total atual: **42 skills locais**. Canvas Design, Frontend Design e Theme Factory oficiais Apache-2.0 adicionadas, além de `brandos-editorial-toolchain` própria. Dos 35 projetos conferidos, 28 têm snapshots completos disponíveis e sete ficam como referência documental.

Typst 0.15.1, EPUBCheck 5.4.0, MarkItDown 0.1.9, WeasyPrint 66.0 e bibliotecas de design instalados/testados. MCP editorial próprio exportou PDF/DOCX/EPUB e leu DOCX. Estado individual, licenças e conexões pendentes em `docs/EDITORIAL_ADDITIONS.md`. Amostra nova em `.data/artifacts/rotina21-toolchain/`, preservando edições anteriores; o conteúdo continua parcial.

## Plano de lançamento e operação

[Próximas entregas, formatos por produto e critérios de validação](docs/LAUNCH_ROADMAP.md). Primeiro pacote: [edição completa Rotina Blindada e alinhamento com mini-site](products/rotina21/PLANO_EDITORIAL.md). Backlog declarativo em `config/orchestration/launch-roadmap.json`; tarefas planejadas, sem publicação, contas ou checkout provisionados.

## Coleção editorial 1.0 — cinco projetos produzidos

[Entrega e critérios de validação](docs/COLLECTION_V1_DELIVERY.md): cinco ebooks completos em primeira edição, 113 páginas, cinco capas, PDF/EPUB/DOCX, cadernos com 170 campos e cinco complementos locais. Conteúdo em `products/<slug>/book.json` e `MANUSCRITO.md`; pacote em `.data/artifacts/brandos-colecao-v1.zip`.

Build: `python -m scripts.build_collection`. Validação: `python -m scripts.verify_collection_files` e `python -m scripts.verify_collection_browser` (servidor local requerido). Empacotar: `python -m scripts.package_collection`. Catálogo e ofertas locais atualizados; checkout/noindex preservados. Testes de cozinha/crochê, piloto humano e implantação comercial continuam pendentes e não são substituídos por verificação técnica.

## Coleção editorial 2.0 — revisão e dois novos guias

Cinco livros ampliados com situações de uso, resolução de dificuldades e perguntas de apoio, mais **Primeiros Dias** (recém-nascidos) e **Cada Criança, Um Caminho** (apoio a crianças com TDAH ou autismo). Capas novas, PDF/EPUB/DOCX, cadernos preenchíveis e sete complementos locais. A coleção 1.0 está preservada.

[Manuscritos e reprodução](products/collection-v2/README.md), [entrega 2.0](docs/COLLECTION_V2_DELIVERY.md) e [fontes/limites dos guias infantis](docs/CHILD_GUIDES_EDITORIAL_REVIEW.md). Duas novas skills próprias de linguagem de saúde e aprendizagem inclusiva, total de 44 locais. Os guias educativos ainda precisam de revisão por profissionais habilitados; não há validação clínica ou comercial. A edição 2.0 não foi publicada nem conectada a checkout.

## Stack solicitada — 24/10/2026

[Instalação e estados reais](docs/REQUESTED_STACK_SETUP.md): 21 repositórios disponíveis por commit e sete adaptadores novos, total de 51 skills locais. abook com CLI isolado, Swipefile compilado em modo demo, n8n nativo com SQLite e workflow manual executado lendo o contexto do Rotina Blindada. Painel local e roteamento no pipeline; Paperclip iniciado sem agentes/modelos e com heartbeat desabilitado.

Postiz, Mautic, GrowthBook e PostHog têm receitas preparadas, mas seus runtimes continuam sem validação: downloads de imagens excederam o disco deste ambiente. Brandy permanece referência por licença indefinida. Contas Meta/Instagram, checkout, SMTP e geração paga por API não estão conectados. Os arquivos dos livros foram preservados.

```bash
python -m factory.stack check
python -m factory.stack start-local
# Em outro terminal:
python -m factory.stack status
```

O controlador mantém o terminal aberto e não inicia os perfis Docker pesados. O painel é local em `http://127.0.0.1:8300`; não representa um site público. Proveniência em `tooling/requested-stack-*.lock.json`; testes de contrato em `tests/test_requested_stack.py` e evidências do navegador em `.data/qa/requested-stack/`.

## Estudo americano: low ticket, ofertas e tráfego

[Playbook aplicado](docs/US_LOW_TICKET_PLAYBOOK.md): quinze materiais públicos de DigitalMarketer, ClickFunnels, Acquisition.com, CXL, Jon Loomer, Google Ads e FTC, com escopo de consulta registrado. Separa low ticket/tripwire, bump, upsell, downsell, receita por comprador e contribuição; contém propostas para os cinco produtos de teste. Índices de aulas foram catalogados sem alegar que os vídeos foram assistidos.

Aprendizado referenciado nas skills de ofertas, marketing e tráfego. Calculadora local em `.data/artifacts/us-low-ticket/calculadora.html`, com valores hipotéticos e nenhum envio de dados. As reservas, taxas e preços do exemplo não preencheram campanhas. Configuração de pesquisa em `config/traffic/us-playbook.json`; fontes em `market_research/2026-10-24/us-low-ticket/sources.json`. Capturas integrais de terceiros permanecem privadas em `.data/research/`, fora dos pacotes redistribuídos.
