# Fontes editoriais da coleção 2.0

`author_v2.py` preserva os cinco manuscritos 1.0 e escreve cópias ampliadas nesta pasta, acrescentando dois guias educativos originais. Cada diretório de produto tem `book.json` e `MANUSCRITO.md` gerado. Os arquivos da edição anterior não são sobrescritos.

O guia **Primeiros Dias** trata do cuidado por adultos no período neonatal, até 28 dias. **Cada Criança, Um Caminho** trata de apoio à participação e aprendizagem de crianças aproximadamente entre 3 e 12 anos, com seções distintas para TDAH e autismo. Nenhum dos dois é instrumento de diagnóstico ou tratamento. A revisão especializada continua pendente.

`research/sources.json` registra recuperação HTTPS e hashes de 16 páginas oficiais; HTML e texto extraído preservam a evidência de consulta. As referências estão nos próprios livros. Não confundir esse acervo com revisão clínica independente. O resumo de evidência e as pendências estão em `docs/CHILD_GUIDES_EDITORIAL_REVIEW.md`.

## Reproduzir

Da raiz do repositório, com as ferramentas editoriais já instaladas e as sete capas preservadas em `.data/artifacts/collection-v2/<slug>/cover.png`:

```bash
python products/collection-v2/author_v2.py
python scripts/build_collection.py --edition 2.0 --source-root products/collection-v2 --output .data/artifacts/collection-v2 --slugs rotina21 rainha-da-casa 21-dias-com-deus croche-do-zero receitas-faceis primeiros-dias cada-crianca
python -m scripts.verify_collection_files --release .data/artifacts/collection-v2 --source-root products/collection-v2 --out .data/qa/collection-v2
```

As capas novas foram geradas por ferramenta nativa e as cinco anteriores foram preservadas. Não são recuperadas automaticamente por esse comando. Licenças das fontes acompanham a pasta `shared` da entrega. Os manuscritos são texto original; imagens e páginas de pesquisa não são alegação de autoria humana ou endosso das instituições citadas.

Depois dos checks e da revisão visual:

```bash
python scripts/package_collection.py --source .data/artifacts/collection-v2 --version v2
```

Para verificar os complementos no navegador, sirva a pasta da coleção em uma porta local e passe o endereço a `scripts/verify_collection_browser.py`, com `--out` e `--slugs` como no build. Os dados de teste ficam em `.data/qa/`, fora dos ZIPs.
