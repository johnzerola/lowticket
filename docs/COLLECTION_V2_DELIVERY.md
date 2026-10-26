# Coleção BrandOS 2.0 — entrega para revisão

Data: 23/10/2026. Cinco livros revisados e dois novos guias educativos, preservando a edição 1.0. Arquivos produzidos e verificados tecnicamente; sem lançamento, validação comercial ou revisão clínica independente.

## Arquivos produzidos

| Livro | Páginas do ebook PDF | Seções de conteúdo | Palavras de conteúdo |
|---|---:|---:|---:|
| Rotina Blindada | 30 | 26 | 3231 |
| Rainha da Casa | 22 | 16 | 2427 |
| 21 Dias para se Reconectar com Deus | 30 | 26 | 2802 |
| Crochê do Zero | 20 | 15 | 2471 |
| Receitas Fáceis | 34 | 28 | 4837 |
| Primeiros Dias | 19 | 14 | 2625 |
| Cada Criança, Um Caminho | 24 | 18 | 3431 |

Total: **179 páginas de ebooks**, **21824 palavras de conteúdo** e **186 campos nos cadernos PDF preenchíveis**. As contagens de seções/palavras excluem sumário, créditos e a seção final de perguntas de apoio. Os cadernos são arquivos separados e suas páginas não entram nas 179 páginas de ebooks.

Cada produto inclui capa PNG, PDF diagramado, EPUB, DOCX editável, manuscrito Markdown, dados do livro e mini-site local com perguntas e atividades. O PDF e o EPUB contêm a capa; o DOCX é uma exportação editável do texto. Os arquivos de layout Typst acompanham a entrega, mas a recompilação requer a ferramenta e as fontes descritas no repositório.

## Melhorias dos cinco livros

- Rotina: situações de urgência/imprevistos, redução de tarefas e cartão de retomada. Mantidos os 21 dias de prática.
- Casa: acordo que inclui planejar/executar/acompanhar, divisão do trabalho e plano para semanas apertadas.
- Devocional: leitura em dias difíceis, contexto da passagem, privacidade e roteiro de encontro em companhia. Mantidas 21 reflexões originais.
- Crochê: observação de erros, conferência de voltas, terminologia e como levar uma dúvida a uma pessoa experiente.
- Receitas: organização da bancada, alergias/restrições, ficha de teste, conservação e interpretação da lista de compras. Mantidas 20 formulações, ainda sem teste em cozinha.

As perguntas de apoio passaram a uma seção própria, evitando isolá-las no fim das páginas de leitura. Listas curtas ficam juntas. No guia inclusivo e no livro doméstico, a distribuição das perguntas foi equilibrada entre páginas. Corpo dos miolos em 11 pt, sem diminuir fonte para esconder excesso. Formato A5, com receitas em A4. Cores e fontes anteriores preservadas, com duas novas direções de capa e miolo: petróleo/creme/damasco no guia neonatal e ameixa/creme/teal no guia inclusivo.

## Novos guias

**Primeiros Dias:** cuidado por adultos do nascimento aos 28 dias; sinais de alerta, sono seguro, alimentação, fraldas, banho, choro, vínculo, visitas, rede de apoio e consulta. O complemento organiza perguntas e acordos. Não mede sinais vitais nem interpreta sintomas.

**Cada Criança, Um Caminho:** apoio a adultos que acompanham crianças aproximadamente entre 3 e 12 anos; diferenças entre TDAH e autismo, comunicação, interesses, rotina visual, transições, aprendizagem em etapas, sensorialidade, sobrecarga, convivência e escola. Inclui exemplo fictício preenchido e roteiro flexível de quatro encontros. As atividades não geram escores, diagnóstico ou plano terapêutico.

Fontes oficiais: Ministério da Saúde, NHS, NICHD, OMS, CDC, NICE e Lei 14.254/2021. Foram recuperadas e registradas 16 páginas, com URL, data e hashes. Referências clicáveis estão nos livros. [Registro de evidência e limites](CHILD_GUIDES_EDITORIAL_REVIEW.md).

## Verificações

Sete EPUBs passaram pelo EPUBCheck sem erros. Todos os PDFs foram abertos e renderizados: nenhuma página interna vazia, nenhum texto detectado fora da página e nenhuma página sinalizada como sobra de poucas linhas. Os 186 campos têm nomes únicos e posições válidas; gravação/reabertura com acentos passou. DOCX e estrutura EPUB conferidos. Pares de tinta/fundo atingem contraste nominal mínimo de 4,5:1; isso não é certificação de acessibilidade integral ou avaliação de todos os pixels das capas.

Os sete complementos passaram em Chromium por persistência e leitura no celular a 390 px, sem rolagem horizontal ou exceção JavaScript não tratada. Diários, tarefas domésticas, contador e compras foram exercitados. Os dois novos planos passaram por salvamento, recarregamento, exportação, limpeza e restauração; importação entre produtos e texto malicioso foram tratados com segurança. Registros sintéticos ficaram em `.data/qa/`, fora do ZIP. A conferência visual cobriu as novas capas, os dois novos livros completos, as seções alteradas dos cinco anteriores e os novos cadernos.

## Uso e limites

Baixe `.data/artifacts/brandos-colecao-v2.zip`, extraia e abra `index.html`. Se o navegador restringir arquivos locais, use um servidor estático local como explicado no LEIA-ME. Também há um ZIP por produto: `.data/artifacts/<slug>-pacote-v2.zip`. Essa entrega não é um site publicado ou uma área de compradores autenticada.

Registros ficam neste navegador, separados por produto e pela edição, com backup JSON manual. Não há sincronização ou criptografia dos registros. Evite inserir documentos, laudos, identificação ou informações íntimas de crianças. Os planos são lembretes, sem prontuário ou monitoramento clínico.

Antes de publicação comercial, os guias infantis precisam de revisão por pediatra e por profissionais de desenvolvimento infantil/educação inclusiva, além de leitura com famílias e educadores. Receitas e crochê ainda exigem execução prática. Devocional precisa de adequação religiosa; os demais, de piloto com leitores. Checkout, e-mail, acesso individual, hospedagem comercial e campanhas não foram conectados nesta etapa.

Skills próprias novas: `brandos-health-literacy` e `brandos-inclusive-learning`. Elas foram aplicadas com revisão editorial, tipografia, voz e linguagem clara. São procedimentos de produção, sem credenciais clínicas. Capas geradas por IA e inspecionadas; fontes licenciadas em `shared/`. Não houve promessa de eficácia por cor, neuromarketing ou quantidade de skills.

A versão anterior permanece em `.data/artifacts/brandos-colecao-v1.zip`, com SHA-256 preservado `3547608a837784e443e2b0954921d834d07375a4aea4e79a3ee73e86264ae502`.
