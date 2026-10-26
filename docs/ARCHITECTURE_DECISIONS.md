# Decisões técnicas — 21/10/2026

## ADR 001 — Uma fatia funcional do Intelligence Lab

Começar por oportunidades, evidências e avaliação, sem criar marca antes da pesquisa. Backend em Python 3.12/stdlib, SQLite e interface HTML/CSS/JS sem dependências externas. Vantagens: custo adicional zero, inicialização imediata, funciona em Windows e Linux, instalação reproduzível sem registry. Desvantagens: servidor HTTP apenas de desenvolvimento, sem autenticação, migrações versionadas, auditoria imutável ou isolamento entre clientes. Não é arquitetura final de produção.

O briefing propõe PostgreSQL/Paperclip; SQLite é uma decisão provisória para pesquisa local de uma operação, não implementação de multi-tenancy. Não adicionar dados de várias marcas privadas nesta versão. Antes dessa expansão: PostgreSQL, migrações, autenticação, permissões e testes de isolamento por brand_id.

## ADR 002 — Evidência antes de ranking

Não semear oportunidades como se fossem pesquisa. Notas humanas de 0–5 ponderadas por demanda 30%, diferenciação 25%, produção 20%, distribuição 15% e segurança 10%. Score = soma(nota × peso / 5). Sem avaliação, score é nulo. Sem evidências observadas, confiança é “sem evidências”, mesmo com score alto. Com fontes, confiança continua “preliminar — revisão necessária”; a contagem não eleva confiança automaticamente. Esta ponderação é proposta metodológica, não previsão econômica.

Limitação: ainda não há campos estruturados para preço, moeda, concorrente, data original de observação ou qualidade independente da fonte; registre-os nas notas até a próxima migração. A confiança final exige revisão humana de convergência, atualidade e independência das fontes.

## ADR 003 — Orquestração futura com Paperclip

README público consultado; o projeto se apresenta como servidor Node/React com tarefas, orçamentos e adaptadores. Isso é evidência documental, não instalação testada. LICENSE MIT confirmado na revisão auditada; dependências transitivas ainda não auditadas. Consulte CANDIDATE_AUDIT.md para SHA e pins. Adiar instalação para Fase 1: a Fase 0 não precisa executar agentes nem guardar chaves. Não implementar segundo orquestrador, scheduler ou escritório fictício.

Astro permanece candidato ao futuro site público, separado do painel local; arquivo LICENSE acessível nesta sessão. Não instalar renderizadores, memórias, trackers ou plataformas de publicação antes de definir a necessidade.

## ADR 004 — Limite operacional

Servidor vinculado a loopback, validação de Host/Origin nas gravações, SQL parametrizado, URLs apenas HTTP(S) sem usuário/senha e texto inserido no DOM via textContent. Nenhuma URL fornecida pelo usuário é requisitada pelo backend. Não há login: uso estritamente local, não expor em rede. Esta versão não usa credenciais, modelos de IA, contas sociais nem serviços pagos.

## Sequência

1. Completar pesquisa multi-fonte e revisão das cinco oportunidades.
2. Escolha humana do nicho; Paperclip em sandbox, versão fixada, teste de tarefa real sem gastos não autorizados.
3. Marca piloto, brand.yaml e Astro.
4. Pipeline editorial e QA; depois adaptadores audiovisual e de publicação autorizada.
5. Medição e checkout com webhooks autenticados e idempotência; só então avaliar anúncios.

## ADR 005 — Paperclip e direção editorial agora em laboratório

A autorização atual inclui orquestração e ferramentas de design. Paperclip 2026.1012.0 está instalado e rodando em loopback com PostgreSQL embutido, cinco projetos e 15 tarefas no backlog, sem agentes/modelos ou execução por heartbeat. Não é necessário aguardar novas pesquisas para preparar esse laboratório. A autenticação/produção dos produtos permanece separada.

Chrome DevTools MCP foi instalado/testado e Penpot MCP inicializou sem documento conectado. Skills e decisões editoriais passam a usar `design/`. Astro e HyperFrames já foram implementados em rodadas anteriores; os adiamentos em ADRs anteriores descrevem o estado histórico. Instruções atuais em DESIGN_ORCHESTRATION.md.
