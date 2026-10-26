# Stack solicitada — BrandOS

Data de referência: 24/10/2026, São Paulo. Os 21 repositórios da lista foram baixados por commit e sete adaptadores de skills foram instalados no projeto. Há ferramentas e prévias locais verificadas, além de serviços preparados cuja implantação continua pendente. Não houve publicação de conteúdo, envio de campanhas ou cobrança.

## O que funciona localmente

| Componente | Estado observado |
|---|---|
| Fontes dos 21 repositórios | Arquivos disponíveis, commits, arquivos compactados e hashes registrados em `tooling/requested-stack-sources.lock.json`. Sem histórico Git, conteúdo de submódulos ou dependências implícitas. Um link absoluto do PostHog foi preservado como metadado inativo; o arquivo compactado original permanece intacto. |
| abook 1.0.2 | Runtime npm instalado. Ajuda, versão e listagem passaram. O adaptador corrige os caminhos fixos do upstream e permite esses comandos sem rede ou API real. A geração por modelo não foi executada. |
| Pandoc e Typst | Exportação e diagramação já usadas nos sete livros da coleção 2.0. Arquivos anteriores preservados. |
| Impeccable, marketing, copy e pesquisa do consumidor | Referências e skills ligadas aos estágios do pipeline. O motor opcional do Impeccable não foi iniciado; não confundir instruções de design com um programa de design executando. |
| Neuro Marketing | Busca local no corpus executada, sem serviço pago. Isso verifica recuperação de referências, não a validade de todas as recomendações ou de todos os artigos. |
| Swipefile | Dependências instaladas, aplicação compilada e prévia local em modo demo. Exemplos de anúncios são fictícios; Supabase e dados reais ainda não estão conectados. |
| Astro | Prévia das páginas e blog existentes. Checkout continua desabilitado. |
| n8n 2.44.6 | Runtime npm instalado, SQLite nativo recompilado e serviço respondendo. Workflow manual importado e executado com sucesso, lendo o contexto real do Rotina Blindada pela API local do BrandOS. O workflow permanece inativo, sem cron. |
| Coleção 2.0 | Sete livros e atividades locais acessíveis pela prévia; nenhuma alteração nos pacotes de livros foi necessária para instalar a stack. |
| Painel BrandOS | API e painel somente de leitura, com fontes, produtos e estado dos endpoints. Resposta HTTP não é apresentada como conexão de conta ou validação de uma operação comercial. |

O n8n possui uma conta administrativa estritamente local, com identificador não entregável de teste. As credenciais estão em `.data/stack/local-access.json`, modo 0600, e não aparecem no painel, nos arquivos de configuração versionados ou no pacote de instalação. O endereço não representa conexão com conta externa. O primeiro setup não deve ser repetido se já houver conta configurada.

## Serviços preparados, ainda sem runtime validado

| Serviço | Preparação concluída | Pendências |
|---|---|---|
| Postiz | Compose com PostgreSQL, Redis e Temporal; armazenamento persistente e porta local. | A imagem não foi instalada com sucesso neste host; servidor, canais sociais/OAuth e fluxo de publicação não validados. |
| Mautic | Compose com MySQL, volumes e variáveis de instalação. Cron e workers de campanhas não foram iniciados. | A imagem não foi instalada com sucesso neste host; instalação do app, conta, SMTP e campanhas pendentes. |
| GrowthBook | Compose com MongoDB e portas de web/API locais. | A imagem não foi instalada com sucesso neste host; conta, fonte de dados e experimento pendentes. |
| PostHog | Fontes por commit e receita oficial de 39 serviços resolvida pelo Docker Compose. Variante local limita a publicação de portas ao proxy em `127.0.0.1:8380`. | Imagens, GeoIP, migrações, runtime, ingestão e conta não validados. Os arquivos resolvidos contêm segredos locais e permanecem privados em `.data/stack/posthog/`. |

