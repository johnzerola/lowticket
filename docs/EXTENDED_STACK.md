# Ampliação de design, pesquisa e tráfego — estado real

Foram adicionadas dez skills originais e Humanizer MIT, elevando a base de 23 para **34 skills locais**. Referências de copywriting, psicologia de marketing, mídia paga e pesquisa do cliente foram copiadas do snapshot MIT já existente, com licença e commit preservados. Não foram ativadas instruções operacionais desses repositórios como se contas externas estivessem conectadas.

Nova infraestrutura local: `factory.marketing_mcp` oferece três ferramentas read-only; o teste de protocolo está em `market_research/2026-10-21/extended_stack/marketing_mcp_runtime.json` quando concluído. Há cinco rascunhos de teste em `.data/campaign-drafts`, calculadora de margem/CPA e regras de direção visual em `design/`. Exemplos de MCP ficam em `config/mcp/marketing.codex.example.toml`, sem alterar configurações globais. A descoberta de skills pode exigir reabrir a sessão no repositório.

As fontes externas novas **não foram baixadas integralmente nesta rodada**: GitHub/codeload e npm retornaram 503. Não houve rejeição de aprovação: foram falhas de disponibilidade de rede. Os locks registram as seis tentativas de snapshot que chegaram a ter commit fixado e falharam; outras identidades/commits indisponíveis constam no inventário. As fontes baixadas em rodadas anteriores continuam disponíveis. A auditoria aqui registra documentação/identidade; não é auditoria de segurança de toda a base de código.

## Inventário de tudo que foi solicitado

“Skill própria” significa procedimento original do BrandOS, não uma cópia oficial do projeto citado. “Exemplo” não significa servidor inicializado. Candidato de identidade precisa de confirmação antes de qualquer instalação.

