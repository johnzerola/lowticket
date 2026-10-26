# HyperFrames local

Runtime `hyperframes@0.8.185`, Node >=22, FFmpeg e Chromium. Pacote npm instalado em `.data/tools/hyperframes`; manifesto e lock preservados aqui. Fonte do motor também baixada por commit no catálogo de repositórios. Isso não comprova conexão com CraftBridge/Hyperframe existente no PC do usuário.

```bash
bash scripts/setup_hyperframes.sh
python scripts/prepare_video_sample.py .data/video/rotina21-new
```

Execute as próximas chamadas da pasta do vídeo, usando o caminho absoluto do wrapper:

```bash
bash /workspace/lowticket/scripts/hyperframes.sh check --json
bash /workspace/lowticket/scripts/hyperframes.sh snapshot --at 1,4,7,10 --json
bash /workspace/lowticket/scripts/hyperframes.sh preview --background --no-open --port 4322
```

O wrapper desativa telemetria e atualização automática de skills, usa cache/configuração local e Chromium existente. Scripts de navegador podem precisar de acesso normal ao ambiente/NSS. Não desativar TLS. Não usa serviço pago, voz, avatar ou TTS remoto. `usage` retornou desconhecido por não haver login de assinatura.

Teste realizado: CLI, scaffold, composição vertical original 1080×1920/12s, check com navegador sem erros/avisos (33 verificações de contraste), snapshots em cinco instantes e preview HTTP 200. Não há MP4 final exportado nesta fase. Revisão: texto legível, entrada das três tarefas, faixa inferior livre para UI social; sem locução e música, assumidamente prévia curta. Dados e produto apresentados como demonstração, sem alegar vendas.

O catálogo foi consultado por `--query 'checklist task card'` e retornou vazio nesta consulta. A cena foi escrita especificamente para esta demonstração; não foi habilitada busca por modelo local nem enviado feedback. O template usa GSAP 3.14.2 com hash fixado e fonte DejaVu local. A licença Apache-2.0 do HyperFrames não substitui a licença padrão do GSAP nem a licença da fonte; fontes e URLs estão em `templates/video/rotina21/assets.lock.json`.

Após revisão do preview, um export local pode usar `render --quality draft --output out.mp4`; conferir duração com ffprobe e inspecionar frames antes de apresentar como entregue. Não confundir blueprint JSON, snapshot e preview com vídeo final.