Os downloads de imagens consumiram o disco de 32 GiB e falharam com `no space left on device`. Uma tentativa posterior isolada foi interrompida ao atingir novamente aproximadamente 96% de uso do disco. Foram interrompidos os processos desta tarefa e limpos os dados temporários das tentativas. Nenhum banco ou volume anterior foi apagado. A alternativa npm permitiu testar o n8n sem essas imagens.

As nove referências de imagem dos quatro perfis principais foram resolvidas para digests em `tooling/requested-stack-images.lock.json`. Isso fixa a configuração, mas não significa que as imagens tenham sido baixadas e testadas. A receita PostHog é separada e suas imagens ainda exigem conferência e validação. Não executar o instalador global upstream: ele altera o sistema, solicita domínio e faz chamadas de telemetria.

O n8n nesta etapa executa o workflow HTTP de leitura de contexto. O runner opcional de Python não foi configurado; tarefas de código Python não foram validadas. O upstream avisa que execução nativa e runner interno estão em depreciação. Este setup é de desenvolvimento local, não implantação de produção.

## Skills instaladas e roteamento

- `brandos-marketing-suite`: doze roteiros do Marketing Skills para contexto, pesquisa, ofertas, preços, copy, conversão e mensuração.
- `brandos-ai-copywriting`: referência AI Copywriter com controle de fatos e voz.
- `brandos-persuasion-research`: MindFluence e Behavioral Economics UX, com consulta à skill Neuro Marketing existente e hipóteses verificáveis.
- `brandos-instagram-production`: nove Instagram Skills, em modo rascunho, com produção de mídia tratada separadamente.
- `brandos-seo-publishing`: quatro Publishing Skills, com saída local para o Astro.
- `brandos-funnel-journey`: sequência de venda/order bump/upsell/downsell, reconhecendo que a demo não cobra e não confirma receita.
- `brandos-stack-operations`: estados, checks, perfis e controle local.

Licenças e commits das referências importadas estão em cada `SOURCES.json` e em `tooling/requested-stack-skills.lock.json`. As referências são repertório, sem autorização autônoma para usar contas, publicar, gastar ou executar seus instaladores. A descoberta das novas skills pelo cliente pode exigir recarregar a sessão; os arquivos já podem ser lidos no workspace.

O **Brandy foi baixado somente como referência isolada**. A licença indefinida continua impedindo tratá-lo como material liberado para incorporação comercial. Não foi ativado como skill. A marca pode continuar usando as skills originais de voz, DNA, cores e tipografia do BrandOS.

Paperclip permanece como orquestrador de planejamento. Não foi criado outro scheduler. n8n é um executor manual nesta etapa, sem automação periódica, publicação ou envio. O arquivo `config/orchestration/editorial-pipeline.json` referencia os novos adaptadores e mantém seus estados explícitos.

O Paperclip local foi iniciado com heartbeat desabilitado e sem agentes/modelos conectados. Foram cadastrados um projeto da stack e dois dos guias infantis, com nove tarefas novas: evidências concluídas separadas de revisão e implantação pendentes. Uma segunda execução do registro criou zero duplicatas. Os projetos anteriores foram preservados; são oito projetos na organização local.

## Comandos e prévias

Da raiz `/workspace/lowticket`:

```bash
python -m factory.stack check
python -m factory.stack start-local
python -m factory.stack status
```

`start-local` inicia apenas os componentes locais disponíveis: painel, prévias de livros/páginas/Swipefile e n8n nativo. Mantenha o terminal aberto; ele acompanha os processos que iniciou e preserva os que já respondem. `stop-local`, em outro terminal, encerra somente os grupos de processos iniciados e identificados pelo controlador; não apaga dados ou volumes.

| Serviço | URL local |
|---|---|
| Painel e API | http://127.0.0.1:8300 |
| n8n | http://127.0.0.1:8310 |
| Swipefile demo | http://127.0.0.1:8350 |
| Páginas e blog | http://127.0.0.1:8370 |
| Coleção de livros | http://127.0.0.1:8093 |

Esses endereços são locais ao ambiente em que os comandos rodam. Não são sites públicos nem links que exponham automaticamente o workspace no computador pessoal.

