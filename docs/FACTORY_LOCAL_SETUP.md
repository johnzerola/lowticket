# Executar a fábrica editorial local

Servidor do Lab antigo: porta 8000, sem alteração nesta rodada. Novo protótipo separado: porta 8001. Site Astro: 4321. Preview HyperFrames: 4322. URLs são deste ambiente, não publicação externa nem instalação no PC.

## Site de ofertas e blog

Node 24 atual satisfaz Astro 7.4.2 (Node >=22.23.4). Instalar dependências sem scripts e compilar:

```bash
npm ci --prefix sites/storefront --ignore-scripts --no-audit --no-fund
ASTRO_TELEMETRY_DISABLED=1 npm run build --prefix sites/storefront
ASTRO_TELEMETRY_DISABLED=1 npm run preview --prefix sites/storefront -- --port 4321
```

Abrir `http://127.0.0.1:4321`. Cinco páginas em `/produto/<slug>/` e cinco artigos em `/blog/<slug>/`. Conteúdo central em JSON. CSS público é uma cópia do protótipo; se alterar tokens compartilhados, sincronizar `factory/static/style.css` e `sites/storefront/public/style.css`.

## Planner individual

```bash
python -m factory.app serve --port 8001
python -m factory.app grant --buyer teste@example.test --port 8001
```

Abrir o link emitido, que vale 15 minutos e só pode ser resgatado uma vez. Em outro dispositivo, emitir novo link para o mesmo identificador: os registros ficam associados ao comprador. Isto é operação de teste, não venda. Nunca expor o servidor stdlib na rede ou usar como autenticação de produção. Revogação: `python -m factory.app revoke --buyer teste@example.test`.

## Ebook e conteúdo

```bash
python scripts/build_ebook_sample.py
python scripts/build_content_jobs.py
```

Amostras em `.data/artifacts/rotina21/`; fila e carrosséis em `.data/content-jobs/`. EPUB/HTML são recompostos pelo primeiro comando; PDF foi gerado no navegador. Pandoc instalado: 3.1.11.1. Não há LLM, geração de voz/imagem por API ou publicação automática conectados.

## Navegador e verificações

```bash
python -m unittest discover -s tests -v
node --check factory/static/app.js
python -m http.server 8002 --bind 127.0.0.1 --directory .data/artifacts
PYTHONPATH=. python scripts/verify_factory_browser.py
```

O verificador usa dados sintéticos e precisa que site e planner estejam ativos. Para a cópia do carrossel usada no teste, criar `.data/artifacts/factory` e copiar `.data/content-jobs/rotina21-carousel.html` para essa pasta. Chromium/Playwright já estão na imagem; executar com acesso normal ao navegador/NSS. Não usar flags para ignorar certificados ou contornar restrição de file://; previews são servidos por HTTP local.

## Fontes e vídeo

Recompor fontes baixadas: `python scripts/download_factory_sources.py`. Manifesto: `tooling/factory-sources.lock.json`. Não significa instalar dependências dos 17 projetos.

Vídeo: `tooling/hyperframes/README.md`. Skills: `.agents/skills/README.md`. O HyperFrames gerencia seu próprio preview com `preview --background`; não é um serviço de publicação. Para encerrar, na pasta do vídeo usar o wrapper com `preview --stop`.

Arquivos `.data` e node_modules são ignorados no git; para preservar artefatos entre ambientes é necessário exportar/backup. Não foi feito commit, push ou implantação externa.