| Pedido | Projeto / referência | Estado e decisão |
|---|---|---|
| GSAP | [greensock/GSAP](https://github.com/greensock/GSAP) | `local_runtime_existing + new_skill` — GSAP 3.14.2 no vídeo HyperFrames. Skill brandos-gsap própria; licença Standard, não MIT. |
| Design DNA | Método local ou nome ambíguo | `new_local_method` — Skill brandos-design-dna e DNA JSON do Rotina21. Nome externo ambíguo; busca encontrou vários projetos de apresentações. |
| Motion design | Método local ou nome ambíguo | `new_local_skill` — brandos-motion-design + design/MOTION.md; sem instalar bibliotecas redundantes. |
| Genjutsu | [AThevon/genjutsu](https://github.com/AThevon/genjutsu) | `identity_found_download_unavailable` — Busca confirma projeto de motion/design. Não confundir com substituição de rostos em vídeos. Download não concluído; licença não verificada. |
| Three.js | [mrdoob/three.js](https://github.com/mrdoob/three.js) | `new_local_skill_source_unavailable` — Commit identificado, arquivos de código/licença não recuperados nesta rodada. brandos-threejs é skill própria; sem runtime instalado. |
| Firecrawl / scraper | [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl) | `readme_reviewed_not_installed` — README fixado informa AGPL-3.0 no núcleo e MIT em partes; MCP/API sem chave/conexão. Não executar instrução de criar conta do README. |
| Firecrawl MCP | [firecrawl/firecrawl-mcp-server](https://github.com/firecrawl/firecrawl-mcp-server) | `download_unavailable` — Git retornou 503. Nenhum runtime ou chave instalado; usar navegador já testado para pesquisa pública. |
| Theme factory | [anthropics/skills](https://github.com/anthropics/skills) | `source_unavailable` — Identidade do catálogo confirmada; skill específica/licença não recuperadas. Não copiada como oficial. |
| Market research reports | Método local ou nome ambíguo | `new_local_skill` — brandos-marketing-reports e relatórios existentes com fontes, país, idioma e limites. |
| Brand voice | Método local ou nome ambíguo | `new_local_skill` — brandos-brand-voice + design/BRAND_VOICE.md; referência MIT de copywriting preservada. |
| Serena | [oraios/serena](https://github.com/oraios/serena) | `source_download_failed` — Commit identificado. Sem runtime. Serve análise/edição de código; não gerencia contas de anúncios. |
| Context7 | [upstash/context7](https://github.com/upstash/context7) | `configuration_example_only` — README e LICENSE MIT recuperados; download e consulta npm 503. Endpoint oficial preparado desativado; não inicializado. |
| Frontend design | [anthropics/skills](https://github.com/anthropics/skills) | `own_skill_added_official_pending` — brandos-frontend-design é própria. Skill oficial frontend-design não baixada nem atribuída ao BrandOS. |
| Playwright agent / Codex | [microsoft/playwright-mcp](https://github.com/microsoft/playwright-mcp) | `existing_runtime_tested` — MCP 0.0.83 já testado; não conecta automaticamente navegador do PC. Codex é o agente desta sessão. |
| Agent Reach | [Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach) | `source_download_failed` — Commit identificado; README/licença indisponíveis. Sem instalador, cookies ou runtime executados. |
| Scrollcraft | [singhharsh1708/scrollcraft](https://github.com/singhharsh1708/scrollcraft) | `candidate_identity_found` — Busca encontrou este editor de sites com scroll e outros homônimos. Sem licença/fonte recuperada; confirmar identidade antes de ativar. |
| Web design / agent skills | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | `source_unavailable` — Candidato conhecido para web design/revisão; sem cópia ativa ou auditoria de código concluída. |
| Open SEO | Método local ou nome ambíguo | `ambiguous` — Busca encontrou vários pacotes SEO, sem identidade única. brandos-seo-blog existente atende o fluxo; não inventar um projeto oficial. |
| Humanizer | [blader/humanizer](https://github.com/blader/humanizer) | `installed_from_existing_pinned_source` — Skill oficial MIT copiada para .agents/skills/humanizer com licença/proveniência. Não é detector de IA. |
| Copywriting | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | `reference_installed` — Referência MIT fixada já disponível, incorporada sob brandos-brand-voice; procedimento ativo é próprio. |
| Open generative AI | Método local ou nome ambíguo | `ambiguous_existing_native_images` — Não identifica repositório único. Ferramenta nativa de imagens já foi usada na capa; nenhuma nova integração paga criada. |
| Camofox browser | [jo-inc/camofox-browser](https://github.com/jo-inc/camofox-browser) | `candidate_unverified` — URL candidata não recuperada; sem licença ou execução verificadas. Não substituir acesso público autorizado por evasão de controles. |
| DESIGN.md | [google-labs-code/stitch-skills](https://github.com/google-labs-code/stitch-skills) | `local_document_existing_external_pending` — design/DESIGN.md já existe; catálogo externo não recuperado. Documento de especificação não é um servidor MCP. |
| Jiro | Método local ou nome ambíguo | `ambiguous` — Busca jiro design skill sem resultado específico. Não instalar homônimo sem URL. |
| Anime.js | [juliangarnier/anime](https://github.com/juliangarnier/anime) | `readme_reviewed_download_failed` — Commit e README registrados; fonte integral/licença não recuperadas nesta rodada. Alternativa, não novo runtime. |
| Motion Primitives | [ibelick/motion-primitives](https://github.com/ibelick/motion-primitives) | `readme_reviewed_download_failed` — README declara MIT; React + Motion. Não inserido no Astro sem necessidade. |
| Microkit UI | Método local ou nome ambíguo | `ambiguous` — Busca exata sem resultado identificável; não confundir com kits de microcontroladores. |
| Liquid glass | Método local ou nome ambíguo | `local_design_guidance` — Efeito visual, não projeto único. Regras de contraste/fallback em design/MOTION.md; não aplicado indiscriminadamente. |
| Uiverse | [uiverse-io/galaxy](https://github.com/uiverse-io/galaxy) | `commit_identified_docs_unavailable` — Coleção de componentes; sem runtime ou componentes copiados. Conferir licença por ativo antes de incorporar. |
| 3dicons | [realvjy/3dicons](https://github.com/realvjy/3dicons) | `candidate_unverified` — URL candidata não recuperada. Não afirmar licença comercial nem copiar ativos sem verificação. |
| Kitbitz | Método local ou nome ambíguo | `ambiguous` — Busca retornou goodys-svg-drop, editor com elementos Kitbitz; insuficiente para identificar o kit pretendido. |
| Paperclip | [paperclipai/paperclip](https://github.com/paperclipai/paperclip) | `existing_runtime_tested` — Instalação local e backlog já preparados; sem modelos/agentes conectados. Não equivale a campanhas autônomas ativas. |
| OpenMAIC | [THU-MAIC/OpenMAIC](https://github.com/THU-MAIC/OpenMAIC) | `identity_found_download_unavailable` — Busca confirma sala de aula interativa multiagente; não é gerenciador de mídia. Sem runtime/modelos conectados. |
| MCP de tráfego Meta | [pipeboard-co/meta-ads-mcp](https://github.com/pipeboard-co/meta-ads-mcp) | `not_connected_license_review_needed` — Commit identificado; docs atuais não recuperados. Avaliação anterior apontou BSL-1.1: conferir termos antes de uso comercial. |
| MetaDS / proteção de operações | [codegobrrrr9/metads-handbrake](https://github.com/codegobrrrr9/metads-handbrake) | `prior_research_not_connected` — Referência anterior, não MCP ativo. Auditoria atual indisponível; sem hooks globais. |
| Biblioteca de anúncios MCP | [thenavidm/facebook-ad-library-mcp-cli](https://github.com/thenavidm/facebook-ad-library-mcp-cli) | `prior_research_not_connected` — Alternativa avaliada antes, sem runtime novo. Não revela receita/ROI privado. |
| Gestão de campanha / MCP BrandOS | Método local ou nome ambíguo | `new_local_mcp` — factory.marketing_mcp: três ferramentas locais read-only para rascunhos, economia unitária e índice de pesquisa. Sem transporte Meta. |
| Neuromarketing / psicologia / vieses / economia comportamental | Método local ou nome ambíguo | `new_local_skill` — brandos-consumer-psychology + docs/CONSUMER_BEHAVIOR.md. Referência profissional MIT; sem alegar revisão científica concluída. |

## Critério de seleção

Manter uma base pequena de runtimes testados: Astro para páginas, HyperFrames/GSAP para vídeo, Playwright/Chrome DevTools para inspeção, Penpot quando conectado a um arquivo e Paperclip para backlog. Context7 e Serena têm funções diferentes: documentação e análise de código. Bibliotecas de efeitos entram apenas onde ajudam a tarefa. Firecrawl exige decisão de hospedagem/licença/chave antes de ativar; pesquisa pública existente continua pelo navegador autorizado.

O próximo entregável editorial é aplicar a direção escolhida a capa, abertura, página de leitura e atividade, revisar em conjunto e então concluir o conteúdo. Nenhuma capa nova ou mudança do PDF é declarada nesta rodada. O DNA e os critérios foram preparados para orientar essa produção.

## Reprodução e evidências

- `python -m scripts.audit_extended_stack`: documentação por commit, consulta rede.
- `python -m scripts.fetch_extended_sources`: tenta fontes selecionadas, preserva falhas no lock. Não executar automaticamente em cada uso.
- `python -m scripts.prepare_campaign_tests`: cinco rascunhos locais, sem rede.
- `python -m scripts.verify_marketing_mcp`: initialize/list/call MCP real, sem rede externa.
- `python -m unittest tests.test_campaigns -v`: custos/reembolsos/margem, valores inválidos e limites de planejamento.

Credenciais, verba e permissões não são criadas por skills. Anúncio antigo não comprova venda, ROI ou entrega contínua. Nem design, viés cognitivo ou MCP garante escala. O workflow comercial está em `docs/PAID_TRAFFIC_WORKFLOW.md`; critérios de comportamento em `docs/CONSUMER_BEHAVIOR.md`.
