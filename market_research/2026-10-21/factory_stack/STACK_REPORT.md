# BrandOS — seleção e integração da fábrica editorial

Pesquisa e implementação local em 21/10/2026 (referência São Paulo). **21 repositórios auditados documentalmente nesta rodada; 17 árvores completas de revisão baixadas**, cerca de 217,4 MiB comprimidos e 26.459 arquivos conforme manifesto. As árvores contêm o código do commit, sem histórico Git, dependências de registries ou conteúdo externo de submódulos. Não é auditoria integral de segurança de todas as linhas/dependências.

Os sources ficam em `.data/vendor/`, fora do git, com licença e estrutura preservadas. Arquivo reproduzível: `tooling/factory-sources.lock.json`, com repo, commit, origem, SHA-256 do arquivo, tamanho e caminho. `scripts/download_factory_sources.py` recompõe a seleção a partir da auditoria fixada; não executa os sources. Não são “nossos projetos” no sentido de autoria: são componentes de terceiros, reutilizáveis conforme suas licenças.

## Seleção por adequação ao BrandOS

| Projeto | Licença observada | Decisão e estado real |
|---|---|---|
| [Microsoft Playwright MCP](https://github.com/microsoft/playwright-mcp) | Apache-2.0 | Fonte baixada; runtime 0.0.83 já instalado e usado na pesquisa Meta anterior. Não dá acesso automático ao Chrome do PC. |
| [Browser Harness](https://github.com/browser-use/browser-harness) | MIT | Fonte completa; alternativa de controle do Chrome/CDP, não executada/conectada ao PC. |
| [Competitor Ad Intelligence](https://github.com/Hiberius/competitor-ad-intelligence) | MIT | Referência de agrupamento/metodologia. Não adotamos afirmações de “vencedor” ou equivalência entre persistência e lucro. |
| [Swipefile](https://github.com/gntrs/swipefile) | MIT | Fonte e extensão baixadas; biblioteca de referências candidata. Backend não provisionado. |
| [Meta Ads Analyzer — Synero](https://github.com/Synero/meta-ads-analyzer) | MIT | CLI/skill para nossa conta autorizada, não MCP. Fonte baixada; sem token, sem métricas privadas coletadas. |
| [SDK oficial Meta](https://github.com/facebook/facebook-python-business-sdk) | Facebook Platform | Fonte baixada, acesso depende de app/token/escopos. Futuro gerenciador deve começar por leitura; sem campanhas criadas. |
| [Marketing Skills](https://github.com/coreyhaines31/marketingskills) | MIT | Referência de copy, ofertas e testes; amostra de instruções lida. Não importamos benchmarks percentuais como fatos das nossas páginas. |
| [Instagram Skills](https://github.com/sergebulaev/instagram-skills) | MIT | Fonte baixada; referência editorial. Não é gerador de imagem/vídeo nem conexão OAuth automática. |
| [Publishing Skills](https://github.com/AutomateLab-tech/publishing-skills) | MIT-0 | Fonte baixada; referência para blog/SEO. Credenciais de CMS não configuradas. |
| [Humanizer](https://github.com/blader/humanizer) | MIT | Fonte baixada; revisão de clareza, sem promessa de indetectabilidade ou correção factual automática. |
| [Astro](https://github.com/withastro/astro) | MIT | Fonte baixada e runtime npm 7.4.2 instalado com lock. Site estático compilado: cinco páginas de oferta, cinco artigos e dois índices. |
| [Supabase Auth](https://github.com/supabase/auth) e [Auth JS](https://github.com/supabase/auth-js) | MIT / MIT | Duas árvores completas baixadas. Escolha de produção para acesso sem senha; nenhum projeto Supabase provisionado. |
| [Pandoc](https://github.com/jgm/pandoc) | GPL v2, ver COPYING.md/COPYRIGHT | Fonte baixada; binário 3.1.11.1 da imagem usado para EPUB/HTML. O snapshot fonte tem revisão diferente do binário instalado; não alegamos build do Pandoc a partir desse snapshot. A licença do motor não transforma o ebook original em GPL. |
| [Typst](https://github.com/typst/typst) | Apache-2.0 | Fonte baixada; opção de diagramação futura. Runtime não compilado/instalado; PDF desta amostra saiu de impressão Chromium. |
| [HyperFrames](https://github.com/heygen-com/hyperframes) | Apache-2.0 | Fonte baixada, npm 0.8.185 instalado, quatro skills oficiais locais. Vídeo HTML 12s validado e aberto em preview; sem export MP4 ou serviço cloud. GSAP e fonte têm licenças próprias. |
| [Postiz](https://github.com/gitroomhq/postiz-app) | AGPL-3.0 | Fonte baixada; publicação futura. Revisão exige Node >=22.12 <23, diferente do Node 24 atual; também requer backend/OAuth. Não instalado como serviço nem conectado a redes. |

## Alternativas avaliadas e não baixadas integralmente

- **Supabase monorepo completo:** arquivo excedeu limite inicial de 250 MiB e foi descartado; escolhemos os dois componentes oficiais de autenticação acima. Plataforma, hospedagem e PostgreSQL não estão instalados por isso.
- **Better Auth:** MIT, bom candidato, mas duplicaria a estratégia escolhida. Não misturar dois provedores de identidade no piloto.
- **React PDF:** MIT, útil em stack React; Pandoc + export HTML já atenderam à amostra sem outro motor.
- **Remotion:** licença própria, não MIT/Apache. A revisão permite uso gratuito para indivíduos e certas organizações, incluindo empresas com até três empregados; demais casos comerciais exigem licença. Não baixado/instalado como segundo renderizador nesta rodada.

O rótulo “melhor” é seleção por função, licença e custo de operação, não ranking universal de estrelas. Licenças de componentes, ativos, fontes e APIs continuam distintas. Não executamos install scripts ou hooks dos monorepos. Instalações npm próprias usaram versão fixada e `--ignore-scripts`; dependências transitivas ainda exigem acompanhamento de atualizações/vulnerabilidades.

## O que foi integrado de fato

1. **Skills:** dez procedimentos originais BrandOS em `.agents/skills`, com entrada, rotina e aceite; quatro skills oficiais centrais HyperFrames, referências e licenças. Arquivos locais, não instalação global no ChatGPT ou Windows. Reinício da sessão pode ser necessário para descoberta automática; podem ser lidos diretamente.
2. **Ebook:** amostra original Rotina21 com três dias desenvolvidos e percurso de 21 pautas; EPUB/HTML via Pandoc e PDF via Chromium. Não é o ebook completo de 21 dias.
3. **Planner:** protótipo local com objetivo/tempo/data, registros de 21 dias, progresso, retomada, exportação JSON, link único e sessão individual. Não tem IA adaptativa, email ou checkout.
4. **Páginas/blog:** cinco páginas originais de proposta e cinco artigos completos em rascunho, dois índices, build Astro. Preview verificado em desktop/celular. Noindex e compra indisponível até conteúdo/condições prontos.
5. **Conteúdo:** gerador local de cinco pacotes JSON, legendas, variantes, storyboards e carrosséis HTML; um slide exportado e inspecionado como PNG. São rascunhos por template, não posts escritos por IA em serviço autônomo.
6. **Vídeo:** composição vertical original em HyperFrames, lint/runtime/layout/contraste aprovados, cinco snapshots inspecionados e preview editável. Sem voz/avatares, MP4, publicação ou CraftBridge conectado.

## Pesquisa de páginas

`COMPETITOR_FUNNELS.md` compara referências atuais e suas limitações para cada produto. `competitor_pages.json` registra URLs, datas, acesso e trechos; fontes integrais locais em `.data/factory-competitors/`. Houve um 404 e um domínio cuja oferta mudou de tema. Nenhuma taxa de conversão, venda, margem ou retorno de concorrente foi inferida da aparência.

Busca de “Copywiz” não identificou com confiança o serviço de páginas citado; não instalamos um homônimo. Nomes dos produtos e suas headlines têm variantes propostas no catálogo, mas disponibilidade de marcas/domínios e testes de tráfego ainda não foram realizados.

## Entrega individual e custo

Recomendamos link por e-mail sem senha, sessão e entitlement de compra em backend/RLS. Um único aplicativo atende compradores com dados segregados; não criar centenas de sites/bancos separados. O pagamento precisa de webhook autenticado e reconciliação, com revogação por reembolso. Arquitetura em `docs/BUYER_ACCESS_ARCHITECTURE.md`; SQL é proposta não executada, sem segurança de produção alegada.

Ainda não foram cotados SMTP, hospedagem, checkout, taxas por venda ou APIs. Não há contratação nova, campanha, publicação ou promessa de operação com custo zero. A nuvem desta sessão não controla o PC do usuário. Fontes/locks recompõem o ambiente; `.data` é artefato local ignorado e não backup de produção.

## Verificação

- 25 testes automatizados passaram, incluindo três testes com vários cenários de isolamento/autenticação do novo planner e 22 existentes.
- Build Astro concluído; HTML de 12 rotas gerado.
- Navegador verificou cinco cards, artigo com texto estático, celular sem overflow, persistência e separação Alice/Bob, preview do carrossel e PDF de 39.548 bytes.
- EPUB: mimetype e container conferidos; não houve validação EPUBCheck nem teste em Kindle físico.
- HyperFrames: `ok: true`, navegador não pulado, zero erros/avisos e 33 checagens de contraste. Preview respondeu HTTP 200. Isso não é prova de render MP4 concluído.
- RLS SQL, webhooks, Supabase hospedado e Postiz não foram executados/testados.

Próxima etapa concreta: concluir a primeira entrega vendável e testar seu conteúdo com pessoas; depois conectar checkout, auth/email e domínio reais. Os cinco conceitos e páginas já permitem revisão, sem cobrar por entregas ainda incompletas.
