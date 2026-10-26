# Meta Marketing MCP 1.6.1

Pacote `@mikusnuz/meta-ads-mcp` instalado localmente em `.data/tools/meta-ads-mikusnuz`. `package.json` e `package-lock.json` preservam a resolução instalada; código-fonte de referência no lock `tooling/consumer-design-sources.lock.json`. Licença MIT. Dependências não foram auditadas integralmente.

Teste: `python -m scripts.verify_meta_marketing_mcp`. Inicialização e listagem de 134 ferramentas verificadas sem credenciais, chamadas à API de publicidade ou uso de ferramentas de conta. Teste encerra o subprocesso; não cria serviço persistente.

Reproduzir instalação local: copiar os dois manifests para `.data/tools/meta-ads-mikusnuz/` e executar `npm ci --prefix .data/tools/meta-ads-mikusnuz --ignore-scripts --no-audit --no-fund --cache .data/npm-cache`. Reinstalação limpa não repetida após o teste; a instalação inicial já passou. Node >=20 segundo pacote.

Exemplo de cliente desativado: `config/mcp/meta-marketing.codex.example.toml`. Não incluir tokens nesse arquivo ou Git. Este servidor tem ferramentas de escrita, exclusão e orçamento; a ausência de credenciais no teste impede qualquer alegação de conta conectada. Eventual operação exige escopo e verba definidos na tarefa autorizada.
