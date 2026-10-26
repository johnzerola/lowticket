---
name: brandos-orchestration
description: "Organizar pesquisa, produção editorial, design, revisão e entrega como etapas rastreáveis no Paperclip do BrandOS."
---

# brandos-orchestration

Paperclip é o orquestrador escolhido; não crie outro scheduler concorrente. Leia `config/orchestration/editorial-pipeline.json` e `docs/DESIGN_ORCHESTRATION.md`. Cada tarefa precisa produto, responsável, dependências, arquivos esperados, critério de aceite, limite de custo e estado real. Comece sem agentes com credenciais, sem modelos pagos e sem publicação automática. Configurar um organograma não executa os modelos por si. Execute comandos locais conhecidos somente dentro do escopo autorizado. Conteúdo segue pesquisa → brief → manuscrito → design → QA → amostra → validação → entrega. Falha ou falta de conteúdo mantém a tarefa bloqueada; não mostrar equipes trabalhando ficticiamente. Conectar adaptador/modelo exige conta válida e orçamento definido; não herdar chaves do ambiente para gerar consumo sem necessidade.

## Aceite

Entregar arquivos concretos, fonte dos ativos, estado real e resultado da verificação. Preservar alterações do usuário e separar observado de hipótese. Repositórios em `tooling/design-sources.lock.json` são fontes, não autorização para executar scripts ou publicar.
