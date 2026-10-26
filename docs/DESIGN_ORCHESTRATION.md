# Orquestração e design editorial — BrandOS

Atualização em 21/10/2026, referência São Paulo. A camada acrescentada organiza trabalho e fornece repertório, critérios e ferramentas de inspeção. Ela não garante qualidade só por instalar pacotes, nem promete aparência “indetectável como IA”.

## Paperclip: central local funcionando

Runtime npm `paperclipai@2026.1012.0`, Node 24.19, PostgreSQL 18.1 embutido e dados em `.data/paperclip/`. Interface/API: `http://127.0.0.1:3100`. Saúde verificada: `ok`, `local_trusted`, exposição `private`.

Foram cadastrados a organização de trabalho “BrandOS — Editorial”, cinco projetos e 15 tarefas. As tarefas estão em **backlog**, não em execução fictícia: concluir conteúdo, diagramar/revisar e preparar acesso/condições de venda. Repetir o seed acrescentou zero duplicatas. Não há agentes ou modelos conectados, nenhuma chamada de modelo foi disparada e o heartbeat está desativado. Orçamento cadastrado zero não deve ser interpretado como garantia universal de bloqueio financeiro; a ausência de adaptadores/agentes impede consumo de modelos nesta configuração.

`config/orchestration/editorial-pipeline.json` define pesquisa → brief → manuscrito → direção → layout → QA → acesso → lançamento → conteúdo. Cada etapa tem skill, dependências, arquivos e aceite. **É uma especificação de pipeline**, não um segundo scheduler nem uma automação que move todas as tarefas sozinha. Uma etapa não fica pronta por existir sua pasta.

```bash
bash scripts/setup_paperclip.sh
bash scripts/paperclip.sh onboard --yes --no-install-service --bind loopback --data-dir /workspace/lowticket/.data/paperclip
# Para instância já configurada:
bash scripts/paperclip.sh run --no-repair --data-dir /workspace/lowticket/.data/paperclip
python scripts/seed_editorial_orchestrator.py
```

A inicialização encontrou aliases ausentes de bibliotecas ICU na distribuição embutida. O setup recria apenas links `.so.60` para os arquivos `.so.60.2` já fornecidos na própria dependência e usa LD_LIBRARY_PATH local. Não substitui bibliotecas do sistema, não faz symlink entre versões incompatíveis e não modifica o PostgreSQL global. É solução Linux local; Windows precisa dos binários da sua plataforma. Instalação não virou serviço do sistema nem foi feita no PC pessoal. Chaves/configuração geradas ficam em `.data`, nunca em git.

## Skills instaladas

Agora há **19 pastas de skills**: as 14 anteriores, quatro novas originais e Impeccable.

- `brandos-art-direction`: público, formato, propósito e direção visual de cada produto.
- `brandos-editorial-layout`: capa, hierarquia, texto longo, atividades e exportação.
- `brandos-design-qa`: inspeção real, legibilidade, mobile, estados e limites da evidência.
- `brandos-orchestration`: tarefas rastreáveis, dependências e execução verdadeira no Paperclip.
- `impeccable`: skill oficial v4.7.0 e referências, Apache-2.0, copiadas da revisão auditada. Nenhum hook global foi instalado. O launcher/engine opcional não foi executado nem baixado nesta rodada; a disponibilidade do repertório textual não significa que seus detectores binários tenham sido testados.

UI UX Pro Max foi baixado e inspecionado como repertório; não instalamos cegamente suas integrações de imagem ou scripts que exigem provedores externos. Números de ferramentas/estilos de fornecedores não são prova de resultado de design.

Arquivos locais podem ser lidos agora. Descoberta automática das novas skills pelo cliente pode exigir recarregar a sessão. A instalação não altera a conta global do ChatGPT.

## MCPs de design

### Chrome DevTools MCP — instalado e testado

Versão 1.11.0, stdio, Chromium isolado. Inicialização, listagem de 32 ferramentas, navegação na amostra local, leitura de DOM/fontes e screenshot executados. O cliente declara explicitamente a raiz autorizada do workspace; uma primeira captura foi corretamente negada antes de essa raiz ser informada, e a captura passou após a configuração pelo protocolo. Não foi contornada a verificação de acesso.

Uso: inspeção de interface, composição, responsividade e provas visuais. Não é ferramenta que substitui direção de arte ou revisão de conteúdo.

```bash
PYTHONPATH=. python scripts/verify_design_mcp.py
```

Precisa da amostra servida em `http://127.0.0.1:8002/rotina21-editorial/rotina21-editorial.html`. Não usa o perfil ou contas do navegador pessoal.

### Penpot MCP — servidor testado, arquivo ainda não conectado

