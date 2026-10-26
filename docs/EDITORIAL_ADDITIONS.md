# Componentes editoriais adicionados ao BrandOS

Integração da lista enviada pelo usuário em 21/10/2026, horário do cliente. Foram conferidos os 35 repositórios citados, com documentação fixada por commit: **28 snapshots completos disponíveis** (23 novos e cinco reutilizados) e sete monorepos/aplicações grandes mantidos como referência documental. Fontsource e Lucide têm pacotes selecionados instalados, apesar de seus monorepos não terem sido baixados integralmente. Fontes e dependências são estados diferentes.

A inspeção cobre identidade, documentação, licenças relevantes e pontos usados; não é auditoria de segurança integral de cada código/dependência. O pedido original está em `market_research/2026-10-21/editorial_additions/request.txt`.

## Funcionando e verificado

- **Typst 0.15.1** e **EPUBCheck 5.4.0**: binários oficiais, com SHA-256 conferido contra os manifests das releases, em `tooling/editorial-binaries.lock.json`.
- **MarkItDown 0.1.9** e **WeasyPrint 66.0**: ambiente Python isolado em `.data/tools/editorial-python`, dependências congeladas em `tooling/editorial-python/requirements.lock.txt`. O SDK MCP global existente não foi substituído.
- **Fontsource/Fraunces, Radix Colors, Chroma.js, Lucide Static e Satori**: instalados com versões e lock em `tooling/editorial-design/`. Importação, contraste, arquivos de fontes/ícone e geração SVG verificados. Fontes têm licença própria, não herdam automaticamente MIT.
- **MCP editorial próprio** (`factory.editorial_mcp`): inicialização, três ferramentas listadas, exportação PDF/DOCX/EPUB e leitura real de DOCX via MarkItDown testadas. É um adaptador local, não uma instalação dos wrappers comunitários citados. Não conecta contas externas.
- **Skills oficiais Canvas Design, Frontend Design e Theme Factory**: cópias Apache-2.0 por pasta, referências e licenças preservadas. Não foram executados scripts das skills nem instaladas as skills proprietárias DOCX/PDF da Anthropic como instruções ativas. Nova skill própria `brandos-editorial-toolchain`; total atual **42 skills locais**.

## Entregável de demonstração

`python -m scripts.build_editorial_toolchain_sample` produz em `.data/artifacts/rotina21-toolchain/`:

- `rotina21-amostra.pdf`: nove páginas, capa verde/cadeado preservada e miolo em Typst com fontes licenciadas.
- `rotina21-amostra.docx`: manuscrito editável exportado por Pandoc.
- `rotina21-amostra.epub`: EPUB3 aprovado pelo EPUBCheck.
- `rotina21-weasyprint.pdf`: backend alternativo, nove páginas.
- `docx-roundtrip.md`: leitura do DOCX pelo MarkItDown; `epubcheck.json`: validação técnica.

Foram verificadas ausência de páginas vazias, extração de texto nas páginas de miolo e integridade básica DOCX. Uma página representativa do Typst foi renderizada e inspecionada. **Não foi feita inspeção visual de cada página das duas edições nesta rodada**. A capa continua raster; a validação EPUB não comprova acessibilidade completa, qualidade editorial ou eficácia. O conteúdo permanece amostra de três dias desenvolvidos; não é o ebook completo à venda.

## Contas e serviços externos

**Canva:** a URL enviada atualmente descreve o MCP oficial remoto para criação/edição, biblioteca, identidade e exportação de designs. Portanto, a hipótese inicial de que poderia ser apenas MCP de desenvolvimento não se confirmou nessa página. Ela foi lida e salva; não foi confirmada ali a alegação específica de disponibilidade geral em outubro de 2026. As páginas de acesso/quickstart/ajuda retornaram 403, sem contorno. Não houve OAuth, conexão à conta, criação de app nem servidor Canva configurado com URL presumida. Fonte: https://www.canva.dev/docs/apps/mcp/ .

**Google Docs:** a documentação oficial consultada identifica Developer Preview, exige adesão/configuração de projeto/APIs e OAuth. Endpoint Docs: `https://docsmcp.googleapis.com/mcp/v1`. A lista atual documenta `read_doc`; não confirma edição de capítulos via esse MCP. O exemplo local fica desativado em `config/mcp/editorial.codex.example.toml`. Fonte: https://developers.google.com/workspace/guides/configure-mcp-servers .

**Exa/Firecrawl:** fontes agora baixadas, sem runtime/API key ou serviço conectado. **Zotero:** fonte baixada; requer biblioteca/aplicativo local para leitura e chave para escrita. Não conecta automaticamente o computador do usuário. O acervo científico já instalado no BrandOS continua disponível offline.

