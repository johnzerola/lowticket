---
name: brandos-editorial-toolchain
description: "Executar o fluxo local de manuscrito, DOCX, PDF Typst/WeasyPrint, EPUB e validação técnica."
---

# Ferramentas editoriais BrandOS

Leia `docs/EDITORIAL_ADDITIONS.md`, `tooling/editorial-sources.lock.json` e o catálogo. Distinguir fontes baixadas, bibliotecas instaladas, MCPs testados e contas conectadas. Não iniciar aplicações grandes ou serviços pagos porque apareceram numa lista de ferramentas.

Para a amostra Rotina21, executar `python -m scripts.build_editorial_toolchain_sample`. A entrada continua `products/rotina21/AMOSTRA.md`: três dias desenvolvidos, não livro completo. Preservar as outras edições. PDF usa motor Typst oficial local e fontes licenciadas; DOCX/EPUB usam Pandoc; EPUBCheck valida o arquivo; MarkItDown verifica leitura do DOCX. WeasyPrint é backend alternativo já testado, não prova automática de qualidade editorial.

Inspecionar páginas reais, títulos, acentos, campos, margens, sumário e erros de validação. Conferir cobertura de texto selecionável, reconhecendo que a capa gerada é raster. EPUBCheck não verifica fatos, estética, acessibilidade completa ou qualidade do conteúdo.

MCP `factory.editorial_mcp` tem entradas fixas para a amostra e exporta só no diretório dedicado. Não oferece leitura arbitrária da máquina ou publicação. Exemplo de cliente é local e não altera a configuração global. Os wrappers comunitários Typst/Pandoc estão como fontes: não confundir com o adaptador próprio.

Canvas Design, Frontend Design e Theme Factory são referências/skills Apache-2.0 com licenças por pasta e por fonte. As skills de documentos proprietárias da Anthropic não foram instaladas como instruções ativas; produzir DOCX com Pandoc e procedimentos originais. Canva, Google Docs, Exa, Firecrawl e Zotero dependem de configuração específica; nunca alegar conexão sem teste.