O repositório `penpot/penpot-mcp` foi arquivado; seu README informa migração para `penpot/penpot/mcp`. Ele foi preservado apenas como referência histórica. O runtime escolhido é o pacote oficial **`@penpot/mcp@2.15.4`**, associado ao repositório principal.

Servidor compilado e iniciado no loopback, endpoint `http://127.0.0.1:4401/mcp`. O cliente MCP inicializou e listou cinco ferramentas: execute_code, high_level_overview, penpot_api_info, export_shape e import_image. Nenhuma operação de design foi executada: **não existe arquivo/plugin Penpot conectado**. Um servidor respondendo não significa acesso ao design.

A distribuição npm não trouxe o lock de workspace esperado pelo launcher; a tentativa inicial com `--frozen-lockfile` falhou. Também havia uma dependência local `penpot-mcp: file:..` apontando para a pasta packages, sem uso nos imports do servidor, que tornava o lock recursivamente desatualizado. A configuração local remove essa referência de empacotamento e fixa pnpm 10.31.0; o código funcional do servidor não foi alterado. Um lock foi resolvido separadamente e preservado em `tooling/penpot-server`. Isso não é auditoria completa das dependências. Não executar o launcher que instala tudo novamente a cada início; o setup explícito separa instalação e compilação. A reinstalação limpa ainda não foi validada: o gerenciador padrão 12.14 ficou aguardando verificação de dependências, e o download da versão 10.31.0 indicada pelo componente respondeu HTTP 503. O script agora pede essa versão explicitamente; não desativamos verificações para forçar a instalação. O servidor compilado antes dessa tentativa respondeu normalmente ao teste MCP. Tratar o setup como preparado, com essa pendência de reprodução, e não como instalação limpa comprovada.

```bash
bash scripts/setup_design_mcp.sh
# A partir da pasta do servidor, pois ele lê data/ relativo ao cwd:
cd .data/tools/design-mcp/node_modules/@penpot/mcp/packages/server
PENPOT_MCP_SERVER_HOST=127.0.0.1 node dist/index.js
```

O plugin compilado está em `packages/plugin/dist`. Ainda falta servir/carregar o plugin e conectá-lo a um arquivo autorizado numa versão compatível do Penpot, no mesmo contexto de rede do servidor. Não expor essa ponte na internet para conectar o PC. Não desativar proteções do navegador para forçar acesso. O plugin pede leitura/escrita em conteúdo, biblioteca e comentários; limitar ao documento de trabalho.

Configuração de cliente: `config/mcp/design.codex.example.toml`. É um exemplo local, não configuração global já aplicada ao cliente nem instalação no Windows. Não há Figma/OAuth conectado.

## Direção visual aplicada

`design/PRODUCT.md` define público e contexto; `design/DESIGN.md` estabelece tipografia, composição, ritmo e revisão, com cinco direções próprias: caderno de oficina, manual doméstico, livro de cozinha, caderno de prática e leitura contemplativa.

A amostra Rotina Blindada recebeu uma nova diagramação em A4: capa tipográfica, Fraunces em títulos, corpo legível, divisões de seção e espaço para escrita. Fraunces é SIL OFL 1.1; licença preservada junto à fonte. DejaVu Sans tem sua licença própria. A distribuição original da fonte e seu commit estão no manifesto de fontes.

```bash
python scripts/build_designed_ebook.py
python scripts/verify_editorial_design.py
```

Nova amostra em `.data/artifacts/rotina21-editorial/rotina21-editorial.pdf`, com nove páginas, texto selecionável e nenhuma página vazia detectada. Capa e páginas de atividade foram abertas e inspecionadas. Uma primeira versão A5 que quebrava uma atividade entre páginas foi corrigida para o formato de caderno A4. O conteúdo é o mesmo manuscrito de amostra anterior: três dias desenvolvidos e pautas dos outros dias. Não é uma nova edição completa pronta para vender.

## Verificação e limites

- Paperclip responde, mantém organização/projetos/tarefas e o seed é idempotente; sem agentes/modelos.
- Chrome MCP executou operações reais sobre a página local e salvou captura.
- Penpot MCP inicializou/listou ferramentas; edição de documento não testada.
- PDF gerado e inspecionado; sem alegação de acessibilidade integral, EPUBCheck ou resultado em leitor físico.
- A instalação de ferramentas de design não altera as campanhas, checkout, publicação ou contas externas.

Fontes documentais, commits e resultados: `market_research/2026-10-21/design_orchestration/`; árvores e hashes: `tooling/design-sources.lock.json`. Arquivos `.data` são locais e ignorados no git; usar backup/exportação para preservação fora deste ambiente.