Os perfis Docker preparados podem ser inspecionados sem iniciar containers:

```bash
docker compose --env-file .data/stack/runtime.env -f config/stack/compose.json --profile '*' config --quiet
```

Em um host com recursos adequados, os comandos de controle são:

```bash
python -m factory.stack up --profile experiments
python -m factory.stack up --profile email
python -m factory.stack up --profile social
python -m factory.stack stop --profile social
```

Não manter n8n nativo e perfil Docker `automation` usando a mesma porta ao mesmo tempo. A receita PostHog foi preparada para revisão e tem um limite conservador de disco no controlador; ele não representa um requisito universal publicado pelo fornecedor. A implantação completa ainda precisa de teste em outro host.

## abook e geração por modelo

```bash
python scripts/abook.py --help
python scripts/abook.py ls
```

Esses comandos têm rede bloqueada no adaptador. O upstream cria um cliente de IA até para mostrar ajuda; o adaptador fornece um valor inerte e impede chamadas de rede, sem mudar `$HOME`. Os dados ficam em `.data/abook/`.

Para uma geração futura por API, preencher `.data/stack/abook-provider.env` com base no exemplo sem segredos em `config/stack/abook-provider.env.example`, escolher modelo e orçamento e usar opt-in explícito `BRANDOS_ENABLE_PAID_MODELS=1`. Nenhuma chave existente do shell é herdada silenciosamente para geração. Conteúdo gerado por esse caminho ainda exige revisão e não substitui o fluxo editorial atual.

## Conexões e entregas ainda necessárias

`config/stack/funnel.json` registra checkout, upsell e downsell como desabilitados. `config/stack/events.json` separa eventos de navegação de pagamentos e reembolsos que exigem webhook verificado. Não há coleta de tráfego ou dados de crianças instalada nas páginas.

Faltam credenciais/configuração de Meta, Instagram, checkout Cakto/Kiwify, e-mail e destinos de dados. Não foram criadas contas externas, enviados posts/e-mails, compradas assinaturas ou executadas chamadas pagas de modelos. Configurar uma dessas conexões precisa ocorrer sobre o resultado concreto já preparado e respeitar a autorização aplicável à operação.

Os sete livros e as limitações de revisão da coleção 2.0 continuam como estavam: os guias infantis precisam de revisão especializada; receitas e crochê, de execução prática; os produtos, de teste com público e validação comercial. Skills e aplicativos não encerram essas etapas.

## Evidências e reprodução

- Fontes: `tooling/requested-stack-sources.lock.json`.
- Skills: `tooling/requested-stack-skills.lock.json`.
- Imagens dos perfis: `tooling/requested-stack-images.lock.json`.
- Pacotes npm: `tooling/abook/package-lock.json`, `tooling/n8n/package-lock.json` e lock original do Swipefile.
- Checks e smoke tests: `.data/stack/` e `.data/qa/requested-stack/`.
- Workflow manual: `config/stack/workflows/product-context.json`.
- Estado das capacidades: `config/stack/capabilities.json`.

`scripts/setup_requested_stack_sources.py` reutiliza snapshots existentes e commits já fixados. `scripts/integrate_requested_stack.py` instala os adaptadores. `scripts/prepare_stack_services.py` gera os perfis e segredos locais; `scripts/pin_stack_images.py` resolve tags por metadados de registry, sem baixar camadas. A preparação de perfis não é instalação ou teste de todos os aplicativos.

Para reproduzir as ferramentas locais no projeto existente, use `bash scripts/setup_requested_stack.sh`. O script usa locks npm, mantém caches no workspace, recompila o driver SQLite e não inicia downloads de imagens pesadas ou chamadas de modelos. Exige Node compatível, Python, ferramentas de compilação quando o driver precisar delas e Docker Compose para conferir as receitas. Em uma instalação nova, importe o workflow com `python scripts/n8n.py import:workflow --input config/stack/workflows/product-context.json` antes de iniciar o serviço. Depois use `start-local` e configure a primeira conta local do n8n no painel. Não é um instalador de produção ou do Windows.
