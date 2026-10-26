# Entrega: cinco projetos editoriais BrandOS

Primeiras edições desenvolvidas em conteúdo, design e arquivos. Não são os antigos trechos de três dias: Rotina e Devocional agora têm 21 dias escritos; os demais têm o escopo descrito abaixo. A validação técnica dos arquivos é separada de teste com leitores, execução de receitas/crochê e validação comercial.

## O que foi produzido

| Projeto | E-book PDF | Conteúdo desenvolvido | Complemento local |
|---|---:|---|---|
| Rotina Blindada | 27 páginas | Introdução, preparação, 21 práticas com exemplos/exercícios e continuidade | Objetivo, tempo disponível, registros, conclusão e calendário de 21 dias |
| Rainha da Casa | 16 páginas | 13 seções sobre organização, ambientes, trabalho compartilhado e retomada | Planejamento de 12 tarefas com responsável, dia e conclusão |
| 21 Dias para se Reconectar com Deus | 27 páginas | Introdução, 21 reflexões/orações originais, referências de leitura e continuidade | Diário, calendário e progresso; sem reproduzir tradução bíblica |
| Crochê do Zero | 15 páginas | Materiais, correntinhas, ponto baixo, amostra, nomenclatura e projeto escrito de cesto | Contador manual de pontos/voltas e notas de material/retomada |
| Receitas Fáceis | 28 páginas | Segurança/preparo, 20 formulações completas, compras e conservação | Cardápio semanal, escala de 2/4/6 porções estimadas e lista de compras agregada |

Total: **113 páginas de e-books**, aproximadamente **13,6 mil palavras de conteúdo** (excluindo títulos, respostas e metadados). São guias compactos; não há alegação de curso extenso ou formação profissional.

Cada produto tem capa própria, PDF diagramado, EPUB, DOCX editável, fonte Markdown, arquivos de layout e caderno PDF preenchível. Os cinco cadernos têm **170 campos de formulário** no total, além dos campos dos mini-sites. O DOCX é uma exportação editável do manuscrito; o PDF é a edição diagramada. As capas são imagens raster geradas por IA, não arquivos tipográficos vetoriais ou fotografias de execução física.

## Design

- Rotina: verde profundo, marfim e laranja; título Fraunces no miolo e capa final aprovada na conversa preservada.
- Casa: vinho, creme e terracota; composição doméstica ilustrada, títulos serifados e leitura limpa.
- Devocional: índigo, marfim e ocre; imagem contemplativa e tipografia serifada.
- Crochê: ameixa, aveia e verde azulado; ilustração de novelo/agulha/cesto e tabela legível de contagem.
- Receitas: espresso, amarelo claro e tomate; capa culinária ilustrada, título sem serifa no miolo e uma receita por página A4 para consulta/impressão.

Demais miolos em A5, com corpo 11 pt, hierarquia de títulos e texto selecionável. Fontes DejaVu e Fraunces têm licenças preservadas em `shared/`. Pares de tinta/fundo têm contraste nominal superior a 9:1; isso não certifica cada pixel de uma capa nem acessibilidade integral. Não foi realizada prova CMYK/impressão física.

## Verificações executadas

- Cinco EPUBs passaram pelo EPUBCheck sem erros.
- PDFs abertos e todas as 113 páginas renderizadas; nenhum texto detectado fora dos limites e nenhuma página interna vazia. Foram inspecionadas 13 folhas de contato e páginas em maior escala. Sumários corrigidos para não listarem a si próprios.
- Campos dos PDFs conferidos quanto a nomes únicos, posição dentro da página e gravação/leitura de texto com acentos. Total: 170 campos.
- Mini-sites testados em Chromium: escrita, recarregamento, progresso, exportação, limpeza e importação de cópia. Importação entre produtos rejeitada; texto importado não é interpretado como HTML.
- Cardápio/lista de compras testados com ingredientes em comum e aumento de escala. O contador de crochê preserva volta e pontos informados manualmente.
- Cinco mini-sites testados em largura de 390 px sem rolagem horizontal; nenhuma exceção JavaScript não tratada na rodada.
- Catálogo e cinco prévias de oferta atualizados com as capas e entregas reais; removidas promessas de vídeos, áudios e receitas testadas que não foram produzidos. Build Astro passou. Checkout permanece indisponível e noindex preservado.

Evidências técnicas em `.data/qa/collection-v1/`, `file-verification.json` e `epubcheck.json` de cada produto. Dados de teste são sintéticos e ficam fora dos pacotes de entrega.

## Uso e download

Coleção: `.data/artifacts/collection-v1/index.html`. Pacote completo: `.data/artifacts/brandos-colecao-v1.zip`. Há também um ZIP por produto em `.data/artifacts/<slug>-pacote-v1.zip`.

Após extrair, abra o `index.html`. Se o navegador restringir recursos de arquivos locais, sirva a pasta extraída com:

```bash
python -m http.server 8090 --bind 127.0.0.1 --directory CAMINHO_DA_COLECAO
```

No ambiente atual, a coleção está em `http://127.0.0.1:8090`. Essa URL é local ao ambiente; não é uma publicação pública ou área de compradores.

Os registros ficam no navegador, separados por produto, com exportação/importação JSON. Não há isolamento entre pessoas que compartilhem o mesmo perfil de navegador. Não há conta, sincronização, envio de e-mail ou checkout no complemento local. Os cadernos PDF podem ser preenchidos em leitor compatível; salve uma cópia para preservar respostas. Compatibilidade não foi verificada em todos os leitores/aparelhos.

## O que falta antes de vender como produto validado

1. **Crochê:** executar o cesto com material especificado, conferir estrutura/tamanho e testar o passo a passo com iniciante. A contagem foi escrita/conferida editorialmente; não houve fabricação da peça.
2. **Receitas:** preparar as 20 formulações, medir tempo/rendimento, revisar ingredientes/alergênicos e corrigir a partir do teste. Tempos e porções são estimativas, não resultados medidos.
3. **Todos:** leitura/revisão com público e, quando necessário, especialista; correção a partir de observação real. No devocional, confirmar que a abordagem cristã geral corresponde à marca/público pretendidos.
4. **Área paga:** implantar autenticação gerenciada, direitos por produto, armazenamento privado, domínio, checkout e e-mail. O pacote contém livros completos; não deve ser confundido com conteúdo gratuito a publicar integralmente.
5. **Comercial:** definir preço, prazo de acesso, suporte e condições; testar compra/acesso/reembolso e medir uso/vendas. Nenhuma venda ou eficácia foi presumida pela geração dos arquivos.

## Reprodução

Fontes estruturadas: `products/<slug>/book.json`; manuscritos: `products/<slug>/MANUSCRITO.md`. Textos originais de autoria assistida nos três módulos em `products/collection-v1/`. Eles geram os JSONs; não executar depois de edição manual dos JSONs sem conciliar alterações.

```bash
python -m scripts.build_collection
python -m scripts.verify_collection_files
python -m scripts.verify_collection_browser
python -m scripts.package_collection
```

As verificações de navegador requerem os servidores locais descritos nos scripts e Chromium disponível. Build usa Pandoc, Typst e EPUBCheck já instalados nesta imagem. Não depende de APIs pagas, agentes em segundo plano ou contas externas.

Referências públicas de segurança/terminologia obtidas em `products/collection-v1/research/`: FoodSafety.gov (temperaturas, conservação e quatro passos), CDC (limpeza doméstica) e Craft Yarn Council (terminologia). As passagens bíblicas são referências, não reprodução de uma tradução. O material científico anteriormente instalado não foi usado para inventar alegações de eficácia destes livros.
