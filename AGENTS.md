# AGENTS.md — instruções para assistentes de código

Projeto: **BrandOS · Intelligence Lab**, prova de conceito local para registrar hipóteses, evidências e avaliações em pesquisas de marca. Python 3.12+ sem dependências externas, SQLite local, interface estática em `brandos/static`.

## Comandos

```sh
python -m brandos.app                      # servidor local, porta 8000 (`--port`, `--db` opcionais)
python -m unittest discover -s tests -v    # testes (em clone novo, 3 de 36 falham: `playwright` ausente e arquivos locais em .data/stack/ ausentes)
node --check brandos/static/app.js         # sintaxe do front-end
python scripts/check_sources.py            # confere fontes externas e grava resultado datado
python -m scripts.import_research --folder market_research/2026-10-21   # importa pesquisa (não acessa a rede)
```

## Convenções e cuidados

- Sem autenticação e sem multiusuário: **não exponha o servidor à Internet** nem proponha isso sem uma issue.
- `.data/` (bancos) é ignorado pelo Git. Não cadastre credenciais nem dados pessoais nos registros.
- Dados de pesquisa devem trazer fonte e data; diferencie observado, inferência, hipótese e indisponível, como no README.
- O diretório `.agents/` contém materiais de terceiros com licenças próprias; não os modifique sem uma issue.

## Regras de segurança (obrigatórias)

- **Nunca** faça commit de segredos: arquivos `.env*`, chaves de API, tokens, certificados ou dados pessoais.
- Não cole chaves reais em código, README, issues, PRs ou mensagens de commit.
- Se encontrar uma credencial real no repositório, pare e avise a pessoa responsável em vez de reutilizá-la.
- Não adicione dependências nem serviços externos sem uma issue que justifique.
- Não invente funcionalidades na documentação: descreva apenas o que o código faz.
