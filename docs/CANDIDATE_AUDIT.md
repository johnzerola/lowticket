# Auditoria documental de candidatos — 21/10/2026

Escopo: README, LICENSE e package.json de 12 repositórios, quando existentes, fixados pelo HEAD remoto observado. Nenhum código remoto foi executado. Não é auditoria integral de segurança, dependências transitivas ou adequação jurídica. “Pronto” abaixo significa candidato existente documentado, não integração operacional.

Fontes integrais e URLs por SHA: `market_research/2026-10-21/repository_audit.json`. Reprodução: `python scripts/audit_candidates.py` (requer rede e grava nova rodada no caminho configurado no script).

| Componente | Licença observada | Prerequisitos documentados | Decisão / custo / risco |
|---|---|---|---|
| [paperclipai/paperclip](https://github.com/paperclipai/paperclip/tree/42715d459ffab504493e943bdeda305e4c734e25) | MIT | Node >=24.11; pnpm 9.15.4 | Núcleo escolhido; testar isolado após pesquisa. Modelos/runtime podem gerar custos; limites usam gasto reportado e podem sofrer atraso. |
| [renatoasse/opensquad](https://github.com/renatoasse/opensquad/tree/454d73a61f7ea141b7f22ce0ea37fd101025f726) | MIT declarado em package.json; LICENSE não obtido | Node >=20; CLI interativo | Reaproveitar padrões, não outro orquestrador. Confirmar arquivo de licença antes de redistribuir. Tokens do runtime podem ser pagos. |
| [withastro/astro](https://github.com/withastro/astro/tree/8ea79a282e53b83c65f69c9013f5eeb5d97aadb1) | MIT | Raiz do monorepo: Node >=22.23.4; pnpm 11.28.4 | Escolhido para sites futuros. Pins são da revisão auditada, não garantia de todas as releases. Hosting sujeito a limites. |
| [gitroomhq/postiz-app](https://github.com/gitroomhq/postiz-app/tree/c06abc3d786b8f719ced5716ccc70dd8a7251a05) | AGPL-3.0 | Node >=22.12 <23; pnpm 10.6.1; PostgreSQL, Redis e storage segundo README | Adiar. Node da nuvem (24) não satisfaz engine desta revisão. Isolar runtime; revisar obrigações AGPL e OAuth por plataforma. Não é apenas uma API leve. |
| [umami-software/umami](https://github.com/umami-software/umami/tree/e92fdab99508a8ed05249f6c5f07e140deab79e1) | MIT | PostgreSQL >=12.14 conforme README; pnpm 12.3.4 declarado em engines | Adiar até site e eventos reais. Self-host tem custo operacional mesmo sem licença paga. Definir privacidade/consentimento. |
| [KbWen/agent-virtual-office](https://github.com/KbWen/agent-virtual-office/tree/564b96a86326ccf389527d9614c8e799f5119b9b) | MIT | Node >=22; React/Vite; interface sem backend próprio | Futuro adaptador de eventos reais do Paperclip; não presumir compatibilidade pronta ou exibir atividade fictícia. |
| [Hiberius/competitor-ad-intelligence](https://github.com/Hiberius/competitor-ad-intelligence/tree/d9b1944ae4b3e61689b10085a28867978f0385d8) | MIT | Skill de instruções; README informa que não entrega scraper | Bom candidato metodológico. Revisar SKILL e ajustar pontuação antes de adoção. Score não comprova vendas; acesso às fontes é requisito separado. |
| [thenavidm/facebook-ad-library-mcp-cli](https://github.com/thenavidm/facebook-ad-library-mcp-cli/tree/e9f95e193c98267c695e220cbdafd328e1891fae) | MIT | Node >=22; Slipway; Chromium no backend browser; providers opcionais pagos | Não instalar agora. README descreve automação de navegador, limites Meta e providers ScrapeCreators/Apify. Avaliar termos e backend; não é API oficial irrestrita. |
| [sergebulaev/instagram-skills](https://github.com/sergebulaev/instagram-skills/tree/6a124481d0ebe9b6d3ac1323ed2a2abc40c7e1d7) | MIT | Skills textuais; Apify e serviços externos em fluxos opcionais | Adaptar após marca. README diz que imagem/vídeo vêm do usuário; não confundir com renderizador. Custos de provedores não auditados. |
| [AutomateLab-tech/publishing-skills](https://github.com/AutomateLab-tech/publishing-skills/tree/43fbe3d700d0c658ed71acf51b8a26188b719e11) | MIT No Attribution (MIT-0) | Quatro Skills; adaptadores opcionais Ghost/WordPress e ai-seo MCP | Reaproveitar pesquisa/escrita após revisão das Skills; depender de dados reais. Adaptadores requerem credenciais, não necessários para Markdown local. |
| [blader/humanizer](https://github.com/blader/humanizer/tree/8c307f367c91bd974002f10f2be2965d642c13df) | MIT | Skill textual para runtimes de agentes | Adotar como revisão de clareza, sem prometer detecção/indetectabilidade ou correção factual. Avaliar português antes de uso. |
| [facebook/facebook-python-business-sdk](https://github.com/facebook/facebook-python-business-sdk/tree/efd8423a2e595ea8d4c04eb824ce113f2f1d68cd) | Licença específica Facebook Platform | Python; token, app e permissões de conta autorizada | Fase de métricas próprias/Ads. Não é ferramenta de vendas privadas de concorrentes. Respeitar política Meta; não classificar genericamente como MIT. |

## Reutilizar versus desenvolver

Reutilizar Paperclip para execução, tarefas, orçamento e governança; Astro para sites; Postiz quando houver contas autorizadas; Umami para analytics. Desenvolver o modelo de evidências e relatórios do Lab, adaptadores por marca e contrato audiovisual. O painel Python existente é um protótipo isolado de pesquisa, não um substituto do Paperclip.

## Adiados sem auditoria nesta rodada

Ruflo, memórias avançadas, Node-RED, ComfyUI, Remotion e demais candidatos do briefing permanecem sem validação nesta sessão. Não instalar por conveniência. Hyperframe/CraftBridge dependem de acesso ao projeto existente; documentação remota não comprova o estado local.

## Bloqueios e requisitos de execução

Não há preços de API ou custos operacionais confirmados. Não há modelos ou contas conectados. Nenhuma chave é necessária para o protótipo atual. Antes de pedir credenciais, consultar bindings e testar operação autorizada. Testes de runtime de cada candidato ficam para a fase em que houver necessidade e recursos confirmados.
