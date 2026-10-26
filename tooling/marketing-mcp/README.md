# MCP local de marketing

Executar da raiz: `python -m factory.marketing_mcp`. Dependência direta fixada em requirements.txt; dependências transitivas não foram congeladas e reinstalação limpa não foi testada nesta rodada. O SDK já está disponível na imagem atual.

Validação de protocolo: `python -m scripts.verify_marketing_mcp`. Configuração de cliente: `config/mcp/marketing.codex.example.toml`. O teste inicializa o subprocesso e o encerra após as chamadas; não deixa um servidor persistente nem altera a configuração global.

Três ferramentas somente de leitura/cálculo. Não aceita token, conta, URL arbitrária ou caminho de arquivo; produto é selecionado no catálogo fixo. Não publica campanhas, consulta dados privados ou garante lucro. Preparação de arquivos locais é feita separadamente com `python -m scripts.prepare_campaign_tests`.
