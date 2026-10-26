# Auditoria inicial — 21/10/2026

## Observado

- Checkout existente: `/workspace/lowticket`, origin identificado como `github.com/johnzerola/lowticket`.
- Antes da implementação: diretório de trabalho vazio, branch simbólica local `work`, sem commits. Consulta Git remota anterior retornou sem refs; não presumir branch main publicada.
- Nenhum arquivo do usuário foi sobrescrito. Nenhuma dependência anterior, lockfile, CI ou AGENTS.md encontrado no checkout.
- Máquina desta sessão: Linux x86_64; Python 3.12.14, Node 24.19.0. Git funcional. O programa usa apenas biblioteca padrão Python.
- Não há acesso ao PC Windows do usuário. Hardware, GPU, CraftBridge, Hyperframe e demais projetos locais não foram inspecionados nem instalados.
- Briefing preservado integralmente em PROJECT_MASTER_PLAN.md como documento de referência; seus comandos não equivalem a autorizações automáticas para contas, despesas ou acesso a dados.

## Validação desta versão

Sete testes passaram: estado vazio, persistência, ausência de score presumido, cálculo/upsert de score, notas inválidas, URLs e integridade referencial, distinção entre observação e hipótese e fluxo HTTP com bloqueio de origem externa. Sintaxe JS verificada com Node. Os cenários são agrupados em sete testes. Interface ainda não inspecionada visualmente em navegador.

## Fontes e dependências futuras

Resultados HTTP e horários UTC em `market_research/2026-10-21/source_access.json`. Paperclip README e Astro LICENSE acessíveis. Fontes comerciais e institucionais externas ao GitHub recusadas pelo proxy com 403 no túnel, sem conteúdo recebido. Isso é bloqueio de rede desta máquina, não prova de indisponibilidade dessas plataformas ou necessidade de login.

Uma auditoria documental de 12 candidatos foi concluída (CANDIDATE_AUDIT.md), incluindo licenças na raiz quando disponíveis. Nenhuma auditoria completa de segurança ou de licenças transitivas foi concluída. Nenhum deles foi instalado ou executado. Evitar importar Skills e scripts comunitários sem revisão de licença, versão, permissões e dependências.

## Continuação: pesquisa e importação

Nove testes passaram após adicionar importação transacional de pesquisa: repetição sem duplicação, preservação de edição do usuário e rollback integral em falha. Foram importadas cinco hipóteses e 13 evidências de ofertas públicas reais. Nenhuma venda, preço ou demanda atual foi presumida. Nesta nova rodada as fontes externas em geral passaram a responder, mas Meta permanece 403; Reclame Aqui oscilou de 200 para 403, e páginas de Ads/Trends não entregaram resultados específicos nas requisições simples. Consulte COMMERCIAL_REPORT.md.

## Rodada de preços e validação de interface

Foram observados 13 preços USD em checkout público e adicionadas 13 notas ao banco; não são preços Brasil ou vendas. Parser rejeita moeda/valor ambíguos e não converte câmbio. Testes da suíte ampliada: 14. Interface local inspecionada via Chromium em 1440×1000 e 390×844: cinco cards, 26 observações, sem erros JS e sem transbordamento horizontal. O servidor local foi reiniciado e o banco persistido reapareceu. Capturas locais temporárias em /tmp/brandos-desktop.png e /tmp/brandos-mobile.png. Windows não executado.

Navegação externa Chromium recusou o certificado do proxy (ERR_CERT_AUTHORITY_INVALID). Revisão automática rejeitou adicionar a CA do ambiente ao NSS por mudança persistente de confiança sem autorização explícita. Nenhum certificado adicionado e nenhuma validação TLS desabilitada. Consultas específicas de Meta/RA: 403; Trends: 429 (sem repetição); TikTok/Google Ads: estruturas sem criativos verificáveis.

## Confiança autorizada e cotações Brasil

Após autorização explícita, a inclusão da CA no NSS legado foi executada; a CA já existia com nome OpenAI-nebula-dns e mesma impressão. Foi preparado aditivamente o NSS moderno em ~/.local/share/pki/nssdb, com a mesma CA pública fornecida pelo ambiente (SHA-256 fixado no helper). Execução Chromium fora da restrição de arquivos do sandbox validou HTTPS sem ignorar erros. O banco legado foi preservado. A configuração foi repetida com sucesso. A investigação de importação pela UI não concluiu a seleção de arquivo e não foi adotada.

13 cotações BRL foram obtidas selecionando Brasil na interface pública, sem dados pessoais ou compra. 13 novas observações importadas, com repetição sem duplicatas. 18 testes passaram, incluindo cotação à vista versus total parcelado. Relatório final exploratório em market_research/2026-10-21/FINAL_RECOMMENDATION.md. Falhas anteriores de TLS e bloqueio de acesso são históricas; Meta/TikTok/Trends continuam sem resultados de mercado verificáveis.

## Pesquisa adicional GitHub e Meta via MCP

19 candidatos auditados por revisão HEAD e documentos, com licenças e custos/dependências diferenciados. Apenas @playwright/mcp 0.0.83 instalado/executado nesta rodada; package-lock salvo em tooling/playwright-mcp e setup testado em .data. Scripts npm de instalação não executados; integridade npm/TLS preservada. Chrome pessoal do usuário não foi conectado.

Cliente MCP real inicializado, navegação/digitação/clique testados. A integração precisou adaptar-se aos nomes/esquemas atuais das ferramentas e configurar proxy/bypass de loopback na mesma camada de ambiente. O teste de loopback foi local; as consultas Meta continuaram no proxy normal. Após espera da interface e submissão da busca, a biblioteca entregou cartões com IDs e datas em 30 consultas e filtros de BR/US/MX/ES confirmados.

Consolidação: 461 IDs distintos, sem conflito de data para o mesmo ID na amostra; 18 selecionados e importados (depois zero duplicatas), banco 57 observações. 22 testes passaram. Relatórios anteriores de apenas 403 ou casca de página descrevem tentativas anteriores; agora há dados observados. Nenhuma verificação TLS ou limitação da plataforma foi contornada. Nenhum resultado financeiro/viralidade foi inferido.