## Inventário de cada projeto

| Projeto | Estado de integração | Licença / observação |
|---|---|---|
| [CasualOffice/docs](https://github.com/CasualOffice/docs) | `source_only` — Editor DOCX/coedição alternativo; sem serviço iniciado. | Apache-2.0 |
| [GraphiteEditor/Graphite](https://github.com/GraphiteEditor/Graphite) | `reference_only` — Editor gráfico em desenvolvimento; sem aplicação instalada. | MIT OR Apache-2.0 declarado em README/Cargo |
| [ONLYOFFICE/DocumentServer](https://github.com/ONLYOFFICE/DocumentServer) | `reference_only` — Alternativa de editor completo; sem serviço Docker. Conferir recursos da edição antes de integrar. | AGPL-3.0; recursos por edição |
| [SVG-Edit/svgedit](https://github.com/SVG-Edit/svgedit) | `source_only` — Editor SVG disponível em fonte; não conectado à capa. | MIT; dependências/ativos com termos próprios |
| [TypeCellOS/BlockNote](https://github.com/TypeCellOS/BlockNote) | `source_only` — Editor de blocos alternativo, sem UI ou extensões XL instaladas. | MPL-2.0 no core; XL GPL-3.0 ou comercial |
| [anthropics/skills](https://github.com/anthropics/skills) | `three_skills_installed` — Canvas Design, Frontend Design e Theme Factory instaladas com arquivos/licenças. DOCX/PDF proprietárias não ativadas. | Apache-2.0 por pasta selecionada; documentos proprietários excluídos |
| [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | `existing_source_and_references` — Já disponível; copywriting e marketing são referências, não garantias de conversão. | MIT |
| [exa-labs/exa-mcp-server](https://github.com/exa-labs/exa-mcp-server) | `source_only` — Pesquisa: sem runtime/chave/conexão Exa ativados. | MIT |
| [excalidraw/excalidraw](https://github.com/excalidraw/excalidraw) | `source_only` — Alternativa para diagramas editáveis; sem aplicação iniciada. | MIT |
| [fabricjs/fabric.js](https://github.com/fabricjs/fabric.js) | `source_only` — Biblioteca para editor visual futuro; não cria editor por si só. | MIT |
| [firecrawl/firecrawl-mcp-server](https://github.com/firecrawl/firecrawl-mcp-server) | `source_only` — Fonte agora baixada; sem API key/instância Firecrawl conectada. | MIT no wrapper MCP; core/serviço separado |
| [fontsource/fontsource](https://github.com/fontsource/fontsource) | `selected_font_package_installed` — @fontsource/fraunces 5.3.0 instalado com 108 arquivos de fontes; monorepo não baixado integralmente. | MIT no projeto; Fraunces SIL OFL-1.1 |
| [gka/chroma.js](https://github.com/gka/chroma.js) | `runtime_tested` — 3.2.0 instalado; contraste da paleta calculado e conferido. | BSD-3-Clause |
| [jgm/pandoc](https://github.com/jgm/pandoc) | `existing_runtime_tested` — 3.1.11.1 já instalado; exportou DOCX/EPUB e corpo Typst. | GPL-2.0-or-later |
| [johannesbrandenburger/typst-mcp](https://github.com/johannesbrandenburger/typst-mcp) | `source_only` — Wrapper comunitário exige documentação gerada via Rust. Não iniciado; motor e adaptador próprio funcionam. | MIT com campos de titular/ano não preenchidos |
| [kozea/WeasyPrint](https://github.com/kozea/WeasyPrint) | `runtime_tested` — 66.0 em venv isolada; PDF alternativo gerado e verificado. | BSD-3-Clause |
| [languagetool-org/languagetool](https://github.com/languagetool-org/languagetool) | `reference_only` — Revisão pt-BR catalogada; servidor Java não instalado, gramática não foi verificada por LanguageTool. | Consultar seção de licença e componentes antes de uso |
| [lucasgaldinos/mcp-server-mcp-pandoc](https://github.com/lucasgaldinos/mcp-server-mcp-pandoc) | `source_only` — Fonte do wrapper preservada. Adaptador BrandOS usa Pandoc CLI; não habilita filtros/defaults arbitrários do wrapper. | MIT com campos de titular/ano não preenchidos |
| [lucide-icons/lucide](https://github.com/lucide-icons/lucide) | `selected_icon_package_tested` — lucide-static 1.61.0 instalado; SVG lock localizado. Monorepo só documentado. | ISC |
| [mermaid-js/mermaid](https://github.com/mermaid-js/mermaid) | `reference_only` — Diagramas Mermaid podem ser escritos no projeto/chat; CLI não instalada nesta rodada. | MIT |
| [microsoft/markitdown](https://github.com/microsoft/markitdown) | `library_and_local_adapter_tested` — 0.1.9 com DOCX/PDF em venv; leitura DOCX via MCP próprio testada. Wrapper oficial atual exige MCP SDK >=2.1.1; não iniciado. | MIT |
| [microsoft/playwright-mcp](https://github.com/microsoft/playwright-mcp) | `existing_runtime_tested` — MCP existente 0.0.83 preservado; auditoria de HEAD não atualiza runtime automaticamente. | Apache-2.0 |
| [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | `existing_source_reference` — Fonte já disponível; não instalar novamente ou afirmar execução de seus scripts. | MIT |
| [openai/openai-agents-python](https://github.com/openai/openai-agents-python) | `source_only` — SDK disponível em fonte; sem modelo/chave, tracing, execução de agentes ou novo orquestrador ativo. | MIT |
| [pagedjs/pagedjs](https://github.com/pagedjs/pagedjs) | `source_only` — Backend alternativo de paginação; não usado para os PDFs desta rodada. | MIT |
| [penpot/penpot](https://github.com/penpot/penpot) | `existing_mcp_tested_no_design_file` — MCP Penpot já inicializado na rodada anterior; sem arquivo/plugin conectado. Monorepo apenas documentado. | MPL-2.0 |
| [pymupdf/PyMuPDF](https://github.com/pymupdf/PyMuPDF) | `existing_runtime_tested` — 1.26.6 já presente: PDF inspecionado, texto extraído e página renderizada; conferir licença antes de distribuir serviço proprietário. | AGPL-3.0 ou comercial |
| [radix-ui/colors](https://github.com/radix-ui/colors) | `runtime_tested` — 3.0.0 instalado; paleta importada. Não substitui a identidade própria por preset. | MIT |
| [richardjlyon/zotero-mcp](https://github.com/richardjlyon/zotero-mcp) | `source_only` — Depende de Zotero local/biblioteca e chave para escrita; não conectado ao Zotero do PC. | MIT OR Apache-2.0 declarado no README |
| [typst/templates](https://github.com/typst/templates) | `source_only` — Templates baixados; amostra usa template original BrandOS. | MIT-0 no repositório; conferir cada ativo/template |
| [typst/typst](https://github.com/typst/typst) | `runtime_tested` — Binário oficial 0.15.1 baixado com SHA-256 da release; PDF de nove páginas gerado. | Apache-2.0 |
| [ueberdosis/tiptap](https://github.com/ueberdosis/tiptap) | `source_only` — Alternativa a BlockNote/Casual Docs; sem editor ou serviço iniciado. | MIT no core; extensões/serviços adicionais têm termos próprios |
| [vercel/satori](https://github.com/vercel/satori) | `runtime_tested` — 0.63.2 instalado; SVG de teste gerado com fonte local licenciada, sem alterar capa. | MPL-2.0 |
| [vivliostyle/vivliostyle-cli](https://github.com/vivliostyle/vivliostyle-cli) | `source_only` — Backend alternativo de publicação, sem runtime iniciado. | AGPL-3.0 |
| [w3c/epubcheck](https://github.com/w3c/epubcheck) | `runtime_tested` — Release 5.4.0 verificada por SHA-256; EPUB aprovado sem erros. | BSD-style conforme COPYING |

## Execução e limites

- Gerar formatos: `python -m scripts.build_editorial_toolchain_sample`.
- Verificar MCP real: `python -m scripts.verify_editorial_mcp`.
- Verificar bibliotecas visuais: `node scripts/verify_editorial_design_tools.mjs`.
- Iniciar MCP stdio para cliente configurado: `python -m factory.editorial_mcp`. Configuração de exemplo não altera as definições globais.
- Reinstalar Python em venv dedicada: `python -m venv .data/tools/editorial-python`, depois `.data/tools/editorial-python/bin/python -m pip install -r tooling/editorial-python/requirements.lock.txt`. Essa reinstalação limpa não foi repetida; a instalação inicial e o uso passaram.
- Reinstalar bibliotecas Node: copiar manifests de `tooling/editorial-design/` para `.data/tools/editorial-design/` e usar `npm ci --prefix .data/tools/editorial-design --ignore-scripts`.

Os binários são locais Linux x86_64; caminhos e plataforma precisam ser ajustados para outra máquina. Arquivo de lock registra versão, URL e hash; fontes e licenças anteriores permanecem preservadas. Nenhum agente do OpenAI Agents SDK foi iniciado, modelo pago chamado, serviço de edição publicado ou conta criada. Paperclip continua o orquestrador local existente; o SDK adicional é uma opção de implementação, não um segundo orquestrador ativo.
