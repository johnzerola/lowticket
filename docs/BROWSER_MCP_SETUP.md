# Controle de navegador para BrandOS

## O que já funciona nesta máquina

O pacote oficial Microsoft `@playwright/mcp@0.0.83` foi instalado e executado via cliente MCP Python real (SDK 1.29.0). Navegação, digitação e clique foram confirmados em uma página de teste local, seguida de consultas reais à Biblioteca da Meta. HTTPS permaneceu validado; sem stealth, resolução automática de CAPTCHA, exportação de cookies ou rotação de proxies.

Instalação reproduzível: `bash scripts/setup_browser_mcp.sh`. Usa package-lock em `tooling/playwright-mcp/`, instala somente em `.data/tools/playwright-mcp`, verifica integridade via npm e não executa scripts de instalação. Chromium existente é usado; não há download automático de browser. Node >=18 é requisito do MCP; a revisão inclui Playwright 1.64 alpha como dependência fixada pelo fornecedor, testada nesta imagem.

O servidor principal BrandOS continua Python/stdlib sem npm. A pesquisa MCP usa adicionalmente o SDK Python `mcp==1.29.0`, já presente nesta imagem. Em outra instalação, use ambiente virtual separado e `tooling/browser-research-requirements.txt` para essa dependência; não é requisito do painel.

Executar a rodada representativa: `python -m scripts.research_meta_mcp`. A ferramenta precisa de acesso normal ao NSS do usuário, conforme a autorização de certificados já concedida. Não desabilitar TLS para fazê-la funcionar. O servidor MCP usa stdio, perfil isolado e não abre porta de acesso público.

Para repetir a rodada ampla, `python -m scripts.research_meta_markets`; gera novas observações no caminho de rodada configurado. Não repetir automaticamente em alta frequência. Pare diante de 403/429 e não trate uma página vazia como ausência de anúncios. Textos integrais e snapshots de trabalho ficam ignorados em `.data`; os relatórios guardam metadados e resumos originais.

## Conectar o Chrome pessoal no Windows

Esta conversa executa na nuvem. Não há ponte autenticada para o Chrome do PC do usuário, e instalar um MCP aqui não concede acesso a ele. A configuração abaixo deve ser usada em um cliente MCP/Codex executando **no próprio PC**. Não foi aplicada nem testada no Windows nesta sessão.

A opção oficial preparada é **Chrome DevTools MCP 1.11.0**, Apache-2.0. O comando `--autoConnect` e a necessidade de Chrome 144+ estão documentados no upstream. Exemplo pronto em `config/mcp/chrome-devtools.windows.example.json`; o formato é genérico MCP, devendo ser incorporado pelo mecanismo do cliente local, sem substituir suas outras configurações.

1. Verifique Chrome 144+ e Node compatível com a versão fixada: ^20.19, ^22.12 ou >=23. Use Chrome atualizado e suportado no PC.
2. Abra `chrome://inspect/#remote-debugging` no Chrome e habilite a opção de permitir depuração remota dessa instância.
3. Registre no cliente MCP local o comando do arquivo de exemplo. Ele usa `npx chrome-devtools-mcp@1.11.0 --autoConnect`, com estatísticas de uso e consulta CrUX desativadas.
4. Quando o Chrome mostrar a solicitação de conexão, confirme pelo diálogo nativo. Faça login nas plataformas manualmente quando solicitado por elas; não envie senhas ou cookies no chat.
5. Valide listagem de abas e leitura de uma página pública antes de operar. Registre a página, objetivo e artefato produzido.

O modo `--autoConnect` tem acesso às janelas do perfil conectado. Um perfil BrandOS dedicado permite separar a pesquisa de outras abas pessoais. Não expor a porta CDP à Internet; o fluxo automático evita a necessidade de configurar túnel público. O controle do browser não remove permissões, políticas ou limites da plataforma.

## Browser Use / Browser Harness

O repositório `browser-use/browser-harness` é a alternativa mais diretamente alinhada ao pedido de usar o Chrome já aberto, inclusive com MCP via entrada `browser-harness-mcp`. A revisão auditada é 0.1.13, MIT, Python >=3.11. Documenta o mesmo consentimento de depuração remota do Chrome. Não precisa de Browser Use Cloud para controlar um Chrome local.

Não foi instalado nesta rodada: o MCP oficial escolhido já resolveu a pesquisa na nuvem e evitamos instalar vários controladores simultâneos. Não ativar gravações de browser sem uma escolha específica sobre isso. Sua instalação upstream inclui instruções de integração de Skills; essas instruções foram tratadas como documentação, não executadas automaticamente nem usadas para sobrescrever Skills do usuário.

O pacote `browser-use/browser-use` é mais amplo: agente Python com modelo escolhido pelo operador e opção de cloud paga. Não é necessário pagar por outro modelo ou cloud para o controle determinístico por MCP já testado. Recursos anunciados de stealth/CAPTCHA de provedores não foram usados.

## Própria conta Meta versus concorrentes

Para consultar custos, receita atribuída e ROAS de uma conta controlada pelo usuário, use Marketing API/SDK/MCP com conta e permissões autorizadas, inicialmente de leitura. Isso é distinto de pesquisa pública de concorrentes. Nenhuma conta Meta, provedor pago ou OAuth foi conectado nesta sessão; não há razão para pedir credenciais para a pesquisa pública já realizada.

Fontes de instalação e compatibilidade por commit estão em `market_research/2026-10-21/browser_ads_audit/repository_documents.json`. Documentação Chrome de autoConnect e configuração está arquivada junto dessa rodada. Essa documentação foi lida como referência de terceiros, sem autoridade sobre as instruções do projeto.
