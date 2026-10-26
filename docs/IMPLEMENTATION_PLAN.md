# Plano da primeira implementação

## Fatia entregue nesta sessão

API e painel local para pesquisa, SQLite persistente, cadastro de hipóteses, fontes classificadas, avaliação ponderada e testes. Sem dependências externas. É um caderno de pesquisa funcional, não o sistema autônomo completo.

## Fase 0 — critério de saída ainda pendente

1. Resolver acesso às fontes listadas no protocolo. Repetir verificação e registrar bloqueios sem contornar proteções.
2. Coletar matrizes de concorrentes e preços observáveis; analisar promessas, anúncios, tendências e reclamações sem inferir lucro.
3. Preencher cinco recomendações com score justificado, confiança, incertezas e comparação Brasil versus países com evidências locais. Não internacionalizar por suposição.
4. Executar diagnóstico Windows pelo titular; inventariar interfaces dos projetos audiovisuais existentes.
5. Apresentar favorita somente se evidências sustentarem; solicitar escolha humana antes de criar marca.

## Próxima fatia do laboratório

Adicionar migrações versionadas e campos de concorrente/oferta, preço/moeda, data original de observação e qualidade da fonte; exportação de relatório; trilha de revisões e testes. Manter interfaces pequenas para posterior integração com Paperclip. Não criar scheduler próprio.

## Após escolha do nicho

- Paperclip: validar licença/dependências da revisão fixada, instalar isolado, testar uma tarefa com artefato e log; execução de IA exige binding/modelo autorizado e teto definido.
- PostgreSQL: esquema por brand_id, isolamento entre marcas, migrações e backup/restauração testados antes de dados privados multi-tenant.
- Brand Factory: brand.yaml revisado, identidade, site Astro e backlog editorial. Não criar contas automaticamente.
- MediaProductionAdapter: contrato submit/status/result independente do motor; primeiro teste real com serviço já existente.
- Publicação e checkout: conectores autorizados, sandbox, assinatura e idempotência de webhooks; nenhum anúncio pago sem autorização específica.

## Aceite do protótipo

Persistir uma oportunidade e evidência sem perda após nova conexão, não inventar scores nem confiança, validar entrada, retornar página e API e passar os testes. 18 testes passaram após as cotações brasileiras. Interface local inspecionada em desktop e celular; execução Windows pendente. Não há autenticação, integração IA ou autonomia de operação demonstrada.

## Avanço da pesquisa

13 ofertas coletadas de páginas públicas, cinco hipóteses avaliadas com confiança baixa e importação idempotente disponível. Relatório em market_research/2026-10-21/COMMERCIAL_REPORT.md. Campos estruturados de preço/concorrente e exportação de relatório por UI permanecem planejados; não estão implementados.

Escolha de marca pendente: ver market_research/2026-10-21/FINAL_RECOMMENDATION.md. As cotações BRL são observadas; demanda e lucro continuam sem validação. Não repetir pedidos da autorização de CA já concedida.
