# Ferramentas para acompanhar anúncios

Inspeção em 21/10/2026. Sites de fornecedores são fontes das funcionalidades anunciadas, não validação independente de cobertura ou segurança. Não foi feita compra ou instalação de extensão no computador pessoal. O Playwright MCP oficial já está instalado e foi usado na pesquisa real na nuvem.

| Ferramenta | Utilidade | Situação / limite |
|---|---|---|
| [Foreplay](https://www.foreplay.co/) | Extensão para salvar anúncios; biblioteca para organizar referências | Site oficial acessado; anuncia extensão gratuita. Planos/limites e recursos históricos precisam ser conferidos antes de contratar; não testados numa conta. |
| [Denote](https://denote.net/) | Salvar anúncios da Meta/TikTok/Instagram e organizar coleções | Site oficial acessado; anuncia extensão gratuita e serviços de análise. Não revela conversões privadas. Preço total não verificado. |
| [AdsLibrary](https://adslibrary.ai/) | Extensão de captura e organização de anúncios e posts | Site oficial acessado; instalação da loja e permissões não testadas. O nome do fornecedor não significa que seja produto oficial da Meta. |
| [Swipefile](https://github.com/gntrs/swipefile) | Extensão aberta para salvar um card na sua própria biblioteca | Código e manifesto v0.3.0 inspecionados: `storage`, content script restrito à Ad Library; clique abre URL de captura no endereço configurado. Exige aplicação/backend próprio. Sem instalação funcional nesta rodada. |
| [Playwright MCP](https://github.com/microsoft/playwright-mcp) | Navegar, pesquisar e extrair os metadados públicos para comparação por data | Instalado e executado na nuvem, versão 0.0.83 fixada. Escolha atual: atende à pesquisa sem adicionar extensão a um perfil pessoal. |
| [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp) | Acesso ao Chrome local com consentimento nativo | Configuração Windows preparada em `config/mcp/chrome-devtools.windows.example.json`; não conectado ao PC. |

**Escolha prática:** continuar com o MCP para filtrar idade/status e, se precisar de biblioteca visual compartilhada, experimentar Foreplay ou Denote antes de contratar plano. Se quiser manter a biblioteca sob controle próprio, avaliar o Swipefile; ainda não há motivo para instalar Supabase e outro aplicativo só para esta seleção.

## Como selecionar corretamente

1. Abrir a [Biblioteca de Anúncios oficial](https://www.facebook.com/ads/library/), país desejado, todos os anúncios e status ativo.
2. Pesquisar termos na língua local e revisar produto/landing page: ebook pago, brinde, app, serviço e produto físico são negócios diferentes.
3. Em 21/10/2026, selecionar data inicial **anterior a 21/09/2026**, equivalente a idade estritamente maior que 30 dias. Mais de 30 dias é a definição operacional deste estudo; um mês do calendário pode variar.
4. Registrar ID, anunciante, data informada, status, país do filtro, consulta, link e momento da observação. A versão do criativo e o histórico podem mudar.
5. Rever os mesmos IDs em datas posteriores, preservando eventos inclusive inativos/ausentes. Uma ausência na busca não prova inatividade; abrir o ID e registrar o que foi exibido.
6. Marcar “observado ativo em D0/D7/D14/D30”, nunca “rodou sem pausa”, se não houver histórico de entrega autorizado que sustente isso. Mesmo observações diárias não excluem pausas entre verificações.

Não existe extensão aqui validada que revele lucro, vendas ou ROAS privados de concorrentes. Persistência pode orientar quais ofertas investigar, mas também ocorrer em remarketing de baixo orçamento, campanhas institucionais ou campanhas ruins esquecidas.

## Auditoria do Swipefile

Arquivos consultados: `swipe_manifest.json`, `swipe_capture.txt`, `swipe_parser.txt`, `swipe_options.txt`; links e status em `sources.json` e `extra_sources.json`. Snapshot obtido da branch `main`, não pacote assinado da loja; a auditoria anterior de 19 repositórios contém fontes fixadas em commits. O manifesto não pede cookies, histórico ou acesso a todos os sites. O código inspecionado abre uma URL no aplicativo configurado: isso transfere os dados do card para esse destino; não significa ausência total de transferência de dados. Não é auditoria completa das dependências/backend, nem teste de toda a extensão.

## Busca adicional por ordenação de idade

A descoberta foi ampliada no GitHub (`extension_discovery*.json`) e mais três projetos receberam inspeção documental com commit fixado (`targeted_extension_audit.json`):

- **[AdLens](https://github.com/ferdous-nahid/adlens-extension/tree/c246bb2ccc5cefc25f9cf1fe1d3ff28ffb737466)**, v1.0.0: correspondência mais direta. O código ordena por `days`, calcula idade com `Date.parse` e exporta CSV/JSON. Manifesto pede `storage`, `downloads` e acesso à Ad Library. README declara MIT, mas não havia arquivo LICENSE na árvore consultada; não tratar essa declaração como licença integral verificada. Cópia fixada baixada para `.data/tools/adlens/`. **Teste funcional não confirmado:** tentativa em Chromium isolado recebeu HTTP 403 da Meta, sem service worker observado; não houve nova tentativa nessa sessão nem mudança de identidade para contornar o bloqueio. Não instalado no PC do usuário. Resultado integral em `adlens_runtime_test.json`. O MCP, em sessão separada já funcional, realizou a coleta principal.
- **Longrunner:** nome corresponde ao objetivo, mas a árvore do commit consultado continha somente site/configuração e páginas legais, sem manifesto nem código da extensão. Não foi instalado ou tratado como ferramenta auditável funcional.
- **Adscloud:** oferece painel e filtro de data; o manifesto pede `<all_urls>` e o backend usa coleta HTTP/GraphQL com configuração de proxy. Infraestrutura e permissões maiores que o necessário; não adotado. Arquivo LICENSE não localizado na árvore consultada.

**Atenção ao AdLens:** “days running” no código é diferença de datas, com arredondamento; não histórico de entrega. Seu rótulo “winner signal” é interpretação do autor, não demonstração de lucro. Não tem filtro numérico mínimo de 31 dias no código inspecionado; ordene por idade, exporte e aplique data inicial/status. A coleta principal do BrandOS aplica a data normalizada, sem depender do arredondamento dessa extensão. Mantenha a interface da Meta em inglês para o parser inspecionado; outros idiomas podem não ser reconhecidos. Não ativamos auto-scroll ou download em massa.
